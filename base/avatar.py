from django.conf import settings


def get_photo_url(photo):
    """Return an uploaded photo URL or the configured default avatar URL."""
    if not photo:
        return settings.DEFAULT_AVATAR

    if isinstance(photo, str):
        if photo.startswith(('http://', 'https://')):
            return photo
        return settings.DEFAULT_AVATAR

    name = getattr(photo, 'name', None)
    if isinstance(name, str) and name.startswith(('http://', 'https://')):
        # Older Scholar rows may contain the old URL-as-ImageField default.
        return name

    try:
        return photo.url
    except (AttributeError, NotImplementedError, ValueError):
        return settings.DEFAULT_AVATAR
