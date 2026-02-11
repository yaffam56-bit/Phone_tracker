from django.urls import path
from . import views

urlpatterns = [
    path("", views.admin_dashboard, name="admin_dashboard"),
    path("stats/", views.stats_dashboard, name="stats_dashboard"),
    path("valider/<int:id>/", views.valider_employe, name="valider_employe"),
    path("transmettre/<int:id>/", views.transmettre_police, name="transmettre_police"),
    path("traite/<int:id>/", views.marquer_traite, name="marquer_traite"),
]
