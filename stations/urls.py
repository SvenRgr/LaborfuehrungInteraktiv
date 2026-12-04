from django.urls import path, re_path

from . import views

app_name = "stations"

urlpatterns = [
    path("", views.station_list, name="list"),
    path("<int:station_id>/", views.station_detail, name="detail"),
    re_path(r"^.+$", views.station_not_found),
]
