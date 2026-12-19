import debug_toolbar

from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from documents import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path(
        "optimization/unoptimized/",
        views.unoptimized_demo,
        name="unoptimized_demo",
    ),

    path(
        "optimization/optimized/",
        views.optimized_demo,
        name="optimized_demo",
    ),
]

if settings.DEBUG:
    urlpatterns += [
        path("__debug__/", include(debug_toolbar.urls)),
    ]