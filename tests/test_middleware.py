from django.test import RequestFactory

from apps.core.middleware import GeographicRoutingMiddleware


def _make_middleware():
    def dummy_view(request):
        return None

    return GeographicRoutingMiddleware(dummy_view)


def test_root_domain_no_scope():
    mw = _make_middleware()
    factory = RequestFactory()
    request = factory.get("/", HTTP_HOST="walk.iyou.me")
    mw(request)
    assert request.geographic_scope is None


def test_subdomain_parsing():
    mw = _make_middleware()
    factory = RequestFactory()
    request = factory.get("/", HTTP_HOST="dkc.il.us.walk.iyou.me")
    mw(request)
    assert request.geographic_scope == "dkc.il.us"


def test_single_subdomain():
    mw = _make_middleware()
    factory = RequestFactory()
    request = factory.get("/", HTTP_HOST="chicago.walk.iyou.me")
    mw(request)
    assert request.geographic_scope == "chicago"


def test_localhost_no_scope():
    mw = _make_middleware()
    factory = RequestFactory()
    request = factory.get("/", HTTP_HOST="127.0.0.1:8015")
    mw(request)
    assert request.geographic_scope is None


def test_unknown_host_no_scope():
    mw = _make_middleware()
    factory = RequestFactory()
    request = factory.get("/", HTTP_HOST="evil.com")
    mw(request)
    assert request.geographic_scope is None
