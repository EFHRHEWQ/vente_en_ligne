from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import DossierMedical, DocumentMedical, Traitement, JournalAccesDossier
from .forms import DossierMedicalForm, DocumentMedicalForm, TraitementForm
from personnel.models import Personnel

def is_medecin(user):
    return hasattr(user, 'personnel') and user.personnel.role == 'medecin'

def is_admin(user):
    return user.is_superuser or (hasattr(user, 'personnel') and user.personnel.role == 'admin')

@login_required
def liste_dossiers(request):
    if is_admin(request.user) or is_medecin(request.user):
        dossiers = DossierMedical.objects.all()
    else:
        dossiers = DossierMedical.objects.none()
    return render(request, "dossiers/liste.html", {"dossiers": dossiers})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_medecin(u))
def ajouter_dossier(request):
    if request.method == "POST":
        form = DossierMedicalForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("liste_dossiers")
    else:
        form = DossierMedicalForm()
    return render(request, "dossiers/ajouter.html", {"form": form})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_medecin(u))
def modifier_dossier(request, pk):
    dossier = get_object_or_404(DossierMedical, pk=pk)
    if request.method == "POST":
        form = DossierMedicalForm(request.POST, request.FILES, instance=dossier)
        if form.is_valid():
            form.save()
            return redirect("liste_dossiers")
    else:
        form = DossierMedicalForm(instance=dossier)
    return render(request, "dossiers/modifier.html", {"form": form, "dossier": dossier})

@login_required
@user_passes_test(is_admin)
def supprimer_dossier(request, pk):
    dossier = get_object_or_404(DossierMedical, pk=pk)
    if request.method == "POST":
        dossier.delete()
        return redirect("liste_dossiers")
    return render(request, "dossiers/supprimer.html", {"dossier": dossier})

@login_required
def ajouter_document(request, dossier_id):
    dossier = get_object_or_404(DossierMedical, pk=dossier_id)
    if request.method == "POST":
        form = DocumentMedicalForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.dossier = dossier
            doc.ajoute_par = request.user.personnel if hasattr(request.user, 'personnel') else None
            doc.save()
            return redirect('liste_documents', dossier_id=dossier.id)
    else:
        form = DocumentMedicalForm()
    return render(request, "dossiers/ajouter_document.html", {"form": form, "dossier": dossier})

@login_required
def liste_documents(request, dossier_id):
    dossier = get_object_or_404(DossierMedical, pk=dossier_id)
    documents = dossier.documents.all().order_by('-date_ajout')
    return render(request, "dossiers/liste_documents.html", {"dossier": dossier, "documents": documents})

@login_required
def ajouter_traitement(request, dossier_id):
    dossier = get_object_or_404(DossierMedical, pk=dossier_id)
    if request.method == "POST":
        form = TraitementForm(request.POST)
        if form.is_valid():
            traitement = form.save(commit=False)
            traitement.dossier = dossier
            traitement.ajoute_par = request.user.personnel if hasattr(request.user, 'personnel') else None
            traitement.save()
            JournalAccesDossier.objects.create(dossier=dossier, utilisateur=request.user, action="ajout_traitement", details=traitement.medicament)
            return redirect('liste_traitements', dossier_id=dossier.id)
    else:
        form = TraitementForm()
    return render(request, "dossiers/ajouter_traitement.html", {"form": form, "dossier": dossier})

@login_required
def liste_traitements(request, dossier_id):
    dossier = get_object_or_404(DossierMedical, pk=dossier_id)
    traitements = dossier.traitements.all().order_by('-date_debut')
    JournalAccesDossier.objects.create(dossier=dossier, utilisateur=request.user, action="consultation_traitements")
    return render(request, "dossiers/liste_traitements.html", {"dossier": dossier, "traitements": traitements})

@login_required
def liste_journal_acces(request, dossier_id):
    dossier = get_object_or_404(DossierMedical, pk=dossier_id)
    journal = JournalAccesDossier.objects.filter(dossier=dossier).order_by('-date')
    return render(request, "dossiers/journal_acces.html", {"dossier": dossier, "journal": journal})
