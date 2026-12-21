import requests
from django.core.files.base import ContentFile

from allauth.account.adapter import get_adapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter

MAX_PHOTO_BYTES = 5 * 1024 * 1024  # 5 MB safety limit


class GoogleUsernameSocialAccountAdapter(DefaultSocialAccountAdapter):
    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)
        extra = sociallogin.account.extra_data

        if not user.username:
            user.username = get_adapter(request).generate_unique_username([
                extra.get("name", ""),
                "user",
            ])

        self._set_photo(user, extra.get("picture"))
        return user

    def _set_photo(self, user, picture_url):
        if not picture_url or getattr(user, "photo", None):
            return

        # Google serves a small 96px image by default; request a larger one
        if "=s" in picture_url:
            picture_url = picture_url.rsplit("=s", 1)[0] + "=s400-c"

        try:
            resp = requests.get(picture_url, timeout=5)
            resp.raise_for_status()

            content_type = resp.headers.get("Content-Type", "")
            if not content_type.startswith("image/") or len(resp.content) > MAX_PHOTO_BYTES:
                return

            ext = content_type.split("/")[-1].split(";")[0] or "jpg"
            user.photo.save(
                f"{user.username}.{ext}",
                ContentFile(resp.content),
                save=False,  # the user gets saved by allauth right after
            )
        except requests.RequestException:
            # A failed photo download should never block sign-up
            pass