# Application d'Analyse d'Investissement Immobilier
# Pour DJM Corp - Analyse complète des opportunités

import streamlit as st
import pandas as pd
import requests
import json
from datetime import datetime
import numpy as np

# Configuration page
st.set_page_config(
    page_title="Investissement Immobilier DJM",
    page_icon="🏠",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #028090;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #028090;
    }
    .success-text {
        color: #02C39A;
        font-weight: bold;
    }
    .danger-text {
        color: #e74c3c;
        font-weight: bold;
    }
    .warning-text {
        color: #f39c12;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def calculer_rentabilite(prix_achat, travaux, loyer_mensuel, charges_copro, taxe_fonciere, assurance, vacance=0.05):
    """Calcule la rentabilité brute et nette"""
    
    # Investissement total
    notaire = prix_achat * 0.08  # 8% frais de notaire
    investissement_total = prix_achat + notaire + travaux
    
    # Revenus annuels
    loyer_annuel = loyer_mensuel * 12
    loyer_effectif = loyer_annuel * (1 - vacance)
    
    # Charges annuelles
    charges_annuelles = (charges_copro * 12) + taxe_fonciere + assurance
    
    # Résultats
    revenu_net = loyer_effectif - charges_annuelles
    
    # Rentabilités
    rentabilite_brute = (loyer_annuel / investissement_total) * 100
    rentabilite_nette = (revenu_net / investissement_total) * 100
    
    # Cashflow mensuel
    cashflow_mensuel = revenu_net / 12
    
    return {
        'investissement_total': investissement_total,
        'notaire': notaire,
        'loyer_annuel': loyer_annuel,
        'loyer_effectif': loyer_effectif,
        'charges_annuelles': charges_annuelles,
        'revenu_net': revenu_net,
        'rentabilite_brute': rentabilite_brute,
        'rentabilite_nette': rentabilite_nette,
        'cashflow_mensuel': cashflow_mensuel
    }

def evaluer_prix(prix_m2_annonces, prix_m2_marque, surface):
    """Évalue si le prix est correct par rapport au marché"""
    prix_total_annonces = prix_m2_annonces * surface
    prix_total_marche = prix_m2_marque * surface
    
    ecart = ((prix_m2_annonces - prix_m2_marque) / prix_m2_marque) * 100
    
    if ecart <= -10:
        evaluation = "Bon affaire"
        couleur = "success-text"
    elif ecart <= 5:
        evaluation = "Prix correct"
        couleur = "success-text"
    elif ecart <= 15:
        evaluation = "Prix élevé"
        couleur = "warning-text"
    else:
        evaluation = "Trop cher"
        couleur = "danger-text"
    
    return {
        'prix_total_marche': prix_total_marche,
        'ecart_pourcent': ecart,
        'evaluation': evaluation,
        'couleur': couleur
    }

def estimer_loyer(surface, nb_pieces, ville, type_bien):
    """Estime le loyer selon le marché local"""
    # Base de données simplifiée des loyers au m² (à enrichir)
    loyers_m2 = {
        'Paris': {'studio': 35, 'T2': 32, 'T3': 30, 'T4+': 28},
        'Lyon': {'studio': 25, 'T2': 23, 'T3': 21, 'T4+': 19},
        'Marseille': {'studio': 20, 'T2': 18, 'T3': 16, 'T4+': 15},
        'Bordeaux': {'studio': 22, 'T2': 20, 'T3': 18, 'T4+': 17},
        'Lille': {'studio': 18, 'T2': 16, 'T3': 15, 'T4+': 14},
        'Strasbourg': {'studio': 19, 'T2': 17, 'T3': 16, 'T4+': 15},
        'Nantes': {'studio': 20, 'T2': 18, 'T3': 17, 'T4+': 16},
        'Toulouse': {'studio': 19, 'T2': 17, 'T3': 16, 'T4+': 15},
        'Nice': {'studio': 24, 'T2': 22, 'T3': 20, 'T4+': 18},
        'Autre': {'studio': 15, 'T2': 14, 'T3': 13, 'T4+': 12}
    }
    
    # Déterminer le type de pièces
    if nb_pieces == 1:
        type_key = 'studio'
    elif nb_pieces == 2:
        type_key = 'T2'
    elif nb_pieces == 3:
        type_key = 'T3'
    else:
        type_key = 'T4+'
    
    # Ajustement selon type de bien
    ajustement = 1.0
    if type_bien == 'Maison':
        ajustement = 0.9  # Les maisons se louent un peu moins cher au m²
    
    loyer_m2 = loyers_m2.get(ville, loyers_m2['Autre']).get(type_key, 15)
    loyer_estime = loyer_m2 * surface * ajustement
    
    return {
        'loyer_m2': loyer_m2,
        'loyer_estime': loyer_estime,
        'loyer_fourchette_min': loyer_estime * 0.9,
        'loyer_fourchette_max': loyer_estime * 1.1
    }

# Header
st.markdown('<p class="main-header">🏠 Analyse d\'Investissement Immobilier</p>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar - Navigation
st.sidebar.header("📋 Navigation")
page = st.sidebar.radio(
    "Choisir une section:",
    ["Nouvelle Analyse", "Historique", "Paramètres"]
)

if page == "Nouvelle Analyse":
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Localisation")
        adresse = st.text_input("Adresse complète", placeholder="12 Rue de la Paix, 75000 Paris")
        ville = st.selectbox("Ville", ['Paris', 'Lyon', 'Marseille', 'Bordeaux', 'Lille', 'Strasbourg', 'Nantes', 'Toulouse', 'Nice', 'Autre'])
        
        st.subheader("🏢 Caractéristiques du bien")
        type_bien = st.selectbox("Type de bien", ['Appartement', 'Maison'])
        surface = st.number_input("Surface (m²)", min_value=1, max_value=500, value=50)
        nb_pieces = st.number_input("Nombre de pièces", min_value=1, max_value=10, value=2)
        etage = st.number_input("Étage", min_value=0, max_value=20, value=0)
        
    with col2:
        st.subheader("💰 Prix et Travaux")
        prix_achat = st.number_input("Prix d'achat (€)", min_value=0, value=200000, step=1000)
        
        travaux_prevus = st.checkbox("Travaux prévus ?")
        if travaux_prevus:
            cout_travaux = st.number_input("Coût estimé des travaux (€)", min_value=0, value=20000, step=1000)
            type_travaux = st.multiselect("Type de travaux", 
                ['Rénovation énergétique (RES020)', 'Rénovation complète', 'Cuisine', 'Salle de bain', 'Électricité', 'Plomberie', 'Peinture', 'Autre'])
        else:
            cout_travaux = 0
            type_travaux = []
        
        st.subheader("📊 Marché local")
        prix_m2_marche = st.number_input("Prix m² moyen dans le quartier (€)", min_value=0, value=4000, step=100)
        prix_m2_annonce = prix_achat / surface if surface > 0 else 0
        st.info(f"Prix m² de l'annonce: **{prix_m2_annonce:.0f} €/m²**")
    
    st.markdown("---")
    
    # Section Loyer
    st.subheader("💵 Estimation du loyer")
    
    col3, col4 = st.columns(2)
    
    with col3:
        estimation_auto = st.checkbox("Estimer automatiquement le loyer", value=True)
        
        if estimation_auto:
            estimation = estimer_loyer(surface, nb_pieces, ville, type_bien)
            loyer_mensuel = st.number_input("Loyer mensuel estimé (€)", 
                min_value=0, 
                value=int(estimation['loyer_estime']),
                step=50)
            st.caption(f"Fourchette estimée: {estimation['loyer_fourchette_min']:.0f}€ - {estimation['loyer_fourchette_max']:.0f}€")
        else:
            loyer_mensuel = st.number_input("Loyer mensuel (€)", min_value=0, value=800, step=50)
    
    with col4:
        st.subheader("📉 Charges")
        charges_copro = st.number_input("Charges copropriété mensuelles (€)", min_value=0, value=100, step=10)
        taxe_fonciere = st.number_input("Taxe foncière annuelle (€)", min_value=0, value=800, step=50)
        assurance = st.number_input("Assurance PNO annuelle (€)", min_value=0, value=200, step=20)
        vacance_locative = st.slider("Taux de vacance locative (%)", 0, 20, 5) / 100
    
    st.markdown("---")
    
    # Bouton d'analyse
    if st.button("🚀 Lancer l'analyse complète", type="primary"):
        
        # Calculs
        resultats = calculer_rentabilite(
            prix_achat, cout_travaux, loyer_mensuel, 
            charges_copro, taxe_fonciere, assurance, vacance_locative
        )
        
        evaluation_prix = evaluer_prix(prix_m2_annonce, prix_m2_marche, surface)
        
        # Affichage des résultats
        st.markdown("## 📊 Résultats de l'analyse")
        
        # Métriques principales
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        
        with col_m1:
            st.metric(
                "Investissement total",
                f"{resultats['investissement_total']:,.0f} €",
                f"Notaire: {resultats['notaire']:,.0f} €"
            )
        
        with col_m2:
            st.metric(
                "Rentabilité brute",
                f"{resultats['rentabilite_brute']:.2f} %"
            )
        
        with col_m3:
            st.metric(
                "Rentabilité nette",
                f"{resultats['rentabilite_nette']:.2f} %"
            )
        
        with col_m4:
            couleur_cf = "normal" if resultats['cashflow_mensuel'] > 0 else "inverse"
            st.metric(
                "Cashflow mensuel",
                f"{resultats['cashflow_mensuel']:,.0f} €",
                delta_color=couleur_cf
            )
        
        st.markdown("---")
        
        # Évaluation du prix
        st.subheader("🏷️ Évaluation du prix d'achat")
        
        col_e1, col_e2 = st.columns(2)
        
        with col_e1:
            st.markdown(f"""
            <div class="metric-card">
                <h4>Prix du marché estimé</h4>
                <h2>{evaluation_prix['prix_total_marche']:,.0f} €</h2>
                <p>Basé sur {prix_m2_marche} €/m²</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_e2:
            couleur_eval = evaluation_prix['couleur']
            st.markdown(f"""
            <div class="metric-card">
                <h4>Évaluation</h4>
                <h2 class="{couleur_eval}">{evaluation_prix['evaluation']}</h2>
                <p>Écart avec le marché: {evaluation_prix['ecart_pourcent']:+.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Recommandation
        st.markdown("---")
        st.subheader("🎯 Recommandation")
        
        if resultats['rentabilite_nette'] >= 8 and evaluation_prix['ecart_pourcent'] <= 5:
            st.success("✅ **BON INVESTISSEMENT** - Rentabilité élevée et prix correct")
        elif resultats['rentabilite_nette'] >= 5 and evaluation_prix['ecart_pourcent'] <= 10:
            st.warning("⚠️ **INVESTISSEMENT MOYEN** - À négocier ou améliorer")
        else:
            st.error("❌ **MAUVAIS INVESTISSEMENT** - Rentabilité faible ou prix trop élevé")
        
        # Détails
        with st.expander("📋 Voir les détails complets"):
            
            col_d1, col_d2 = st.columns(2)
            
            with col_d1:
                st.write("**Investissement**")
                st.write(f"- Prix d'achat: {prix_achat:,.0f} €")
                st.write(f"- Frais notaire: {resultats['notaire']:,.0f} €")
                st.write(f"- Travaux: {cout_travaux:,.0f} €")
                st.write(f"- **Total: {resultats['investissement_total']:,.0f} €**")
            
            with col_d2:
                st.write("**Revenus et charges**")
                st.write(f"- Loyer annuel: {resultats['loyer_annuel']:,.0f} €")
                st.write(f"- Loyer effectif (vacance): {resultats['loyer_effectif']:,.0f} €")
                st.write(f"- Charges annuelles: {resultats['charges_annuelles']:,.0f} €")
                st.write(f"- **Revenu net: {resultats['revenu_net']:,.0f} €**")
        
        # Sauvegarde
        if st.button("💾 Sauvegarder cette analyse"):
            analyse_data = {
                'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                'adresse': adresse,
                'ville': ville,
                'type_bien': type_bien,
                'surface': surface,
                'nb_pieces': nb_pieces,
                'prix_achat': prix_achat,
                'travaux': cout_travaux,
                'investissement_total': resultats['investissement_total'],
                'loyer_mensuel': loyer_mensuel,
                'rentabilite_brute': resultats['rentabilite_brute'],
                'rentabilite_nette': resultats['rentabilite_nette'],
                'cashflow_mensuel': resultats['cashflow_mensuel'],
                'evaluation_prix': evaluation_prix['evaluation']
            }
            
            # Sauvegarder dans un fichier JSON
            try:
                with open('analyses.json', 'r') as f:
                    analyses = json.load(f)
            except:
                analyses = []
            
            analyses.append(analyse_data)
            
            with open('analyses.json', 'w') as f:
                json.dump(analyses, f, indent=2)
            
            st.success("Analyse sauvegardée !")

elif page == "Historique":
    st.header("📚 Historique des analyses")
    
    try:
        with open('analyses.json', 'r') as f:
            analyses = json.load(f)
        
        if analyses:
            df = pd.DataFrame(analyses)
            st.dataframe(df)
            
            # Export CSV
            csv = df.to_csv(index=False)
            st.download_button(
                "📥 Télécharger en CSV",
                csv,
                "analyses_investissement.csv",
                "text/csv"
            )
        else:
            st.info("Aucune analyse sauvegardée")
    except:
        st.info("Aucune analyse sauvegardée")

elif page == "Paramètres":
    st.header("⚙️ Paramètres")
    
    st.subheader("Base de données des loyers")
    st.write("Les loyers de référence sont basés sur les données moyennes du marché.")
    st.write("Vous pouvez les ajuster selon votre expérience locale.")
    
    st.subheader("Frais de notaire")
    st.write("Taux actuel: 8% (à ajuster selon le département)")
    
    st.subheader("À venir")
    st.write("- Intégration API MeilleursAgents pour les prix du marché")
    st.write("- Intégration API SeLoger pour les annonces")
    st.write("- Simulation de crédit avec taux d'intérêt")
    st.write("- Export PDF des analyses")

# Footer
st.markdown("---")
st.caption("DJM Corp - Application d'analyse d'investissement immobilier")