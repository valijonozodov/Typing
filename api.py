import random
import time
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.http import require_GET

WORDS_DATA = {
    "easy": [
        "cat", "dog", "sun", "book", "home", "code", "fast", "slow", "tree", "road",
        "pen", "desk", "page", "milk", "car", "train", "apple", "glass", "chair", "phone",
    ],
    "medium": [
        "python", "project", "typing", "academy", "keyboard", "monitor", "laptop",
        "library", "student", "teacher", "balance", "network", "battery", "display",
        "practice", "upgrade", "learning", "profile", "account",
    ],
    "hard": [
        "javascript", "framework", "asynchronous", "performance", "prediction",
        "mechanism", "architecture", "incredible", "professional", "responsive",
        "reliability", "integration", "motivation", "cooperation", "evaluation",
        "optimization", "transparency", "administrator", "authentication", "subscription",
    ],
}

RATE_LIMIT = 60
RATE_WINDOW = 300  # seconds


@login_required
@require_GET
def words_api(request):
    difficulty = (request.GET.get("difficulty") or "easy").lower()
    if difficulty not in WORDS_DATA:
        difficulty = "easy"

    try:
        count = int(request.GET.get("count", "50"))
    except ValueError:
        count = 50

    count = max(10, min(count, 300))

    cache_key = f"words_api:{request.user.id}"
    data = cache.get(cache_key)
    now = time.time()

    if not data:
        data = {"ts": now, "cnt": 0}

    if now - data["ts"] > RATE_WINDOW:
        data = {"ts": now, "cnt": 0}

    data["cnt"] += 1
    cache.set(cache_key, data, RATE_WINDOW)

    if data["cnt"] > RATE_LIMIT:
        return JsonResponse({"detail": "Juda ko'p so'rov! Biroz kuting."}, status=429)

    base_words = WORDS_DATA[difficulty]
    words = []

    while len(words) < count:
        remaining = count - len(words)
        if remaining >= len(base_words):
            words.extend(random.sample(base_words, len(base_words)))
        else:
            words.extend(random.sample(base_words, remaining))

    return JsonResponse({"difficulty": difficulty, "count": count, "words": words})