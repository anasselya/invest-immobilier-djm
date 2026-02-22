# Workflow GitHub → Lovable

## Architecture

```
Vous (ordres)
    ↓
Moi (modifications code)
    ↓
GitHub (repository)
    ↓
Lovable (déploiement auto)
    ↓
Application live
```

## Étape 1: Créer le repo GitHub

1. Allez sur https://github.com/new
2. Nom du repo: `invest-immobilier-djm`
3. Description: "Application d'analyse d'investissement immobilier pour DJM Corp"
4. **Important**: Ne pas initialiser avec README (on a déjà les fichiers)
5. Créer le repository

## Étape 2: Connecter ce repo à GitHub

Après création, GitHub vous donne ces commandes:

```bash
git remote add origin https://github.com/VOTRE_USERNAME/invest-immobilier-djm.git
git branch -M main
git push -u origin main
```

## Étape 3: Connecter GitHub à Lovable

1. Allez sur https://lovable.dev
2. Connectez-vous avec votre compte GitHub
3. Cliquez sur "Import from GitHub"
4. Sélectionnez le repo `invest-immobilier-djm`
5. Lovable détecte automatiquement que c'est une app Streamlit

## Étape 4: Workflow de modification

### Vous me donnez un ordre:
> "Ajoute un calculateur de crédit"

### Je fais:
1. Modifie le code
2. Commit sur GitHub
3. Vous confirmez le changement

### Lovable fait:
1. Détecte le push sur GitHub
2. Redéploie automatiquement
3. Met à jour l'application live

## Commandes pour moi

Quand vous voulez une modification:

```
Toi: "Ajoute une section simulation de crédit"
Moi: Je modifie app.py → git commit → git push
Lovable: Déploie automatiquement
```

## Structure du repo

```
invest-immobilier-djm/
├── app.py              # Application principale
├── requirements.txt    # Dépendances
├── README.md           # Documentation
├── .gitignore         # Fichiers à ignorer
└── .github/
    └── workflows/     # CI/CD si besoin
```

## Prochaines étapes

1. **Vous**: Créez le repo GitHub vide
2. **Vous**: Donnez-moi l'URL du repo
3. **Moi**: Je connecte et pousse le code
4. **Vous**: Connectez à Lovable
5. **Vous**: Application live !

---

Prêt à créer le repo GitHub ?