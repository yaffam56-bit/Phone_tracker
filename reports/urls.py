from django.urls import path
from . import views

urlpatterns = [
    path("declare/", views.declare_phone, name="declare_phone"),
    path("suivi/", views.suivi_dossier, name="suivi_dossier"),
    path("export-pdf/<int:id>/", views.export_pdf, name="export_pdf"),
]
