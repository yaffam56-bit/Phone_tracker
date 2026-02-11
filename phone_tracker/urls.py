from django.contrib import admin
from django.urls import path, include
from . import views   # pour la page d’accueil

urlpatterns = [
    path("", views.home, name="home"),  # Page d’accueil
    path("admin/", admin.site.urls),

    # Comptes utilisateurs
    path("accounts/", include("accounts.urls")),

    # Rapports
    path("reports/", include("reports.urls")),

    # Panneaux selon les rôles
    path("admin-panel/", include("admin_panel.urls")),
    path("employee/", include("employee_panel.urls")),
    path("police/", include("police_panel.urls")),
]
