# Analyse de Ventes et Reporting

## Description
Analyse complete des donnees de ventes d'une entreprise de retail. Pipeline de donnees depuis le nettoyage jusqu'a la creation de visualisations pour le suivi du chiffre d'affaires, des marges et de la performance commerciale par region, categorie et canal de vente.

## Objectifs
- Nettoyer et preparer les donnees de ventes (ETL)
- Analyser les tendances de CA et de marge
- Identifier les produits et regions les plus performants
- Analyser la performance par canal de vente
- Fournir des donnees pretes pour un dashboard Power BI

## Dataset
- 500 clients repartis sur 8 regions de France
- 24 produits dans 4 categories (Electronique, Mode, Maison, Sport)
- 2 ans de donnees de ventes (2023-2024)
- 3 canaux de vente (En ligne, Magasin, Marketplace)

## Technologies
- Python (Pandas, Matplotlib, Seaborn)
- SQL (requetes d'analyse)
- Power BI (dashboard interactif)
- Excel (export et TCD)

## KPIs suivis
| KPI | Description |
|-----|------------|
| CA Total | Chiffre d'affaires cumule |
| Marge Brute | Marge en pourcentage du CA |
| Panier Moyen | CA divise par le nombre de transactions |
| Top Produits | Produits les plus vendus |
| CA par Region | Performance geographique |

## Visualisations

### Evolution du CA Mensuel
![CA Mensuel](outputs/ca_mensuel.png)

### Top Produits et Categories
![Top Produits](outputs/top_produits.png)

### Performance par Region
![Regions](outputs/ventes_region.png)

### CA par Canal de Vente
![Canal](outputs/ventes_canal.png)

## Installation
```bash
pip install -r requirements.txt
python generate_data.py
python analysis.py