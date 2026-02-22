# Application d'Analyse d'Investissement Immobilier

## Pour DJM Corp

### Fonctionnalités

- Analyse complète d'un bien immobilier
- Estimation automatique du loyer selon la ville
- Calcul de rentabilité brute et nette
- Évaluation du prix par rapport au marché
- Cashflow mensuel
- Recommandation d'investissement
- Sauvegarde des analyses
- Historique complet

### Installation

```bash
cd invest_immobilier
pip install -r requirements.txt
```

### Lancement

```bash
streamlit run app.py
```

### Utilisation

1. Remplissez les informations du bien (adresse, surface, prix...)
2. Indiquez si des travaux sont prévus
3. Le loyer est estimé automatiquement selon la ville
4. Cliquez sur "Lancer l'analyse"
5. Consultez la rentabilité et la recommandation
6. Sauvegardez l'analyse si elle est intéressante

### Base de données des loyers

Les loyers de référence sont intégrés pour les principales villes françaises :
- Paris, Lyon, Marseille, Bordeaux, Lille, Strasbourg, Nantes, Toulouse, Nice

### Formules utilisées

- **Rentabilité brute** = (Loyer annuel / Investissement total) × 100
- **Rentabilité nette** = (Revenu net annuel / Investissement total) × 100
- **Investissement total** = Prix d'achat + Frais notaire (8%) + Travaux
- **Revenu net** = Loyer effectif - Charges annuelles