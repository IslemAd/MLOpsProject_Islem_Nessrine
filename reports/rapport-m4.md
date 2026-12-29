# Rapport — Lab 4 : packaging du modèle

Binôme : Islem et Nessrine · Dataset : german-credit · Modèle : scoring-model v16

## 1. Comparatif des tailles

| Image | Taille Docker | Taille inspect | CVE HIGH + CRITICAL |
|---|---:|---:|---:|
| scoring-api:naive | 2,24 Go | 604,06 Mo | 459 |
| scoring-api:optimized | 536 Mo | 125,22 Mo | 65 |
| scoring-api:bentoml | 1,44 Go | 365,83 Mo | 224 |

Les deux méthodes de mesure sont présentées séparément.
L'image optimisée réduit la taille affichée par Docker de 76,1 % par rapport à la baseline.

## 2. Comparatif des latences

1000 appels par backend, après 10 appels de chauffe · x86_64 · Python 3.12.15

| Backend | P50 (ms) | P95 (ms) | P99 (ms) |
|---|---:|---:|---:|
| sklearn_pipeline | 7.842 | 20.198 | 28.556 |
| onnx_python | 0.077 | 0.222 | 0.250 |
| onnx_batch_100 | 0.414 | 1.050 | 1.208 |

ONNX est 101,4 fois plus rapide en latence médiane pour une prédiction unitaire.

## 3. Interprétation

L'image optimisée est plus légère grâce à Python slim, au build multi-stage et à la sélection des dépendances nécessaires à l'inférence. Elle ne contient pas le fichier .env et fonctionne avec un utilisateur non-root.

ONNX réduit le coût du prétraitement et des appels Python. La vérification sur 200 lignes confirme 100 % de décisions identiques à scikit-learn, avec un écart maximal de 8,73e-08.

Trivy détecte 459 vulnérabilités sur l'image naïve, dont 6 critiques, contre 65 sur l'image optimisée, sans vulnérabilité critique. BentoML présente 224 vulnérabilités, dont 3 critiques.

ModelScan détecte un opérateur dangereux dans le pickle de démonstration. Le modèle ONNX est ignoré par le scanner. L'analyse du fichier skops rencontre 11 erreurs de compatibilité avec NumPy ; elle ne constitue donc pas une validation complète de sa sécurité.

## 4. Choix recommandé

Nous recommandons FastAPI avec ONNX pour ce projet. Cette solution offre une faible latence, une image plus légère et des prédictions équivalentes au modèle initial. L'image est autonome, traçable et disponible dans le registry local sous le tag 1.0.0. Les vulnérabilités HIGH restantes devront être traitées avant une mise en production.

## 5. Pistes d'amélioration

- Réduire davantage les dépendances et mesurer le gain de taille sans modifier les prédictions.
- Mettre à jour les dépendances vulnérables et comparer les résultats Trivy.
- Effectuer des tests de charge pour mesurer le débit et la latence P95 sous trafic concurrent.
