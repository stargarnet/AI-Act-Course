## Données collectées
<!-- Listez chaque champ présent dans logs/audit.jsonl.
     Pour chaque champ, expliquez pourquoi il est nécessaire
     et pourquoi l'input brut n'est pas conservé. -->
- request_id : identifiant unique de chaque requête.
- model_version : version du modèle utilisé.
- git_sha : identifiant du commit Git pour retrouver le code.
- mlflow_run_id : identifiant de l'expérience d'entraînement.
- prediction : résultat de la prédiction.
- confidence : score de confiance de la prédiction.
- latency_ms : temps de réponse du modèle en millisecondes.
- user_id_pseudo : identifiant pseudonymisé de l'utilisateur.

Ces données sont collectées pour assurer la traçabilité,
faciliter le debugging, réaliser des audits et détecter
les incidents.

Les données d'entrée brutes ne sont pas conservées afin
de respecter le principe de minimisation des données
(article 5 du RGPD).

## Base légale (RGPD)
<!-- Quelle base légale justifie la collecte de ces logs ?
     Référencez les articles RGPD applicables (6.1.f ou 6.1.c).
     Si l'AI Act impose ce logging, précisez l'article concerné. -->
La collecte repose sur l'intérêt légitime
(article 6.1.f du RGPD), sous réserve de sa justification.

Le modèle Iris étant à risque minimal, les obligations
de logging de l'article 12 de l'AI Act ne s'appliquent pas.

Pour un système à haut risque soumis à ces obligations,
la base légale pourrait être l'article 6.1.c du RGPD
(obligation légale).

## Durée de conservation
<!-- Quelle durée minimale impose l'AI Act ?
     Quelle durée avez-vous retenue pour ce projet, et pourquoi ? -->
La durée de conservation retenue pour ce projet est
de 6 mois afin de permettre les audits et la détection
des incidents.

Cette durée correspond au minimum prévu par les articles
19 et 26 de l'AI Act pour les systèmes à haut risque
concernés, sauf disposition légale contraire.

## Protection des données
<!-- Comment les user_id sont-ils protégés ?
     Expliquez la différence entre pseudonymisation et anonymisation
     et justifiez le choix retenu ici. -->
Les identifiants des utilisateurs sont pseudonymisés.

La pseudonymisation permet de masquer l'identité directe
d'un utilisateur tout en permettant de relier ses requêtes.

L'anonymisation, au contraire, empêche raisonnablement
toute réidentification.

La pseudonymisation est retenue pour conserver
la traçabilité tout en protégeant les utilisateurs.

## Droits des utilisateurs
<!-- Comment un utilisateur peut-il exercer son droit d'accès,
     de rectification ou d'effacement sur ses logs ? -->
Les utilisateurs peuvent contacter le responsable
du traitement pour exercer leurs droits :

- Droit d'accès (article 15 du RGPD).
- Droit de rectification (article 16 du RGPD).
- Droit à l'effacement (article 17 du RGPD).
- Droit d'opposition (article 21 du RGPD).

Ces droits s'appliquent sous réserve des conditions
et exceptions prévues par le RGPD.

     
