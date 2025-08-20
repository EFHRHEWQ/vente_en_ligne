from facturation.models import Facture

print("\n--- Diagnostic des paiements par facture ---\n")
for facture in Facture.objects.all():
    paiements = list(facture.paiements.all())
    print(f"Facture #{facture.id} | Patient: {facture.patient} | Montant: {facture.montant} | Payée: {facture.payee}")
    if paiements:
        total = sum(p.montant for p in paiements)
        print(f"  Paiements liés: {len(paiements)} | Total payé: {total}")
        for p in paiements:
            print(f"    - Paiement #{p.id} | Montant: {p.montant} | Mode: {p.get_mode_display()} | Date: {p.date_paiement:%d/%m/%Y %H:%M}")
        if not facture.payee and total >= facture.montant:
            print("  [INCOHÉRENCE] Facture non marquée payée alors que le total payé couvre le montant !")
        if facture.payee and total < facture.montant:
            print("  [INCOHÉRENCE] Facture marquée payée mais le total payé est insuffisant !")
    else:
        print("  Aucun paiement lié à cette facture.")
    print()
print("--- Fin du diagnostic ---\n")
