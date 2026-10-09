from django.contrib import admin
from django.urls import include, path
from apps.core.views import iniciar_sesion


urlpatterns = [
    path("", iniciar_sesion, name="inicio"),

    path(
        "admin/",
        admin.site.urls,
    ),

    path(
        "login/",
        include("apps.core.urls"),
    ),

    path(
        "academico/",
        include("apps.academico.urls"),
    ),
]