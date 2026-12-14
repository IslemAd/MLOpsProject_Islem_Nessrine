# Rapport comparatif — Kubeflow Pipelines vs Airflow (Lab 2)

**Binôme :** Islem Adouni et Nessrine
**Date :** 14/12/2026
**Machine :** 4 vCPU, 12 Go de RAM configurés, Ubuntu 24.04.3 LTS
**Dataset :** german-credit

## 1. Contexte

Ce laboratoire consiste à construire et exécuter un pipeline de scoring du risque de crédit composé de six étapes : téléchargement, validation, préparation des données, entraînement, évaluation et enregistrement du modèle. Le dataset German Credit provient du dépôt UCI et contient 1 000 observations, réparties en 800 observations d'entraînement et 200 de test. Le même traitement est orchestré avec Kubeflow Pipelines (KFP) et Apache Airflow. Les deux solutions utilisent MLflow pour le suivi et l'enregistrement des modèles.

## 2. Résultats quantitatifs

| Mesure | KFP | Airflow |
|---|---|---|
| Installation de zéro | Non mesurée | Non mesurée |
| Temps jusqu'au premier run réussi | Non mesuré | Non mesuré |
| Durée d'un run complet | Non mesurée | Environ 1,9 min |
| Relance avec les mêmes paramètres | Cache constaté, durée non mesurée | Durée non mesurée |
| Lignes de code de l'orchestrateur | 92 | 73 |
| Mémoire consommée | Non isolée | Environ 1,93 Gio |

Les lignes de code correspondent à scoring_pipeline.py pour KFP et scoring_dag.py pour Airflow. Les composants métier partagés ne sont pas inclus. La mémoire Airflow est une mesure instantanée obtenue avec Docker Stats.

Le pipeline KFP a réussi et a enregistré ses résultats dans MLflow : ROC AUC d'environ 0,809 et coût métier de 108. Le second lancement a montré la réutilisation de tâches mises en cache, tandis que l'entraînement a été réexécuté. Avec Airflow, les six tâches du DAG ont réussi. Le lancement a également créé un run MLflow identifié par le tag launched_by=airflow. Le test local de téléchargement et de validation a réussi : 1 000 lignes traitées, six contrôles réussis et aucune erreur.

## 3. Analyse qualitative

### Developer Experience

KFP est bien adapté aux pipelines de machine learning. Il propose des composants avec des entrées et sorties typées, une visualisation du pipeline et une gestion native des artefacts. Airflow propose une définition claire des dépendances entre tâches et une interface pratique pour suivre les exécutions. Avec KubernetesPodOperator, il faut cependant gérer plus explicitement le partage des données, notamment avec S3 et XCom.

### Scaling

KFP facilite l'exécution distribuée des composants sous forme de pods Kubernetes et permet de configurer les ressources de chaque étape. Airflow permet également le parallélisme des tâches et l'utilisation de KubernetesPodOperator. Dans ce laboratoire, le DAG Airflow est séquentiel ; le parallélisme réel n'a donc pas été comparé.

### Debugging

Les deux outils donnent accès aux journaux d'exécution et à l'état des tâches depuis leur interface. KFP facilite l'identification des artefacts et des étapes réutilisées grâce au cache. Airflow permet d'inspecter les logs de chaque tâche et les échanges via XCom.

## 4. Recommandation

KFP est recommandé pour les projets centrés sur le machine learning qui nécessitent une gestion native des artefacts, du cache, des ressources et de la traçabilité des expériences. Airflow convient davantage aux organisations qui souhaitent orchestrer des workflows de données variés, avec des planifications et des intégrations multiples. Le choix dépend donc du besoin principal et des compétences disponibles dans l'équipe. Les deux outils peuvent fonctionner avec MLflow pour assurer le suivi des modèles.

## 5. Limites de la comparaison

Ce laboratoire est réalisé sur une machine virtuelle et un cluster Kubernetes local de type kind. Il ne permet pas de conclure sur les performances à grande échelle ou en production. Le test ne couvre pas un déploiement KFP sur un véritable cluster GKE, ni Airflow avec KubernetesExecutor. Les tests de hot-reload, de panne volontaire et de parallélisme réel n'ont pas été chronométrés ou comparés. Certaines mesures de temps et de mémoire restent donc indisponibles. Une expérimentation sur une infrastructure de production serait nécessaire pour confirmer ces résultats.
