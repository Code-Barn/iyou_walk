from django.contrib.auth.models import User
from django.test import Client, TestCase

from apps.strides.models import WalkBeacon


class HomeViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_status_code(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_home_template(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "core/home.html")


class BeaconListViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="did:test:viewer")
        self.beacon = WalkBeacon.objects.create(
            host=self.user,
            stride_type="PACK",
            title="Test Beacon",
            pace_category="LEISURE",
            is_active=True,
        )
        WalkBeacon.objects.create(
            host=self.user,
            stride_type="CASUAL",
            title="Inactive Beacon",
            is_active=False,
        )

    def test_beacon_list_status_code(self):
        response = self.client.get("/strides/")
        self.assertEqual(response.status_code, 200)

    def test_beacon_list_template(self):
        response = self.client.get("/strides/")
        self.assertTemplateUsed(response, "strides/beacon_list.html")

    def test_only_active_beacons_shown(self):
        response = self.client.get("/strides/")
        self.assertContains(response, "Test Beacon")
        self.assertNotContains(response, "Inactive Beacon")

    def test_beacon_list_filter_by_type(self):
        WalkBeacon.objects.create(
            host=self.user,
            stride_type="SAFE",
            title="Safe Walk Beacon",
            pace_category="LEISURE",
            is_active=True,
        )
        response = self.client.get("/strides/", {"type": "PACK"})
        self.assertContains(response, "Test Beacon")
        self.assertNotContains(response, "Safe Walk Beacon")

    def test_beacon_list_filter_by_pace(self):
        WalkBeacon.objects.create(
            host=self.user,
            stride_type="PACK",
            title="Fast Pack",
            pace_category="RUN",
            is_active=True,
        )
        response = self.client.get("/strides/", {"pace": "LEISURE"})
        self.assertContains(response, "Test Beacon")
        self.assertNotContains(response, "Fast Pack")


class BeaconCreateViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="did:test:creator")

    def test_beacon_create_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get("/strides/create/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "strides/beacon_create.html")

    def test_beacon_create_post(self):
        self.client.force_login(self.user)
        data = {
            "title": "New Beacon",
            "stride_type": "PACK",
            "pace_category": "BRISK",
            "description": "Test description",
            "meetup_anchor": "Test location",
            "dog_friendly": True,
            "scheduled_time": "2026-12-01T10:00",
            "duration_minutes": 45,
        }
        response = self.client.post("/strides/create/", data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(WalkBeacon.objects.count(), 1)
        beacon = WalkBeacon.objects.first()
        self.assertEqual(beacon.host, self.user)
        self.assertEqual(beacon.title, "New Beacon")

    def test_beacon_create_unauthenticated_redirects_to_oidc(self):
        response = self.client.get("/strides/create/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)
