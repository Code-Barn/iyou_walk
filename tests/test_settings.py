from django.conf import settings


def test_session_cookie_name():
    assert settings.SESSION_COOKIE_NAME == "walk_sessionid"


def test_csrf_cookie_name():
    assert settings.CSRF_COOKIE_NAME == "walk_csrftoken"


def test_session_engine():
    engine = "django.contrib.sessions.backends.signed_cookies"
    assert engine == settings.SESSION_ENGINE


def test_auth_password_validators_empty():
    assert settings.AUTH_PASSWORD_VALIDATORS == []


def test_auth_backend():
    backend = "apps.core.auth.PKCEOIDCAuthenticationBackend"
    assert backend in settings.AUTHENTICATION_BACKENDS


def test_secure_proxy_ssl_header():
    assert settings.SECURE_PROXY_SSL_HEADER == ("HTTP_X_FORWARDED_PROTO", "https")


def test_middleware_order():
    mw = settings.MIDDLEWARE
    whitenoise_idx = mw.index("whitenoise.middleware.WhiteNoiseMiddleware")
    session_idx = mw.index("django.contrib.sessions.middleware.SessionMiddleware")
    geo_idx = mw.index("apps.core.middleware.GeographicRoutingMiddleware")
    assert whitenoise_idx < session_idx < geo_idx


def test_walk_base_domain():
    assert settings.WALK_BASE_DOMAIN == "walk.iyou.me"
