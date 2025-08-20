from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_factures, name='liste_factures'),
    path('ajouter/', views.ajouter_facture, name='ajouter_facture'),
    path('modifier/<int:pk>/', views.modifier_facture, name='modifier_facture'),
    path('supprimer/<int:pk>/', views.supprimer_facture, name='supprimer_facture'),
    path('paiement/<int:facture_id>/', views.ajouter_paiement, name='ajouter_paiement'),
    path('historique/<int:patient_id>/', views.historique_paiements, name='historique_paiements'),
    path('export/excel/', views.export_factures_excel, name='export_factures_excel'),
    path('recu/<int:paiement_id>/pdf/', views.export_recu_pdf, name='export_recu_pdf'),
    path('rapport/pdf/', views.export_rapport_financier_pdf, name='export_rapport_financier_pdf'),
]
