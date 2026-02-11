from django.urls import path
from . import views

urlpatterns = [
    path("", views.police_dashboard, name="police_dashboard"),
    path("valider/<int:id>/", views.valider_police, name="valider_police"),
    path("traite/<int:id>/", views.police_traite, name="police_traite"),
]
