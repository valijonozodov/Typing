from django.utils import timezone
from datetime import timedelta
from django.core.cache import cache


class LastSeenMiddleware:
    """
    Updates user's profile.last_seen but rate-limits DB writes using cache.
    Add to settings.MIDDLEWARE after AuthenticationMiddleware:
      'accounts.middleware.LastSeenMiddleware',
    """

    CACHE_TIMEOUT = 60  # seconds to keep the cache entry
    LAST_SEEN_UPDATE_INTERVAL = 60  # seconds between actual DB updates

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = getattr(request, "user", None)

        if user and user.is_authenticated and hasattr(user, "profile"):
            cache_key = f"last_seen_{user.id}"
            last_update = cache.get(cache_key)
            now = timezone.now()

            should_update = False
            if last_update is None:
                should_update = True
            else:
                # If we stored a datetime, compute difference; otherwise force update
                try:
                    delta = now - last_update
                    if delta.total_seconds() >= self.LAST_SEEN_UPDATE_INTERVAL:
                        should_update = True
                except Exception:
                    should_update = True

            if should_update:
                user.profile.last_seen = now
                user.profile.save(update_fields=["last_seen"])
                cache.set(cache_key, now, self.CACHE_TIMEOUT)

        return self.get_response(request)