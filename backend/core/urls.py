from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# token endpoints are provided by the accounts app

urlpatterns = [
    path("admin/", admin.site.urls),

    # AUTH (login/refresh are routed in accounts.urls)
    path("api/auth/", include("accounts.urls")),  # 👈 signup, login, refresh

    # YOUR EXISTING API
    path("api/", include("equipment.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)