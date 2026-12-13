import secrets
from allauth.account.adapter import get_adapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter


class RandomUsernameSocialAccountAdapter(DefaultSocialAccountAdapter):
    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)

        if not user.username:
            # Generates a random username like 'user_a8f92c1b'
            random_username = f"user_{secrets.token_hex(4)}"

            # Ensures uniqueness against existing database records
            user.username = get_adapter(request).generate_unique_username([
                random_username,
                "user",
            ])

        return user
