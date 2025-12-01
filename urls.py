from django.urls import path
from . import views

app_name = "typingtest"

urlpatterns = [
    path("time/<int:seconds>/", views.time_mode, name="time_mode"),
    path("words/<int:count>/", views.words_mode, name="words_mode"),
    path("save-result/", views.save_result, name="save_result"),
    path("leaderboard/", views.leaderboard, name="leaderboard"),
    path("history/", views.history, name="history"),
]