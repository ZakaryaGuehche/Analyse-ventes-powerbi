import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os
import warnings

warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (14, 7)
plt.rcParams['font.size'] = 12

COLORS = {
    'primary': '#3b82f6',
    'secondary': '#8b5cf6',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'palette': ['#3b82f6', '#8b5cf6', '#10b981', '#f59e0b',
                '#ef4444', '#06b6d4', '#ec4899', '#84cc16']
}

os.makedirs('outputs', exist_ok=True)


def separator(title):
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}\n")


def format_euros(x):
    return f"{x:,.0f} EUR"


separator("1. CHARGEMENT DES DONNEES")

df = pd.read_csv('data/ventes.csv')
df_produits = pd.read_csv('data/produits.csv')
df_clients = pd.read_csv('data/clients.csv')

df['date'] = pd.to_datetime(df['date'])
df['mois'] = df['date'].dt.to_period('M')
df['annee'] = df['date'].dt.year
df['mois_num'] = df['date'].dt.month

print(f"Ventes  : {len(df):,} transactions")
print(f"Periode : {df['date'].min().date()} -> {df['date'].max().date()}")


separator("2. KPIs GLOBAUX")

ca_total = df['montant_ht'].sum()
marge_totale = df['marge_brute'].sum()
marge_pct = (marge_totale / ca_total) * 100
nb_transactions = len(df)
panier_moyen = ca_total / nb_transactions
nb_clients = df['client_id'].nunique()

print(f"{'-' * 45}")
print(f"  CA Total          : {format_euros(ca_total)}")
print(f"  Marge Brute       : {format_euros(marge_totale)}")
print(f"  Taux de Marge     : {marge_pct:.1f} %")
print(f"  Nb Transactions   : {nb_transactions:,}")
print(f"  Panier Moyen      : {format_euros(panier_moyen)}")
print(f"  Nb Clients Actifs : {nb_clients}")
print(f"{'-' * 45}")


separator("3. ANALYSE TEMPORELLE")

ca_mensuel = df.groupby('mois').agg(
    ca=('montant_ht', 'sum'),
    marge=('marge_brute', 'sum'),
    nb_ventes=('vente_id', 'count')
).reset_index()

ca_mensuel['mois_str'] = ca_mensuel['mois'].astype(str)

fig, ax1 = plt.subplots(figsize=(16, 8))

ca_moyen = ca_mensuel['ca'].mean()
bars = ax1.bar(range(len(ca_mensuel)), ca_mensuel['ca'],
               color=COLORS['primary'], alpha=0.8, width=0.6)

for bar, val in zip(bars, ca_mensuel['ca']):
    if val > ca_moyen:
        bar.set_color(COLORS['success'])
    elif val < ca_moyen * 0.85:
        bar.set_color(COLORS['danger'])

ax1.axhline(ca_moyen, color=COLORS['warning'], linestyle='--',
            linewidth=2, alpha=0.7, label=f'Moyenne: {format_euros(ca_moyen)}')

ax2 = ax1.twinx()
ax2.plot(range(len(ca_mensuel)), ca_mensuel['marge'],
         color=COLORS['secondary'], linewidth=2.5, marker='o', markersize=6)

ax1.set_xlabel('Mois', fontsize=13)
ax1.set_ylabel('Chiffre d\'Affaires (EUR)', fontsize=13)
ax2.set_ylabel('Marge Brute (EUR)', fontsize=13)
ax1.set_title('Evolution du CA et de la Marge Mensuelle',
              fontsize=16, fontweight='bold')
ax1.set_xticks(range(len(ca_mensuel)))
ax1.set_xticklabels(ca_mensuel['mois_str'], rotation=45, ha='right', fontsize=9)
ax1.legend(fontsize=10)

plt.tight_layout()
plt.savefig('outputs/ca_mensuel.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: outputs/ca_mensuel.png")


separator("4. ANALYSE PAR CATEGORIE & PRODUIT")

top_produits = df.groupby('nom_produit').agg(
    ca=('montant_ht', 'sum'),
    quantite=('quantite', 'sum'),
    marge=('marge_brute', 'sum'),
    nb_ventes=('vente_id', 'count')
).sort_values('ca', ascending=False).head(15)

top_produits['marge_pct'] = (top_produits['marge'] / top_produits['ca'] * 100).round(1)

print("Top 10 Produits par CA :")
print(top_produits.head(10).to_string())

fig, axes = plt.subplots(1, 2, figsize=(18, 8))

top10 = top_produits.head(10)
colors_bar = [COLORS['palette'][i % len(COLORS['palette'])] for i in range(len(top10))]

axes[0].barh(range(len(top10)), top10['ca'], color=colors_bar, edgecolor='white')
axes[0].set_yticks(range(len(top10)))
axes[0].set_yticklabels(top10.index, fontsize=10)
axes[0].set_xlabel('Chiffre d\'Affaires (EUR)', fontsize=12)
axes[0].set_title('Top 10 Produits par CA', fontsize=14, fontweight='bold')
axes[0].invert_yaxis()

ca_cat = df.groupby('categorie')['montant_ht'].sum().sort_values(ascending=False)
axes[1].pie(ca_cat, labels=ca_cat.index, autopct='%1.1f%%',
            colors=COLORS['palette'][:len(ca_cat)],
            startangle=90, pctdistance=0.85,
            wedgeprops={'edgecolor': 'white', 'linewidth': 2})
centre = plt.Circle((0, 0), 0.60, fc='white')
axes[1].add_artist(centre)
axes[1].set_title('Repartition du CA par Categorie', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/top_produits.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: outputs/top_produits.png")


separator("5. ANALYSE PAR REGION")

ca_region = df.groupby('region').agg(
    ca=('montant_ht', 'sum'),
    marge=('marge_brute', 'sum'),
    nb_ventes=('vente_id', 'count'),
    nb_clients=('client_id', 'nunique')
).sort_values('ca', ascending=False)

ca_region['ca_par_client'] = ca_region['ca'] / ca_region['nb_clients']
ca_region['part_ca'] = (ca_region['ca'] / ca_region['ca'].sum() * 100).round(1)

print("Performance par Region :")
print(ca_region.to_string())

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

axes[0].barh(range(len(ca_region)), ca_region['ca'],
             color=COLORS['primary'], alpha=0.8, edgecolor='white')
axes[0].set_yticks(range(len(ca_region)))
axes[0].set_yticklabels(ca_region.index, fontsize=10)
axes[0].set_xlabel('CA (EUR)', fontsize=12)
axes[0].set_title('CA par Region', fontsize=14, fontweight='bold')
axes[0].invert_yaxis()

ca_region_sorted = ca_region.sort_values('ca_par_client', ascending=True)
colors_client = [COLORS['success'] if v > ca_region['ca_par_client'].mean()
                 else COLORS['primary'] for v in ca_region_sorted['ca_par_client']]

axes[1].barh(range(len(ca_region_sorted)), ca_region_sorted['ca_par_client'],
             color=colors_client, edgecolor='white')
axes[1].set_yticks(range(len(ca_region_sorted)))
axes[1].set_yticklabels(ca_region_sorted.index, fontsize=10)
axes[1].set_xlabel('CA par Client (EUR)', fontsize=12)
axes[1].set_title('CA Moyen par Client et Region', fontsize=14, fontweight='bold')
axes[1].axvline(ca_region['ca_par_client'].mean(), color=COLORS['danger'],
                linestyle='--', linewidth=2, label='Moyenne')
axes[1].legend()

plt.tight_layout()
plt.savefig('outputs/ventes_region.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: outputs/ventes_region.png")


separator("6. ANALYSE PAR CANAL")

ca_canal = df.groupby('canal').agg(
    ca=('montant_ht', 'sum'),
    marge=('marge_brute', 'sum'),
    nb_ventes=('vente_id', 'count'),
    panier_moyen=('montant_ht', 'mean')
).sort_values('ca', ascending=False)

ca_canal['marge_pct'] = (ca_canal['marge'] / ca_canal['ca'] * 100).round(1)

print("Performance par Canal :")
print(ca_canal.to_string())

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(range(len(ca_canal)), ca_canal['ca'],
              color=COLORS['palette'][:len(ca_canal)],
              edgecolor='white', linewidth=2, width=0.5)
ax.set_xticks(range(len(ca_canal)))
ax.set_xticklabels(ca_canal.index, fontsize=12)
ax.set_ylabel('CA (EUR)', fontsize=12)
ax.set_title('CA par Canal de Vente', fontsize=14, fontweight='bold')
for bar, val in zip(bars, ca_canal['ca']):
    ax.text(bar.get_x() + bar.get_width()/2, val + ca_total*0.005,
            format_euros(val), ha='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/ventes_canal.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: outputs/ventes_canal.png")


separator("7. EXPORT POUR POWER BI")

df_export = df.copy()
df_export['mois_annee'] = df_export['date'].dt.strftime('%Y-%m')
df_export['semaine'] = df_export['date'].dt.isocalendar().week.astype(int)
df_export['est_weekend'] = df_export['date'].dt.weekday >= 5

df_export.to_csv('data/ventes_clean.csv', index=False, encoding='utf-8')
print(f"Export : data/ventes_clean.csv ({len(df_export):,} lignes)")

print(f"\n{'=' * 60}")
print(f"  ANALYSE TERMINEE AVEC SUCCES")
print(f"{'=' * 60}")

print(f"\nOutputs generes :")
for f in sorted(os.listdir('outputs')):
    print(f"   > outputs/{f}")