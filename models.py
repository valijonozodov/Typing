from django.db import models
from django.contrib.auth.models import User

MODE_CHOICES = [("time", "Time"), ("words", "Words")]


class TestResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mode = models.CharField(max_length=10, choices=MODE_CHOICES)
    param = models.IntegerField()
    wpm = models.FloatField()
    accuracy = models.FloatField()
    raw_speed = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-wpm"]

    def __str__(self):
        return f"{self.user.username} {self.mode} {self.param} {self.wpm:.1f}wpm"