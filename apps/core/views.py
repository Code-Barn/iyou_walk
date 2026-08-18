import logging

from django.conf import settings
from django.shortcuts import render

logger = logging.getLogger(__name__)


def home(request):
    return render(request, "core/home.html", {"base_domain": settings.WALK_BASE_DOMAIN})
