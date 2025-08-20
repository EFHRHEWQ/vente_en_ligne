# Application de gestion de clinique

Ce projet est une application web centralisée pour la gestion complète d'une clinique :
- Gestion des patients
- Gestion du personnel médical et administratif
- Gestion des consultations et rendez-vous
- Gestion des dossiers médicaux
- Gestion des factures et paiements

## Technologies
- Django (backend)
- SQLite (base de données)
- Bootstrap ou TailwindCSS (design moderne)

## Lancement rapide
1. Cloner le projet ou ouvrir ce dossier.
2. Installer les dépendances Python (Django, crispy-forms, weasyprint, etc.).
3. Lancer les migrations :
   ```bash
   python manage.py migrate
   ```
4. Démarrer le serveur :
   ```bash
   python manage.py runserver
   ```
5. Accéder à l'application sur http://127.0.0.1:8000/

## Sauvegarde de la base de données
- Sauvegarder `db.sqlite3` régulièrement.
- Export :
  ```bash
  python manage.py dumpdata > sauvegarde.json
  ```
- Restauration :
  ```bash
  python manage.py loaddata sauvegarde.json
  ```

## Sécurité
- Authentification Django, gestion des rôles, permissions par décorateurs.
- Mots de passe chiffrés.

## Export PDF
- Export de la liste des patients via `/patients/export/pdf/` (WeasyPrint).

## Documentation utilisateur
- Voir `GUIDE_UTILISATEUR.md`.

## Déploiement sur Render (hébergement gratuit)

### Prérequis
- Avoir un compte gratuit sur https://render.com
- Ce dépôt doit être sur GitHub (ou importer le code sur Render via GitHub)

### Étapes de déploiement
1. **Créer un nouveau service Web sur Render**
   - Type : Web Service
   - Source : Connecter votre dépôt GitHub contenant ce projet
2. **Configuration automatique**
   - Render détecte automatiquement le fichier `render.yaml` et configure :
     - Commande de build : `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
     - Commande de démarrage : `gunicorn clinique.wsgi:application`
   - Les variables d’environnement suivantes sont générées :
     - `DJANGO_SECRET_KEY` (aléatoire)
     - `DJANGO_DEBUG=false`
     - `DATABASE_URL` (PostgreSQL géré par Render)
3. **Déploiement**
   - Render installe les dépendances, applique les migrations, collecte les fichiers statiques et lance l’application.
   - L’URL publique de votre clinique sera affichée (ex : https://clinique-premium.onrender.com)

### Importer les données de test (fixtures)
Dans l’onglet Shell de Render, exécutez :
```bash
python manage.py loaddata fixtures_exemple_complet.json
python manage.py loaddata fixtures_typeconsultation.json
```

### Conseils post-déploiement
- Vérifiez l’accès à l’admin Django : `/admin/`
- Testez la création de patients, consultations, factures, paiements…
- Les fichiers statiques et médias sont gérés automatiquement (Whitenoise + configuration Render)
- Pour restaurer une sauvegarde :
```bash
python manage.py loaddata sauvegarde.json
```

### Personnalisation
- Ajoutez votre logo dans `static/documents/` et modifiez le template `base.html` si besoin.
- Pour changer le favicon, remplacez le fichier dans `static/` et adaptez le `<head>` du template.

---

Pour toute question ou amélioration, ouvrez une issue ou contactez l’auteur.
