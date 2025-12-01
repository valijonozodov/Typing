from datetime import timedelta
from django.core.paginator import Paginator
from django.core.exceptions import SuspiciousOperation
from django.utils import timezone
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Max
from .models import TestResult
from .texts import get_random_text


@login_required
def home(request):
    last_result = TestResult.objects.filter(user=request.user).order_by("-created_at").first()

    time_bests = []
    for sec in (15, 30, 60, 120):
        best = TestResult.objects.filter(user=request.user, mode="time", param=sec).order_by("-wpm").first()
        time_bests.append({"seconds": sec, "result": best})

    context = {"last_result": last_result, "time_bests": time_bests}
    return render(request, "typing/home.html", context)


@login_required
def time_mode(request, seconds: int):
    text = get_random_text(300)
    return render(request, "typing/time_mode.html", {"seconds": seconds, "text": text})


@login_required
def words_mode(request, count: int):
    text = get_random_text(count)
    return render(request, "typing/words_mode.html", {"count": count, "text": text})


@login_required
def save_result(request):
    if request.method != "POST":
        raise SuspiciousOperation("POST required")

    mode = request.POST.get("mode")
    try:
        param = int(request.POST.get("param", "0"))
        wpm = float(request.POST.get("wpm", "0"))
        acc = float(request.POST.get("accuracy", "0"))
        raw = float(request.POST.get("raw", "0"))
        elapsed = float(request.POST.get("elapsed", "0"))
    except (TypeError, ValueError):
        raise SuspiciousOperation("Invalid numeric values")

    if mode not in ("time", "words"):
        raise SuspiciousOperation("Invalid mode")

    # Basic anti-cheat checks
    if mode == "time":
        if elapsed < max(param * 0.5, 3) and wpm > 200:
            raise SuspiciousOperation("Suspicious result")
        if wpm > 400:
            raise SuspiciousOperation("Unrealistic WPM")
    elif mode == "words":
        if wpm > 400:
            raise SuspiciousOperation("Unrealistic WPM")

    result = TestResult.objects.create(user=request.user, mode=mode, param=param, wpm=wpm, accuracy=acc, raw_speed=raw)

    profile = request.user.profile
    updated = False
    if wpm > (profile.best_wpm or 0):
        profile.best_wpm = wpm
        updated = True
    if acc > (profile.best_accuracy or 0):
        profile.best_accuracy = acc
        updated = True
    if updated:
        profile.save(update_fields=["best_wpm", "best_accuracy"])

    return render(request, "typing/result.html", {"result": result})


@login_required
def history(request):
    qs = TestResult.objects.filter(user=request.user).order_by("-created_at")
    paginator = Paginator(qs, 20)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "typing/history.html", {"page_obj": page_obj})


@login_required
def leaderboard(request):
    period = request.GET.get("period", "all")
    now = timezone.now()

    qs = TestResult.objects.filter(mode="time", param__in=[15, 30, 60, 120])

    if period == "day":
        qs = qs.filter(created_at__gte=now - timedelta(days=1))
    elif period == "week":
        qs = qs.filter(created_at__gte=now - timedelta(days=7))

    qs = (
        qs.values("user_id", "user__username", "user__profile__display_name", "user__profile__emoji")
        .annotate(best_wpm=Max("wpm"))
        .order_by("-best_wpm")[:100]
    )

    rows = []
    for idx, row in enumerate(qs, start=1):
        rows.append(
            {
                "rank": idx,
                "username": row["user__username"],
                "display_name": row.get("user__profile__display_name") or row["user__username"],
                "emoji": row.get("user__profile__emoji") or "⚡",
                "best_wpm": row["best_wpm"],
            }
        )

    return render(request, "typing/leaderboard.html", {"rows": rows, "period": period})