from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone

from apps.strides.forms import WalkBeaconForm
from apps.strides.models import WalkBeacon


def beacon_list(request):
    beacons = WalkBeacon.objects.filter(is_active=True)

    stride_type = request.GET.get("type")
    if stride_type in dict(WalkBeacon.StrideType.choices):
        beacons = beacons.filter(stride_type=stride_type)

    pace = request.GET.get("pace")
    if pace in dict(WalkBeacon.PaceCategory.choices):
        beacons = beacons.filter(pace_category=pace)

    beacons = beacons[:50]
    return render(request, "strides/beacon_list.html", {"beacons": beacons})


@login_required
def beacon_create(request):
    if request.method == "POST":
        form = WalkBeaconForm(request.POST)
        if form.is_valid():
            beacon = form.save(commit=False)
            beacon.host = request.user
            beacon.geographic_scope = getattr(
                request, "geographic_scope", ""
            ) or ""
            duration = form.cleaned_data["duration_minutes"]
            beacon.expires_at = timezone.now() + timedelta(minutes=duration)
            beacon.save()
            return redirect("strides:beacon_list")
    else:
        form = WalkBeaconForm()
    return render(request, "strides/beacon_create.html", {"form": form})
