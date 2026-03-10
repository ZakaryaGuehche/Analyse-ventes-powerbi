-- CA total et marge
SELECT
    COUNT(*) AS nb_transactions,
    SUM(montant_ht) AS ca_total,
    SUM(marge_brute) AS marge_totale,
    ROUND(AVG(montant_ht), 2) AS panier_moyen
FROM ventes;

-- CA mensuel
SELECT
    DATE_TRUNC('month', date) AS mois,
    SUM(montant_ht) AS ca,
    SUM(marge_brute) AS marge,
    COUNT(*) AS nb_ventes
FROM ventes
GROUP BY DATE_TRUNC('month', date)
ORDER BY mois;

-- Top produits
SELECT
    nom_produit,
    categorie,
    SUM(montant_ht) AS ca,
    SUM(quantite) AS quantite_vendue
FROM ventes
GROUP BY nom_produit, categorie
ORDER BY ca DESC
LIMIT 15;

-- Performance regionale
SELECT
    region,
    SUM(montant_ht) AS ca,
    COUNT(DISTINCT client_id) AS nb_clients,
    ROUND(SUM(montant_ht) / COUNT(DISTINCT client_id), 2) AS ca_par_client
FROM ventes
GROUP BY region
ORDER BY ca DESC;

-- Analyse par canal
SELECT
    canal,
    SUM(montant_ht) AS ca,
    ROUND(AVG(montant_ht), 2) AS panier_moyen
FROM ventes
GROUP BY canal
ORDER BY ca DESC;