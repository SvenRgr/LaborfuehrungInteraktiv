from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, re_path

from . import views

app_name = "stations"

urlpatterns = [
    path(
        "anmelden/",
        LoginView.as_view(template_name="stations/login.html", next_page="stations:list"),
        name="login",
    ),
    path(
        "abmelden/",
        LogoutView.as_view(next_page="stations:list"),
        name="logout",
    ),
    path("<int:station_id>/edit/", views.edit_station, name="edit_station"),
    path("", views.station_list, name="list"),
    path("<int:station_id>/", views.station_detail, name="detail"),
    re_path(r"^.+$", views.station_not_found),
]
