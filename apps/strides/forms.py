from django import forms

from apps.strides.models import WalkBeacon


class WalkBeaconForm(forms.ModelForm):
    duration_minutes = forms.IntegerField(
        min_value=5,
        max_value=480,
        initial=60,
        help_text="Estimated stride duration in minutes.",
    )

    class Meta:
        model = WalkBeacon
        fields = [
            "title",
            "stride_type",
            "pace_category",
            "description",
            "meetup_anchor",
            "dog_friendly",
            "dog_traits",
            "scheduled_time",
            "duration_minutes",
        ]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-input",
                    "placeholder": "e.g. Morning Pack Walk",
                }
            ),
            "stride_type": forms.Select(attrs={"class": "form-select"}),
            "pace_category": forms.Select(attrs={"class": "form-select"}),
            "description": forms.Textarea(
                attrs={
                    "class": "form-input",
                    "rows": 3,
                    "placeholder": "What's the vibe? Route details, pace, vibe...",
                }
            ),
            "meetup_anchor": forms.TextInput(
                attrs={
                    "class": "form-input",
                    "placeholder": "e.g. Central Park NW Corner, 7am sharp",
                }
            ),
            "dog_friendly": forms.CheckboxInput(
                attrs={"class": "form-checkbox"}
            ),
            "dog_traits": forms.Textarea(
                attrs={
                    "class": "form-input",
                    "rows": 2,
                    "placeholder": 'e.g. {"temperament": "friendly", "size": "medium"}',
                }
            ),
            "scheduled_time": forms.DateTimeInput(
                attrs={
                    "class": "form-input",
                    "type": "datetime-local",
                }
            ),
        }
