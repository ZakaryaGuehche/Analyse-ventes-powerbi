import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

np.random.seed(42)

REGIONS = {
    'Ile-de-France': {'weight': 0.30, 'factor': 1.15},
    'Auvergne-Rhone-Alpes': {'weight': 0.15, 'factor': 1.05},
    'PACA': {'weight': 0.12, 'factor': 1.08},
    'Occitanie': {'weight': 0.10, 'factor': 0.95},
    'Nouvelle-Aquitaine': {'weight': 0.10, 'factor': 0.98},
    'Hauts-de-France': {'weight': 0.08, 'factor': 0.92},
    'Grand Est': {'weight': 0.08, 'factor': 0.93},
    'Bretagne': {'weight': 0.07, 'factor': 0.97}
}

CATEGORIES = {
    'Electronique': {
        'products': [
            {'name': 'Laptop Pro 15', 'price': 1299, 'cost': 890},
            {'name': 'Smartphone X12', 'price': 899, 'cost': 580},
            {'name': 'Tablette Air', 'price': 549, 'cost': 340},
            {'name': 'Ecouteurs BT Pro', 'price': 149, 'cost': 45},
            {'name': 'Montre Connectee', 'price': 299, 'cost': 150},
            {'name': 'Enceinte Portable', 'price': 79, 'cost': 28}
        ],
        'seasonality': {'Q1': 0.85, 'Q2': 0.90, 'Q3': 0.95, 'Q4': 1.40}
    },
    'Mode': {
        'products': [
            {'name': 'Veste Premium', 'price': 189, 'cost': 65},
            {'name': 'Jean Slim Fit', 'price': 79, 'cost': 22},
            {'name': 'Sneakers Urban', 'price': 129, 'cost': 42},
            {'name': 'T-shirt Basique', 'price': 29, 'cost': 8},
            {'name': 'Pull Cachemire', 'price': 149, 'cost': 48},
            {'name': 'Sac a Main Cuir', 'price': 199, 'cost': 70}
        ],
        'seasonality': {'Q1': 1.10, 'Q2': 0.90, 'Q3': 0.85, 'Q4': 1.20}
    },
    'Maison': {
        'products': [
            {'name': 'Aspirateur Robot', 'price': 399, 'cost': 180},
            {'name': 'Machine a Cafe', 'price': 249, 'cost': 95},
            {'name': 'Lampe Design LED', 'price': 89, 'cost': 25},
            {'name': 'Set Casseroles', 'price': 159, 'cost': 55},
            {'name': 'Literie Premium', 'price': 349, 'cost': 120},
            {'name': 'Diffuseur Huiles', 'price': 49, 'cost': 12}
        ],
        'seasonality': {'Q1': 1.15, 'Q2': 0.95, 'Q3': 0.85, 'Q4': 1.10}
    },
    'Sport': {
        'products': [
            {'name': 'Velo Electrique', 'price': 1499, 'cost': 820},
            {'name': 'Tapis de Yoga', 'price': 39, 'cost': 10},
            {'name': 'Halteres Set', 'price': 89, 'cost': 30},
            {'name': 'Montre Sport GPS', 'price': 249, 'cost': 100},
            {'name': 'Sac de Sport', 'price': 59, 'cost': 18},
            {'name': 'Tenue Running', 'price': 99, 'cost': 32}
        ],
        'seasonality': {'Q1': 1.20, 'Q2': 1.05, 'Q3': 0.90, 'Q4': 0.85}
    }
}

CANAUX = ['En ligne', 'Magasin', 'Marketplace']
CANAUX_WEIGHTS = [0.45, 0.35, 0.20]


def get_quarter(month):
    if month <= 3: return 'Q1'
    elif month <= 6: return 'Q2'
    elif month <= 9: return 'Q3'
    else: return 'Q4'


def generate_sales_data():
    # Table Produits
    produits = []
    prod_id = 1
    for cat_name, cat_info in CATEGORIES.items():
        for prod in cat_info['products']:
            produits.append({
                'produit_id': f'P{prod_id:04d}',
                'nom_produit': prod['name'],
                'categorie': cat_name,
                'prix_unitaire': prod['price'],
                'cout_unitaire': prod['cost'],
                'marge_pct': round((prod['price'] - prod['cost']) / prod['price'] * 100, 1)
            })
            prod_id += 1
    df_produits = pd.DataFrame(produits)

    # Table Clients
    prenoms = ['Emma', 'Lucas', 'Lea', 'Hugo', 'Chloe', 'Louis', 'Manon',
               'Raphael', 'Camille', 'Gabriel', 'Sarah', 'Arthur', 'Julie',
               'Nathan', 'Marie', 'Tom', 'Clara', 'Adam', 'Alice', 'Paul']
    noms = ['Martin', 'Bernard', 'Dubois', 'Thomas', 'Robert', 'Richard',
            'Petit', 'Durand', 'Leroy', 'Moreau', 'Simon', 'Laurent']

    clients = []
    for i in range(500):
        region = np.random.choice(
            list(REGIONS.keys()),
            p=[r['weight'] for r in REGIONS.values()]
        )
        clients.append({
            'client_id': f'C{i+1:04d}',
            'prenom': np.random.choice(prenoms),
            'nom': np.random.choice(noms),
            'region': region,
            'segment': np.random.choice(['Particulier', 'Professionnel', 'Premium'],
                                         p=[0.65, 0.25, 0.10]),
            'date_inscription': (datetime(2022, 1, 1) +
                                  timedelta(days=np.random.randint(0, 730))).strftime('%Y-%m-%d')
        })
    df_clients = pd.DataFrame(clients)

    # Table Ventes
    ventes = []
    vente_id = 1
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    current_date = start_date

    while current_date <= end_date:
        quarter = get_quarter(current_date.month)
        base_sales = np.random.poisson(25)

        if current_date.weekday() >= 5:
            base_sales = int(base_sales * 1.4)
        if current_date.month == 11 and current_date.day >= 25:
            base_sales = int(base_sales * 2.5)
        elif current_date.month == 12 and current_date.day <= 24:
            base_sales = int(base_sales * 1.8)
        elif current_date.month == 1 and current_date.day <= 15:
            base_sales = int(base_sales * 1.5)

        for _ in range(base_sales):
            cat_name = np.random.choice(list(CATEGORIES.keys()))
            cat = CATEGORIES[cat_name]
            prod = np.random.choice(range(len(cat['products'])))
            product = cat['products'][prod]

            quantite = np.random.choice([1, 2, 3, 4, 5],
                                         p=[0.55, 0.25, 0.12, 0.05, 0.03])
            client = df_clients.sample(1).iloc[0]
            canal = np.random.choice(CANAUX, p=CANAUX_WEIGHTS)
            remise_pct = np.random.choice([0, 5, 10, 15, 20, 30],
                                           p=[0.50, 0.15, 0.15, 0.10, 0.07, 0.03])

            prix_base = product['price']
            remise = prix_base * remise_pct / 100
            prix_final = (prix_base - remise) * quantite
            cout_total = product['cost'] * quantite
            marge = prix_final - cout_total

            prod_id_val = df_produits[df_produits['nom_produit'] == product['name']]['produit_id'].values[0]

            ventes.append({
                'vente_id': f'V{vente_id:06d}',
                'date': current_date.strftime('%Y-%m-%d'),
                'client_id': client['client_id'],
                'produit_id': prod_id_val,
                'categorie': cat_name,
                'nom_produit': product['name'],
                'quantite': quantite,
                'prix_unitaire': prix_base,
                'remise_pct': remise_pct,
                'montant_ht': round(prix_final, 2),
                'cout_total': round(cout_total, 2),
                'marge_brute': round(marge, 2),
                'canal': canal,
                'region': client['region']
            })
            vente_id += 1

        current_date += timedelta(days=1)

    df_ventes = pd.DataFrame(ventes)
    return df_ventes, df_produits, df_clients


def main():
    print("=" * 60)
    print("  GENERATION DES DONNEES DE VENTES")
    print("=" * 60)

    os.makedirs('data', exist_ok=True)

    print("\n> Generation en cours...")
    df_ventes, df_produits, df_clients = generate_sales_data()

    df_ventes.to_csv('data/ventes.csv', index=False, encoding='utf-8')
    df_produits.to_csv('data/produits.csv', index=False, encoding='utf-8')
    df_clients.to_csv('data/clients.csv', index=False, encoding='utf-8')

    print(f"\nFichiers generes :")
    print(f"   > data/ventes.csv    : {len(df_ventes):,} lignes")
    print(f"   > data/produits.csv  : {len(df_produits):,} lignes")
    print(f"   > data/clients.csv   : {len(df_clients):,} lignes")

    print(f"\n{'-' * 40}")
    print(f"  CA Total        : {df_ventes['montant_ht'].sum():,.0f} EUR")
    print(f"  Marge Totale    : {df_ventes['marge_brute'].sum():,.0f} EUR")
    print(f"  Panier Moyen    : {df_ventes['montant_ht'].mean():,.0f} EUR")
    print(f"  Nb Transactions : {len(df_ventes):,}")
    print(f"{'-' * 40}")
    print("\nDone!")


if __name__ == '__main__':
    main()