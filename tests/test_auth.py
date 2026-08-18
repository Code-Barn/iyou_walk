from django.contrib.auth.models import User
from django.test import TestCase

from apps.core.auth import PKCEOIDCAuthenticationBackend


class PKCEOIDCAuthenticationBackendTests(TestCase):
    def setUp(self):
        self.backend = PKCEOIDCAuthenticationBackend()

    def test_create_user_from_sub(self):
        claims = {"sub": "did:example:abc123"}
        user = self.backend.create_user(claims)
        self.assertEqual(user.username, "did:example:abc123")
        self.assertTrue(user.has_usable_password() is False)

    def test_filter_users_by_sub(self):
        User.objects.create_user(username="did:example:existing")
        claims = {"sub": "did:example:existing"}
        users = self.backend.filter_users_by_claims(claims)
        self.assertEqual(users.count(), 1)
        self.assertEqual(users.first().username, "did:example:existing")

    def test_filter_users_no_sub(self):
        claims = {}
        users = self.backend.filter_users_by_claims(claims)
        self.assertEqual(users.count(), 0)

    def test_verify_claims_requires_sub(self):
        self.assertTrue(self.backend.verify_claims({"sub": "x"}))
        self.assertFalse(self.backend.verify_claims({}))

    def test_create_user_sets_unusable_password(self):
        user = self.backend.create_user({"sub": "did:test:nopass"})
        self.assertFalse(user.has_usable_password())
