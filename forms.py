from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Profile, EMOJI_CHOICES


class RegisterForm(UserCreationForm):
    display_name = forms.CharField(
        max_length=50,
        required=True,
        label="Display name",
        min_length=3,
        widget=forms.TextInput(
            attrs={"class": "tt-input", "placeholder": "Ko'rinadigan ism (min 3 belgi)"}
        ),
    )

    emoji = forms.ChoiceField(
        choices=[("", "Emoji yo'q")] + [(e, e) for e in EMOJI_CHOICES],
        required=False,
        label="Emoji",
        widget=forms.Select(attrs={"class": "tt-select"}),
    )

    class Meta:
        model = User
        fields = ("username", "display_name", "emoji", "password1", "password2")
        widgets = {
            "username": forms.TextInput(attrs={"class": "tt-input", "placeholder": "Login (username)"})
        }

    def clean_username(self):
        username = self.cleaned_data.get("username")
        if User.objects.filter(username=username).exists():
            raise ValidationError("Bu username allaqachon ro'yxatdan o'tgan!")
        return username

    def clean_display_name(self):
        display_name = (self.cleaned_data.get("display_name") or "").strip()
        if Profile.objects.filter(display_name=display_name).exists():
            raise ValidationError("Bu ism band, boshqa ism tanlang!")
        if not display_name or len(display_name) < 3:
            raise ValidationError("Display name minimum 3 belgidan iborat bo'lishi kerak!")
        return display_name

    def clean_emoji(self):
        emoji = self.cleaned_data.get("emoji", "")
        if emoji and emoji not in [e for e in EMOJI_CHOICES]:
            raise ValidationError("Noto'g'ri emoji tanlandi!")
        return emoji

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Parollar mos kelmadi!")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            # created profile is available via signals
            profile = user.profile
            profile.display_name = self.cleaned_data.get("display_name")
            profile.emoji = self.cleaned_data.get("emoji", "⚡") or "⚡"
            profile.save()
        return user


class UsernameUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("username",)
        labels = {"username": "Login (username)"}
        widgets = {
            "username": forms.TextInput(attrs={"class": "tt-input", "placeholder": "Yangi login"})
        }

    def clean_username(self):
        username = self.cleaned_data.get("username")
        if User.objects.filter(username=username).exclude(pk=self.instance.pk).exists():
            raise ValidationError("Bu username allaqachon foydalanilmoqda!")
        return username


class ProfileUpdateForm(forms.ModelForm):
    emoji = forms.ChoiceField(
        choices=[("", "Emoji yo'q")] + [(e, e) for e in EMOJI_CHOICES],
        required=False,
        label="Emoji",
        widget=forms.Select(attrs={"class": "tt-select"}),
    )

    class Meta:
        model = Profile
        fields = ("display_name", "emoji")
        labels = {"display_name": "Display name", "emoji": "Emoji"}
        widgets = {
            "display_name": forms.TextInput(attrs={"class": "tt-input", "placeholder": "Ko'rinadigan ism"})
        }

    def clean_display_name(self):
        display_name = (self.cleaned_data.get("display_name") or "").strip()
        qs = Profile.objects.filter(display_name=display_name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError("Bu ism band, boshqa ism tanlang!")
        if not display_name or len(display_name) < 3:
            raise ValidationError("Display name minimum 3 belgidan iborat bo'lishi kerak!")
        return display_name

    def clean_emoji(self):
        emoji = self.cleaned_data.get("emoji", "")
        if emoji and emoji not in [e for e in EMOJI_CHOICES]:
            raise ValidationError("Noto'g'ri emoji tanlandi!")
        return emoji


class CustomPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "tt-input")

    def clean_new_password2(self):
        new_password2 = super().clean_new_password2()
        if new_password2 and len(new_password2) < 8:
            raise ValidationError("Parol minimum 8 belgidan iborat bo'lishi kerak!")
        return new_password2