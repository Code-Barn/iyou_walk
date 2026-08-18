import pytest
from django.contrib.auth.models import User


@pytest.fixture
def user(db):
    return User.objects.create_user(username="test-did-user")


@pytest.fixture
def walk_beacon(user, db):
    from apps.strides.models import WalkBeacon

    return WalkBeacon.objects.create(
        host=user,
        stride_type="PACK",
        title="Morning Pack Walk",
        description="Join us for a brisk morning walk.",
        meetup_anchor="Central Park NW Corner",
        pace_category="BRISK",
        dog_friendly=True,
        geographic_scope="dkc.il.us",
    )
