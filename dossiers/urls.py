from django.urls import path
from . import views, views_hosp

urlpatterns = [
    path('', views.liste_dossiers, name='liste_dossiers'),
    path('ajouter/', views.ajouter_dossier, name='ajouter_dossier'),
    path('modifier/<int:pk>/', views.modifier_dossier, name='modifier_dossier'),
    path('supprimer/<int:pk>/', views.supprimer_dossier, name='supprimer_dossier'),
    # Hospitalisations
    path('hospitalisations/', views_hosp.liste_hospitalisations, name='liste_hospitalisations'),
    path('hospitalisations/ajouter/', views_hosp.ajouter_hospitalisation, name='ajouter_hospitalisation'),
    # Documents médicaux
    path('<int:dossier_id>/documents/', views.liste_documents, name='liste_documents'),
    path('<int:dossier_id>/documents/ajouter/', views.ajouter_document, name='ajouter_document'),
    # Traitements
    path('<int:dossier_id>/traitements/', views.liste_traitements, name='liste_traitements'),
    path('<int:dossier_id>/traitements/ajouter/', views.ajouter_traitement, name='ajouter_traitement'),
    # Journal d'accès
    path('<int:dossier_id>/journal/', views.liste_journal_acces, name='liste_journal_acces'),
]
