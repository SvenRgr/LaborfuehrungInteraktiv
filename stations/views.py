from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.safestring import mark_safe
from django.views.decorators.http import require_http_methods
from nh3 import Cleaner

from .forms import RichTextForm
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
    return render(request, "stations/list_stations.html", {"stations": stations})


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
    has_rich_text = False
    for content in contents:
        has_rich_text = True
        html = content.get("html")
        if isinstance(html, str):
            modules.append(mark_safe(rich_text_cleaner.clean(html)))
    can_edit = has_rich_text and request.user.pk == station.lab.owner_id
    return render(
        request,
        "stations/detail.html",
        {"station": station, "modules": modules, "can_edit": can_edit},
    )


def station_not_found(request):
    return render(request, "stations/not_found.html", status=404)


@login_required(login_url="stations:login")
@require_http_methods(["GET", "POST"])
def edit_station(request, station_id):
    station = get_object_or_404(
        Station,
        pk=station_id,
        lab__owner=request.user,
    )
    modules = {
        str(module.pk): module
        for module in station.modules.filter(type=StationContentType.RICH_TEXT)
    }
    if not modules:
        return station_not_found(request)

    submitted_id = request.POST.get("module_id") if request.method == "POST" else None
    if request.method == "POST" and submitted_id not in modules:
        return station_not_found(request)

    module_forms = []
    for module_id, module in modules.items():
        form = RichTextForm(
            request.POST if module_id == submitted_id else None,
            initial={"html": module.content.get("html", "")},
            auto_id=f"module-{module_id}-%s",
        )
        if form.is_bound and form.is_valid():
            module.content = {"html": form.cleaned_data["html"]}
            module.save(update_fields=["content"])
            messages.success(request, "Der Inhalt wurde gespeichert.")
            return redirect("stations:edit_station", station_id=station.pk)
        module_forms.append((module, form))

    return render(
        request,
        "stations/edit_station.html",
        {"station": station, "module_forms": module_forms},
    )


def willkommen(request):
    context: dict[str, str] = {"eins": "Willkommen im Labor",
                               "zwei": "Dies ist ein interaktives Labor"
                               }
    
    return render(request, 'stations/willkommen.html', context)
