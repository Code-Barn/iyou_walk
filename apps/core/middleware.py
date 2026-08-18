import logging

from django.conf import settings

logger = logging.getLogger(__name__)


class GeographicRoutingMiddleware:
    """Parses request.get_host() right-to-left against WALK_BASE_DOMAIN.

    Injects request.geographic_scope (e.g. 'dkc.il.us') or None for root domain.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.META.get("HTTP_HOST", "").split(":")[0]
        base_domain = settings.WALK_BASE_DOMAIN

        if host == base_domain or host == "127.0.0.1":
            request.geographic_scope = None
        elif host.endswith("." + base_domain):
            prefix = host[: -(len(base_domain) + 1)]
            request.geographic_scope = prefix
        else:
            request.geographic_scope = None

        response = self.get_response(request)
        return response
