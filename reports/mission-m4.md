# Mission autonome — Lab 4

Binôme : Islem et Nessrine

## 1. Le problème

L'image optimisée occupe 536 Mo selon Docker. Une partie de ses dépendances est inutile pour le serving du modèle ONNX.

## 2. La démarche

Nous avons utilisé docker history et du pour identifier les composants les plus volumineux : pandas (75 Mio), ONNX Runtime (67 Mio), NumPy et ses bibliothèques (70 Mio) et uvloop (17 Mio).

Nous avons créé un Dockerfile.light multi-stage et un fichier requirements.light.txt. Nous avons retiré pandas, utilisé Uvicorn sans ses extensions facultatives et désactivé la compilation des fichiers Python lors de l'installation.

Les imports pandas ont été déplacés dans les méthodes concernées, uniquement dans la copie de dataset_config.py embarquée dans l'image. Le code des autres labs reste inchangé.

## 3. La preuve

Commande : docker images scoring-api

| Image | Taille Docker | Taille inspect (octets) |
|---|---:|---:|
| scoring-api:optimized | 536 Mo | 125223678 |
| scoring-api:light | 364 Mo | 88566241 |

Réduction obtenue : 32,1 % selon Docker et 29,3 % selon docker inspect.

Commande de construction :

    docker build -f packaging/Dockerfile.light -t scoring-api:light --build-arg VERSION=1.0.0-light --build-arg MODEL_VERSION=16 .

Prédiction avant :

```json
{"model_version":"16","positive_class":"bad","threshold":0.3182,"predictions":[{"probability":0.5091253519058228,"prediction":1}]}

```

Prédiction après :

```json
{"model_version":"16","positive_class":"bad","threshold":0.3182,"predictions":[{"probability":0.5091253519058228,"prediction":1}]}
```

Comparaison Python : predictions strictement identiques.

GET /health : status=ok, model_loaded=true
Healthcheck Docker : healthy
Requête invalide : HTTP 422
Utilisateur : uid=10001(ml), gid=10001(ml)

## 4. Les limites

L'image légère est destinée uniquement à l'inférence. Les méthodes nécessitant pandas ne sont pas utilisables dans ce conteneur. Les performances sous forte charge restent à mesurer. La variante légère ne remplace pas l'image officielle dans le registry.
