# Mission autonome — Lab 3

**Binôme : Islem et Nessrine**

## 1. Le problème
Un export peut dupliquer une demande de crédit et faire disparaître une autre demande de la même classe. Le nombre de lignes et le taux de la cible restent inchangés.

## 2. La démarche
Avec pandas, nous avons constaté 0 doublon dans le fichier propre, puis remplacé une demande par une copie exacte de la première, dans la même classe. Le contrat initial a accepté le fichier. Nous avons ajouté `ExpectCompoundColumnsToBeUnique(column_list=cfg.columns, ignore_row_if="never")` dans le générateur. Une double insertion initiale (69 contrôles) a été corrigée pour obtenir 68 contrôles.

## 3. La preuve

Avant : `python -m src.validate_data /tmp/dataset_duplicate.csv`
```json
{
  "success": true,
  "n_checks": 67,
  "n_failed": 0,
  "failed": [],
  "rows": 1000,
  "positive_rate": 0.3,
  "suite": "scoring_contract"
}
```

Après `python -m src.validate_data --build-suite` : 68 attentes.

`python -m src.validate_data /tmp/dataset_duplicate.csv` (retour 1)
```json
{
  "success": false,
  "n_checks": 68,
  "n_failed": 1,
  "failed": [
    "expect_compound_columns_to_be_unique"
  ],
  "rows": 1000,
  "positive_rate": 0.3,
  "suite": "scoring_contract"
}
```

`python -m src.validate_data` (retour 0)
```json
{
  "success": true,
  "n_checks": 68,
  "n_failed": 0,
  "failed": [],
  "rows": 1000,
  "positive_rate": 0.3,
  "suite": "scoring_contract"
}
```

## 4. Les limites
Ce contrôle détecte uniquement les copies exactes. Deux demandes légitimes peuvent avoir des caractéristiques identiques ; un identifiant unique de demande serait préférable. Les doublons partiels ne sont pas détectés.
