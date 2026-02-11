from django.urls import path
from . import views

urlpatterns = [
    path("", views.employee_dashboard, name="employee_dashboard"),
    path("valider/<int:id>/", views.valider_dossier, name="valider_dossier"),
]
