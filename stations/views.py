from django.shortcuts import render
from django.utils.safestring import mark_safe
from nh3 import Cleaner

from .models import Station, StationContentType


rich_text_cleaner = Cleaner(
    tags={"h1", "h2", "h3", "h4", "h5", "h6", "p", "br", "ul", "ol", "li", "strong", "em", "b", "i", "a"},
    clean_content_tags={"script", "style"},
    attributes={"a": {"href"}},
    url_schemes={"http", "https"},
    url_relative="deny",
)


def station_list(request):
    stations = Station.objects.filter(is_published=True).order_by("title", "pk")
    return render(request, "stations/list.html", {"stations": stations})


def station_detail(request, station_id):
    station = (
        Station.objects.filter(pk=station_id, is_published=True).select_related("lab").first()
    )
    if station is None:
        return station_not_found(request)

    contents = station.modules.filter(type=StationContentType.RICH_TEXT).values_list(
        "content", flat=True
    )
    modules = []
    for content in contents:
        html = content.get("html")
        if isinstance(html, str):
            modules.append(mark_safe(rich_text_cleaner.clean(html)))
    return render(request, "stations/detail.html", {"station": station, "modules": modules})


def station_not_found(request):
    return render(request, "stations/not_found.html", status=404)


def willkommen(request):
    context: dict[str, str] = {"eins": "Willkommen im Labor",
                               "zwei": "Dies ist ein interaktives Labor"
                               }
    
    return render(request, 'stations/willkommen.html', context)
