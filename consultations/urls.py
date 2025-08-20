from django.urls import path
from . import views, views_rdv

urlpatterns = [
    path('', views.liste_consultations, name='liste_consultations'),
    path('ajouter/', views.ajouter_consultation, name='ajouter_consultation'),
    path('modifier/<int:pk>/', views.modifier_consultation, name='modifier_consultation'),
    path('supprimer/<int:pk>/', views.supprimer_consultation, name='supprimer_consultation'),
    # Rendez-vous
    path('rendezvous/', views_rdv.liste_rendezvous, name='liste_rendezvous'),
    path('rendezvous/ajouter/', views_rdv.ajouter_rendezvous, name='ajouter_rendezvous'),
    path('rendezvous/attribuer/<int:pk>/', views_rdv.attribuer_medecin, name='attribuer_medecin'),
]
