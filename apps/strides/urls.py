from django.urls import path

from apps.strides import views

app_name = "strides"

urlpatterns = [
    path("", views.beacon_list, name="beacon_list"),
    path("create/", views.beacon_create, name="beacon_create"),
]
