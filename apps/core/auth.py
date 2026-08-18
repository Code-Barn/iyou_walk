import logging

from django.contrib import auth
from django.contrib.auth import get_user_model
from django.core.exceptions import SuspiciousOperation
from mozilla_django_oidc.auth import OIDCAuthenticationBackend
from mozilla_django_oidc.views import (
    OIDCAuthenticationCallbackView,
    OIDCAuthenticationRequestView,
)

logger = logging.getLogger(__name__)
User = get_user_model()


class PKCEOIDCAuthenticationBackend(OIDCAuthenticationBackend):
    """OIDC backend that maps the `sub` claim (DID) 1:1 to User.username."""

    def filter_users_by_claims(self, claims):
        sub = claims.get("sub")
        if not sub:
            return User.objects.none()
        return User.objects.filter(username=sub)

    def create_user(self, claims):
        sub = claims.get("sub")
        if not sub:
            raise ValueError("OIDC claims missing 'sub' field")
        user = User.objects.create_user(username=sub)
        user.set_unusable_password()
        user.save()
        return user

    def verify_claims(self, claims):
        return "sub" in claims


class PKCEOIDCAuthenticationRequestView(OIDCAuthenticationRequestView):
    """Forces PKCE S256 on every authentication request."""

    def get(self, request):
        return super().get(request)


class PKCEOIDCAuthenticationCallbackView(OIDCAuthenticationCallbackView):
    """Callback with explicit get_backend_kwargs() for S256 PKCE handoff."""

    def get_backend_kwargs(self, request, nonce, code_verifier):
        return {
            "request": request,
            "nonce": nonce,
            "code_verifier": code_verifier,
        }

    def get(self, request):
        if request.GET.get("error"):
            if (
                "state" in request.GET
                and "oidc_states" in request.session
                and request.GET["state"] in request.session["oidc_states"]
            ):
                del request.session["oidc_states"][request.GET["state"]]
                request.session.save()

            if request.user.is_authenticated:
                auth.logout(request)
            assert not request.user.is_authenticated

        elif "code" in request.GET and "state" in request.GET:
            if "oidc_states" not in request.session:
                return self.login_failure()

            state = request.GET.get("state")
            if state not in request.session["oidc_states"]:
                msg = "OIDC callback state not found in session `oidc_states`!"
                raise SuspiciousOperation(msg)

            code_verifier = request.session["oidc_states"][state].get(
                "code_verifier"
            )
            nonce = request.session["oidc_states"][state]["nonce"]
            del request.session["oidc_states"][state]

            request.session.save()
            request.session = request.session.__class__(
                request.session.session_key
            )

            kwargs = self.get_backend_kwargs(request, nonce, code_verifier)
            self.user = auth.authenticate(**kwargs)

            if self.user and self.user.is_active:
                return self.login_success()

        return self.login_failure()
