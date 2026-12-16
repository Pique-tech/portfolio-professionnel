# Analyse des menaces avec T-Pot Honeypot

## Sommaire

1. [Présentation du projet](#1-présentation-du-projet)
2. [Objectifs techniques](#2-objectifs-techniques)
3. [Architecture technique](#3-architecture-technique)
4. [Installation et déploiement](#4-installation-et-déploiement)
5. [Honeypots déployés et activités observées](#5-honeypots-déployés-et-activités-observées)
6. [Centralisation et supervision des événements](#6-centralisation-et-supervision-des-événements)
7. [Analyse et visualisation des données avec Python](#7-analyse-et-visualisation-des-données-avec-python)
8. [Analyse préliminaire des échantillons avec VirusTotal](#8-analyse-préliminaire-des-échantillons-avec-virustotal)
9. [Résultats et observations](#9-résultats-et-observations)
10. [Limites techniques et difficultés rencontrées](#10-limites-techniques-et-difficultés-rencontrées)
11. [Améliorations possibles et pistes d'évolution](#11-améliorations-possibles-et-pistes-dévolution)
12. [Compétences techniques mobilisées](#12-compétences-techniques-mobilisées)
13. [Démonstration et éléments visuels](#13-démonstration-et-éléments-visuels)

## 1. Présentation du projet

Ce projet consiste à déployer et exploiter une infrastructure de honeypots basée sur **T-Pot 24.04**, dans le but d'observer, de collecter et d'analyser des activités potentiellement malveillantes provenant de réseaux externes.

L'environnement a été installé sur une machine virtuelle Debian 11 hébergée sous VirtualBox, avec une configuration réseau en mode Bridged Adapter permettant son accessibilité directe depuis le réseau local.

Trois honeypots ont été exploités au sein de cette infrastructure :

- **Cowrie :** observation des interactions SSH/Telnet, des sessions et des commandes exécutées par les attaquants.
- **Dionaea :** collecte de fichiers suspects et analyse préliminaire des échantillons avec VirusTotal.
- **Conpot :** observation des tentatives de connexion visant des services industriels simulés (ICS/SCADA).

Les événements collectés ont été centralisés et explorés avec Elasticsearch et Kibana. Des exports CSV ont ensuite été exploités avec Python afin de réaliser des analyses statistiques, temporelles et géographiques.

La période totale d'exposition a dépassé un mois, avec des interruptions ponctuelles liées à des coupures électriques.

**Résultat :** cette expérimentation a permis d'observer plus de 2,5 millions d'événements et plus de 45 000 adresses IP sources, et de développer une démarche pratique de collecte, de supervision et d'analyse de données de cybersécurité.

## 2. Objectifs techniques

L'expérimentation avait pour objectif principal de déployer une infrastructure de honeypots permettant d'observer différentes formes d'activités malveillantes et d'étudier les comportements des systèmes ou acteurs interagissant avec les services exposés.

Les objectifs techniques étaient les suivants :

### 2.1. Déploiement d'une infrastructure de collecte

- Installer et configurer T-Pot 24.04 sur Debian 11.
- Déployer plusieurs honeypots au sein d'une architecture centralisée.
- Rendre les services leurres accessibles depuis le réseau.
- Maintenir l'environnement opérationnel pendant la période d'observation.

### 2.2. Observation des interactions malveillantes

- Observer les tentatives de connexion aux services exposés.
- Identifier les adresses IP sources des activités détectées.
- Étudier les services les plus sollicités.
- Analyser les variations du volume d'événements dans le temps.

### 2.3. Analyse comportementale avec Cowrie

- Examiner les sessions SSH capturées.
- Identifier les commandes exécutées dans l'environnement leurre.
- Étudier les activités de reconnaissance.
- Repérer les tentatives de téléchargement et d'installation de logiciels malveillants.
- Comprendre les intentions associées aux différentes interactions.

### 2.4. Collecte et qualification des fichiers avec Dionaea

- Observer les fichiers suspects capturés.
- Étudier les échantillons collectés.
- Découvrir les fonctionnalités de VirusTotal.
- Consulter les résultats de détection antivirus associés aux fichiers soumis.

### 2.5. Observation des services industriels avec Conpot

- Observer les tentatives de connexion aux services ICS/SCADA simulés.
- Identifier les sources des sollicitations.
- Étudier les activités visant les environnements industriels exposés.

### 2.6. Exploitation et analyse des données

- Explorer les événements avec les tableaux de bord Kibana.
- Exporter les données au format CSV.
- Réaliser des analyses complémentaires avec Python.
- Étudier la distribution temporelle des événements.
- Visualiser la répartition géographique des adresses IP avec Folium.

## 3. Architecture technique

L'infrastructure repose sur une architecture centralisée hébergée sur une machine virtuelle Debian 11, exécutée dans VirtualBox.

Le profil **Standard / HIVE** de T-Pot 24.04 a été utilisé afin de regrouper les honeypots et les composants de collecte et de visualisation au sein d'une même machine virtuelle.

### 3.1. Environnement de virtualisation

| Composant | Configuration |
|---|---|
| Hyperviseur | Oracle VirtualBox |
| Système invité | Debian 11 Bullseye |
| Plateforme de honeypots | T-Pot 24.04 |
| Profil T-Pot | Standard / HIVE |
| Processeur | 4 vCPU |
| Mémoire vive | Environ 10 Go |
| Stockage virtuel | 80 Go |
| Mode réseau | Bridged Adapter |
| Adressage réseau | Adresse IP statique |
| Administration distante | SSH depuis Windows |

### 3.2. Architecture réseau

La machine virtuelle était configurée en mode Bridged Adapter.

Ce mode permettait à Debian de disposer d'une présence directe sur le réseau local, avec sa propre adresse IP statique.

L'administration de la machine était réalisée à distance depuis un poste Windows à l'aide du client SSH natif, notamment depuis PowerShell ou l'invite de commandes.

La syntaxe de connexion utilisée était :

```bash
ssh utilisateur@adresse_ip
```

L'exposition des ports nécessaires au fonctionnement de T-Pot était prise en charge par la plateforme, sans configuration manuelle de redirection de ports dans VirtualBox.

### 3.3. Composants de l'infrastructure

L'environnement regroupait les composants suivants :

| Composant | Rôle |
|---|---|
| Cowrie | Capture des interactions SSH/Telnet |
| Dionaea | Capture de fichiers malveillants |
| Conpot | Simulation de services industriels ICS/SCADA |
| Elasticsearch | Centralisation et indexation des événements |
| Kibana | Exploration et visualisation des données |

Les trois honeypots fonctionnaient sur la même machine virtuelle.

### 3.4. Chaîne de traitement des événements

Les données suivaient le processus général suivant :

1. Interaction des sources externes avec les services leurres.
2. Collecte des événements par les honeypots.
3. Centralisation et indexation des données dans Elasticsearch.
4. Exploration et visualisation avec les tableaux de bord Kibana.
5. Exportation des données au format CSV.
6. Analyse complémentaire avec Python.

Cette architecture permettait de regrouper la collecte, la supervision et l'exploitation des données au sein d'un environnement unique.

### 3.5. Gestion de la disponibilité et de la rétention

La machine virtuelle était exposée pendant une période totale légèrement supérieure à un mois.

Des interruptions ponctuelles ont été provoquées par des coupures d'alimentation électrique. Après le redémarrage de Debian, les services T-Pot reprenaient automatiquement leur fonctionnement.

Une politique de rotation des journaux et de rétention des données sur une période de 14 jours avait également été configurée. Le mécanisme technique exact de cette politique n'a pas été conservé dans les souvenirs du projet.

## 4. Installation et déploiement

Le déploiement de l'infrastructure a été réalisé à partir d'une installation Debian 11 Bullseye sur une machine virtuelle VirtualBox.

### 4.1. Préparation de l'environnement

Une machine virtuelle a été créée avec les ressources suivantes :

- 4 processeurs virtuels (vCPU).
- Environ 10 Go de mémoire vive.
- 80 Go de stockage virtuel.
- Interface réseau configurée en mode Bridged Adapter.

Après l'installation de Debian 11, une adresse IP statique a été configurée afin de faciliter l'accès distant à la machine.

### 4.2. Configuration de l'administration distante

Le serveur OpenSSH a été installé pendant la préparation du système Debian.

L'administration de la machine virtuelle était ensuite réalisée depuis Windows avec le client SSH natif.

Exemple de connexion :

```bash
ssh utilisateur@adresse_ip
```

Cette méthode permettait d'administrer Debian sans avoir à intervenir directement dans la console VirtualBox.

### 4.3. Mise à jour du système

Avant le déploiement de T-Pot, le système Debian a été mis à jour :

```bash
sudo apt update
sudo apt upgrade -y
```

Cette opération permettait de disposer d'un système actualisé avant l'installation de la plateforme.

### 4.4. Installation de T-Pot

L'installation de T-Pot 24.04 a été réalisée directement sur Debian à l'aide du script d'installation du projet T-Pot.

La méthode utilisée consistait à télécharger et exécuter le script depuis le dépôt officiel :

```bash
env bash -c "$(curl -sL https://github.com/telekom-security/tpotce/raw/master/install.sh)"
```

Cette commande correspond à la méthode d'installation utilisée lors du projet. Elle est présentée ici à titre de documentation historique, et non comme une recommandation d'exécution actuelle sans vérification préalable de la version et du script.

### 4.5. Sélection du profil d'installation

Au cours de l'installation, le profil **Standard / HIVE** a été sélectionné.

Ce profil permettait de regrouper les composants de la plateforme sur une seule machine virtuelle.

Les honeypots Cowrie, Dionaea et Conpot étaient ainsi hébergés dans le même environnement.

### 4.6. Configuration de l'accès Web

Un compte dédié à l'interface Web de T-Pot a été créé pendant l'installation.

Les identifiants de cette interface étaient distincts de ceux utilisés pour l'administration du système Debian via SSH.

Cette séparation permettait de différencier l'accès à l'environnement d'administration Linux de l'accès à la plateforme de supervision.

### 4.7. Mise en service

Après l'installation et la configuration initiale, la plateforme était accessible sur le réseau local.

Les services T-Pot et les honeypots reprenaient automatiquement leur fonctionnement après le redémarrage de la machine virtuelle.

## 5. Honeypots déployés et activités observées

L'infrastructure T-Pot 24.04 Standard / HIVE regroupait trois honeypots : Cowrie, Dionaea et Conpot.

Chaque honeypot avait un rôle spécifique dans l'observation des activités malveillantes.

### 5.1. Cowrie — Observation des interactions SSH/Telnet

Cowrie a été utilisé pour observer les interactions avec des services SSH et Telnet simulés.

Les activités étudiées comprenaient :

- Les tentatives de connexion.
- Les sessions ouvertes par les sources externes.
- Les commandes exécutées dans l'environnement leurre.
- Les activités de reconnaissance du système.
- Les tentatives de téléchargement de fichiers.
- Les tentatives d'installation de logiciels malveillants.

Une attention particulière a été portée à l'analyse comportementale des sessions SSH afin de mieux comprendre les intentions associées aux commandes exécutées.

**Résultats documentés :**
- Plus de 385 000 sessions SSH observées.
- Plus de 2 800 commandes SSH recensées.

### 5.2. Dionaea — Capture et première analyse des fichiers suspects

Dionaea a été exploité pour observer les activités visant les services exposés et capturer des fichiers suspects.

Les travaux réalisés comprenaient :

- L'observation des événements de capture.
- La récupération des échantillons collectés.
- La soumission directe de certains fichiers à VirusTotal.
- La consultation des résultats de détection antivirus.

Cette démarche constituait une première approche de la qualification des fichiers suspects et de la découverte des outils de renseignement sur les menaces.

**Résultat documenté :**
- 1 247 échantillons capturés.

L'analyse effectuée était exploratoire et ne constituait pas une analyse approfondie de type reverse engineering ou sandboxing.

### 5.3. Conpot — Observation des services industriels simulés

Conpot a été utilisé pour observer les sollicitations visant des environnements industriels simulés (ICS/SCADA).

L'observation portait principalement sur :

- Les tentatives de connexion aux services industriels exposés.
- Les adresses IP sources des sollicitations.
- La fréquence des interactions détectées.

L'exploitation de Conpot était principalement orientée vers l'observation des tentatives de connexion, sans analyse approfondie des interactions avec les protocoles industriels.

### 5.4. Comparaison des activités observées

Les observations ont montré une activité plus importante sur Cowrie, suivi de Dionaea.

Cette différence met en évidence la diversité des sollicitations reçues par les différents services leurres.

| Honeypot | Axe principal d'observation | Résultat documenté |
|---|---|---|
| Cowrie | Sessions SSH et commandes | 385 000+ sessions SSH |
| Dionaea | Capture de fichiers suspects | 1 247 échantillons |
| Conpot | Tentatives de connexion ICS/SCADA | Observation qualitative |

Les volumes associés aux différents honeypots ne sont pas directement comparables sans harmonisation des types d'événements et des périodes de collecte.

## 6. Centralisation et supervision des événements

La plateforme T-Pot s'appuyait sur Elasticsearch et Kibana pour centraliser, indexer, explorer et visualiser les événements collectés par les honeypots.

### 6.1. Elasticsearch — Centralisation et indexation

Elasticsearch intervenait dans la chaîne de traitement des événements en assurant leur indexation et leur mise à disposition pour les opérations de recherche et d'analyse.

Les données collectées par les différents honeypots pouvaient ainsi être exploitées à travers les outils de visualisation de la plateforme.

### 6.2. Kibana — Exploration et visualisation

Kibana constituait l'interface principale de supervision et d'exploration des événements.

L'analyse reposait principalement sur les tableaux de bord préconfigurés fournis avec T-Pot, sans développement de tableaux de bord personnalisés.

Les principaux axes d'observation étaient :

| Indicateur | Objectif |
|---|---|
| Adresses IP sources | Identifier les sources des activités détectées |
| Répartition géographique | Observer les pays associés aux adresses IP |
| Services ciblés | Identifier les services les plus sollicités |
| Sessions SSH | Étudier les interactions enregistrées par Cowrie |
| Commandes exécutées | Comprendre les comportements observés |
| Échantillons capturés | Suivre les fichiers collectés par Dionaea |
| Évolution temporelle | Étudier les variations du volume d'événements |

### 6.3. Analyse temporelle

Une attention particulière a été portée à l'évolution du volume des événements au cours de la période d'exposition.

Cette analyse permettait notamment :

- D'observer les variations quotidiennes de l'activité.
- D'identifier les périodes de forte sollicitation.
- De repérer les pics d'activité.
- De comparer les niveaux d'activité selon les périodes observées.

Un pic journalier d'environ 120 000 événements a notamment été relevé dans les résultats du projet.

### 6.4. Exportation des données

Les données exploitées dans le cadre des analyses complémentaires étaient principalement exportées depuis Kibana au format CSV.

Ces fichiers constituaient la source de travail pour les traitements et visualisations réalisés ultérieurement avec Python.

La démarche suivie était donc :

1. Exploration des événements dans Kibana.
2. Sélection des informations utiles.
3. Exportation au format CSV.
4. Importation dans l'environnement Python.
5. Réalisation des analyses complémentaires.

## 7. Analyse et visualisation des données avec Python

En complément des tableaux de bord Kibana, des analyses ont été réalisées avec Python à partir des données exportées au format CSV.

L'objectif était d'approfondir l'observation des événements, d'étudier leur évolution temporelle et de représenter géographiquement les sources des activités détectées.

### 7.1. Environnement d'analyse

Les bibliothèques Python utilisées étaient :

| Bibliothèque | Utilisation |
|---|---|
| Pandas | Importation, manipulation et exploration des données CSV |
| Matplotlib | Création de graphiques et visualisations |
| Seaborn | Représentations graphiques et analyses statistiques |
| Folium | Cartographie géographique des adresses IP |

### 7.2. Importation et exploitation des données

Les fichiers CSV exportés depuis Kibana constituaient la principale source de données pour les analyses complémentaires.

Pandas était utilisé pour importer et manipuler ces données afin d'extraire les informations utiles aux observations.

Exemple de chargement d'un fichier :

```python
import pandas as pd

df = pd.read_csv("evenements.csv")

print(df.head())
print(df.info())
print(df.describe())
```

Cet exemple illustre une méthode d'exploration des données ; il ne constitue pas nécessairement le code original utilisé pendant l'expérimentation.

### 7.3. Analyse statistique et temporelle

Matplotlib et Seaborn étaient utilisés pour produire des représentations graphiques facilitant l'interprétation des données.

Les analyses portaient notamment sur :

- L'évolution du volume d'événements.
- Les variations quotidiennes de l'activité.
- L'identification des pics de sollicitation.
- La représentation graphique des principales tendances observées.

Ces visualisations permettaient de mieux comprendre la dynamique des activités détectées pendant la période d'exposition.

### 7.4. Cartographie géographique avec Folium

Folium a été utilisé pour représenter géographiquement les adresses IP sources sur une carte du monde.

Cette visualisation permettait notamment :

- De représenter la distribution géographique des sources d'activité.
- D'observer les pays associés aux adresses IP.
- De faciliter l'interprétation de la dimension géographique des événements collectés.

La cartographie s'inscrivait dans une analyse portant sur des adresses IP associées à 87 pays.

La source exacte des données de géolocalisation IP n'ayant pas été conservée, aucun fournisseur particulier n'est mentionné.

### 7.5. Chaîne d'analyse

Le processus général d'exploitation des données était le suivant :

1. Collecte des événements par les honeypots.
2. Centralisation et exploration dans Elasticsearch et Kibana.
3. Exportation des données au format CSV.
4. Importation et manipulation avec Pandas.
5. Production de graphiques avec Matplotlib et Seaborn.
6. Cartographie géographique avec Folium.

Cette approche combinait supervision des événements et analyse complémentaire avec des outils Python.

## 8. Analyse préliminaire des échantillons avec VirusTotal

Dans le cadre de l'exploitation du honeypot Dionaea, des fichiers suspects capturés pendant l'expérimentation ont fait l'objet d'une première analyse à l'aide de VirusTotal.

Cette démarche avait notamment pour objectif de découvrir les fonctionnalités de la plateforme et de se familiariser avec l'interprétation des résultats de détection antivirus.

### 8.1. Récupération des échantillons

Les fichiers suspects étaient récupérés à partir des données collectées par Dionaea.

Au total, 1 247 échantillons ont été recensés dans les résultats du projet.

### 8.2. Soumission des fichiers à VirusTotal

La méthode utilisée consistait à soumettre directement certains fichiers capturés sur la plateforme VirusTotal.

Cette opération permettait de consulter les résultats d'analyse fournis par les différents moteurs de détection disponibles.

### 8.3. Exploitation des résultats

L'observation des résultats permettait de se familiariser avec :

- Les verdicts de détection des moteurs antivirus.
- Les classifications attribuées aux fichiers suspects.
- Les différences de détection entre plusieurs moteurs.
- Les informations générales associées aux échantillons analysés.

### 8.4. Portée de l'analyse

Cette activité constituait une première approche de l'analyse et de la qualification des fichiers suspects.

Elle était principalement orientée vers l'apprentissage de VirusTotal et l'interprétation des résultats antivirus.

Elle ne comprenait pas, dans le périmètre confirmé du projet, de reverse engineering, d'analyse dynamique approfondie ou de désassemblage des échantillons.

**Outil utilisé :** VirusTotal — plateforme de renseignement et d'analyse de fichiers et URL suspects.

**Précaution de sécurité :** la soumission de fichiers à des services d'analyse en ligne peut entraîner leur partage avec des partenaires ou des tiers. Les fichiers confidentiels ne doivent donc pas être soumis sans autorisation.



## 9. Résultats et observations

### 9.1 Vue d'ensemble des données collectées

Sur une période d'exposition totale d'un peu plus d'un mois, l'infrastructure T-Pot a permis de collecter un volume important d'événements liés à des activités de reconnaissance, de connexion et à différentes tentatives d'interaction avec les services exposés.

Les principaux indicateurs issus de l'analyse sont les suivants :

| Indicateur | Résultat |
|---|---:|
| Événements collectés | Plus de 2 500 000 |
| Adresses IP sources distinctes | Plus de 45 000 |
| Pays représentés dans les données | 87 |
| Sessions SSH enregistrées par Cowrie | Plus de 385 000 |
| Commandes SSH observées | Plus de 2 800 |
| Échantillons collectés par Dionaea | 1 247 |
| Pic journalier d'événements observé | Environ 120 000 |

**Précision sur la disponibilité :** la période d'observation totale a dépassé un mois, mais l'infrastructure a connu plusieurs interruptions liées à des coupures d'alimentation électrique. Elle fonctionnait généralement pendant plusieurs jours consécutifs avant un arrêt et un redémarrage. Les services T-Pot redémarraient automatiquement après le redémarrage de la machine virtuelle.

### 9.2 Répartition de l'activité observée

Les observations réalisées dans Kibana ont montré une activité plus importante sur Cowrie que sur Dionaea.

- **Cowrie :** volume important de sessions SSH et de commandes, permettant d'étudier les interactions avec le service exposé.
- **Dionaea :** collecte de 1 247 échantillons, constituant une base pour une première exploration des fichiers suspects.
- **Conpot :** observation de tentatives de connexion visant les services industriels simulés.

Ces résultats doivent être interprétés en tenant compte de la nature différente des données produites par chaque honeypot. Une session SSH, un événement réseau et un échantillon collecté ne représentent pas la même unité de mesure.

### 9.3 Analyse temporelle

L'exploitation des données exportées depuis Kibana a permis d'observer l'évolution de l'activité au cours de la période d'exposition.

Un pic journalier d'environ 120 000 événements a notamment été relevé.

#### Illustration du pic journalier

![Pic journalier d'événements observé](../../assets/honeypot-analysis/pic-journalier.svg)

*Représentation illustrative du pic journalier rapporté. Cette image ne constitue pas une courbe chronologique reconstruite à partir des données originales.*

Cette observation met en évidence des variations importantes du volume d'activité au cours du temps. Elle permet également d'illustrer l'intérêt de la supervision temporelle pour identifier les périodes de forte sollicitation de l'infrastructure.

### 9.4 Analyse géographique

L'analyse des adresses IP sources a permis d'identifier des origines réparties dans 87 pays.

Les données géographiques ont été exploitées avec Python et Folium afin de produire une représentation cartographique des sources observées.

Cette visualisation permet de mieux comprendre la distribution géographique des adresses IP impliquées dans les interactions avec les services exposés.

**Limite d'interprétation :** la localisation géographique d'une adresse IP ne permet pas, à elle seule, d'identifier la position réelle d'un attaquant. Elle constitue un indicateur approximatif, qui peut notamment être influencé par l'utilisation de VPN, de proxys ou d'infrastructures intermédiaires.

### 9.5 Principaux enseignements

L'expérience a permis de mettre en évidence plusieurs éléments :

- Les services SSH exposés ont généré un volume important d'interactions automatisées.
- Les commandes observées avec Cowrie ont fourni des éléments pour étudier les comportements et intentions des sources.
- Dionaea a permis de collecter des échantillons pouvant faire l'objet d'une première analyse antivirus.
- Conpot a permis d'observer des tentatives de connexion dirigées vers des services simulant un environnement industriel.
- L'association d'Elasticsearch, Kibana et Python a facilité l'exploration et la représentation des données collectées.

Ces observations illustrent l'intérêt des honeypots comme outils de collecte et d'étude des comportements associés aux activités malveillantes sur les réseaux.

### 9.6 Synthèse visuelle des résultats

L'infographie suivante présente les principaux indicateurs issus de l'expérimentation.

![Résultats de l'expérimentation T-Pot](../../assets/honeypot-analysis/resultats-tpot.svg)

*Infographie reconstituée à partir des résultats rapportés dans le projet académique. Les valeurs sont présentées comme des indicateurs distincts et ne constituent pas une comparaison entre unités différentes.*

### 9.7. Interprétation générale des résultats

Les données collectées mettent en évidence une activité importante dirigée vers les services exposés par la plateforme T-Pot.

Plusieurs observations ressortent de l'expérimentation :

- **Prédominance des événements Cowrie :** les interactions avec le service SSH simulé ont constitué une part importante de l'activité observée. Les sessions collectées ont notamment permis d'étudier les commandes saisies par les acteurs distants et leurs intentions apparentes.
- **Diversité géographique :** les adresses IP sources recensées provenaient de 87 pays, illustrant la dimension internationale des tentatives de connexion observées.
- **Activité de collecte avec Dionaea :** les 1 247 échantillons recensés ont constitué une base d'observation pour une première exploration des fichiers suspects et leur soumission à VirusTotal.
- **Variabilité temporelle :** le volume quotidien a atteint un pic d'environ 120 000 événements, montrant que l'intensité de l'activité variait au cours de l'expérimentation.

Ces résultats illustrent l'intérêt d'une plateforme de honeypots pour observer des comportements hostiles, collecter des indicateurs et se familiariser avec les outils de supervision et d'analyse de données.

Il convient toutefois de rappeler que les événements collectés représentent les interactions observées sur cette infrastructure et pendant sa période d'exposition. Ils ne constituent pas une mesure exhaustive de l'ensemble des cybermenaces présentes sur Internet.



## 10. Limites techniques et difficultés rencontrées

### 10.1 Interruptions liées à l'alimentation électrique

L'une des principales contraintes rencontrées pendant l'expérimentation était l'instabilité de l'alimentation électrique.

La machine virtuelle hébergeant T-Pot fonctionnait généralement pendant plusieurs jours consécutifs, mais des coupures électriques entraînaient parfois l'interruption de l'environnement de collecte.

Après le redémarrage de la machine, les services T-Pot redémarraient automatiquement, ce qui permettait de reprendre l'observation sans devoir procéder à une nouvelle installation.

**Conséquence sur l'expérimentation :**
- Interruption temporaire de la collecte des événements.
- Présence de périodes sans données dans les séries temporelles.
- Impossibilité de considérer toute la période d'exposition comme une période de fonctionnement continu.

### 10.2 Contraintes liées à l'environnement virtualisé

L'infrastructure reposait sur une machine virtuelle Debian 11 exécutée avec VirtualBox.

Les ressources allouées étaient les suivantes :
- 4 processeurs virtuels (vCPU).
- Environ 10 Go de mémoire RAM.
- 80 Go de stockage virtuel.

Ces ressources étaient dédiées à l'exécution de T-Pot et de ses différents composants sur une même machine virtuelle, selon le profil Standard/HIVE.

L'environnement virtualisé constituait une solution pratique pour déployer et superviser la plateforme, mais il dépendait également de la disponibilité de la machine hôte.

### 10.3 Limites de l'analyse des données

L'analyse reposait principalement sur les tableaux de bord prédéfinis de Kibana, complétés par des exports de données et des traitements exploratoires avec Python.

Certaines limites doivent être prises en compte :

- Les tableaux de bord personnalisés n'ont pas été développés.
- L'analyse des données avec Pandas est restée principalement exploratoire.
- Les échantillons collectés par Dionaea ont fait l'objet d'une analyse préliminaire avec VirusTotal, sans rétro-ingénierie approfondie.
- L'analyse de Conpot s'est principalement concentrée sur les tentatives de connexion aux services industriels simulés.
- La source exacte du service ou de la base de géolocalisation des adresses IP n'a pas été conservée.

### 10.4 Limites d'interprétation

Les événements collectés par un honeypot représentent les interactions dirigées vers les services exposés dans l'environnement expérimental.

Ils ne permettent pas, à eux seuls :
- D'établir l'identité réelle des personnes ou groupes à l'origine des connexions.
- De déterminer avec certitude la localisation physique des sources.
- De conclure qu'une tentative observée aurait nécessairement réussi contre un système réel.
- De généraliser les résultats à l'ensemble du trafic malveillant sur Internet.

Les résultats doivent donc être interprétés comme des observations issues d'un environnement expérimental précis, et non comme une représentation exhaustive des menaces présentes sur Internet.



## 11. Améliorations possibles et pistes d'évolution

L'expérimentation a permis de mettre en place une infrastructure de collecte et d'observation des activités dirigées vers plusieurs services simulés.

Plusieurs évolutions pourraient renforcer la disponibilité de la plateforme, améliorer l'exploitation des données et approfondir l'analyse des comportements observés.

### 11.1 Amélioration de la disponibilité de l'infrastructure

Afin de réduire les interruptions de collecte, plusieurs améliorations pourraient être envisagées :

- Utilisation d'une alimentation électrique secourue (onduleur).
- Mise en place d'une surveillance de la disponibilité de la machine virtuelle.
- Vérification automatique de l'état des services T-Pot après un redémarrage.
- Suivi de l'espace disque et de la consommation mémoire.
- Mise en place de sauvegardes régulières des données et configurations importantes.

### 11.2 Approfondissement de l'analyse avec Python

L'exploitation des exports Kibana pourrait être enrichie par des traitements de données plus avancés :

- Nettoyage et normalisation des données.
- Gestion des valeurs manquantes et des doublons lorsque cela est pertinent.
- Conversion et harmonisation des dates pour faciliter les analyses temporelles.
- Regroupement des événements par type d'activité et par service ciblé.
- Analyse des tendances et des variations du volume d'événements.
- Automatisation de la génération de graphiques et de rapports.

### 11.3 Renforcement de l'analyse des activités malveillantes

L'analyse pourrait être approfondie en combinant plusieurs sources d'observation :

- Étude plus détaillée des commandes enregistrées par Cowrie.
- Classification des comportements observés selon leur objectif apparent.
- Analyse statique plus approfondie des échantillons collectés par Dionaea.
- Corrélation des adresses IP, des événements et des indicateurs techniques.
- Étude plus détaillée des tentatives de connexion visant les services industriels simulés par Conpot.

Toute analyse de fichiers suspects devrait être réalisée dans un environnement isolé et selon des procédures de manipulation sécurisées.

### 11.4 Amélioration de la visualisation et du reporting

Une évolution intéressante serait de développer des tableaux de bord personnalisés afin de faciliter le suivi des indicateurs :

- Volume d'événements par période.
- Répartition des activités par honeypot.
- Adresses IP sources les plus observées.
- Distribution géographique des sources.
- Évolution des sessions SSH.
- Répartition des échantillons collectés et résultats de leur analyse.

La génération automatique de rapports périodiques permettrait également de rendre les résultats plus facilement exploitables.

### 11.5 Évolutions de l'architecture

À plus long terme, l'infrastructure pourrait évoluer vers une architecture plus résiliente et mieux adaptée à des expérimentations prolongées :

- Séparation des composants de collecte et d'analyse sur plusieurs machines.
- Centralisation sécurisée des journaux.
- Surveillance de l'état des services et alertes en cas d'indisponibilité.
- Renforcement de la segmentation réseau.
- Mise en place d'une stratégie de sauvegarde et de restauration testée.

Ces pistes constituent des axes d'amélioration pour une future version du laboratoire.



## 12. Compétences techniques mobilisées

### Déploiement et administration système
- Virtualisation avec Oracle VirtualBox.
- Installation et administration de Debian 11.
- Configuration réseau en mode Bridge.
- Administration distante via SSH.
- Mise à jour et maintenance du système Linux.
- Déploiement et exploitation de la plateforme T-Pot 24.04.

### Cybersécurité et collecte de menaces
- Déploiement et exploitation de honeypots.
- Observation des tentatives d'intrusion et des activités malveillantes.
- Analyse des sessions SSH et des commandes observées avec Cowrie.
- Collecte et examen préliminaire d'échantillons avec Dionaea.
- Observation des tentatives de connexion aux services ICS/SCADA simulés par Conpot.
- Utilisation de VirusTotal pour l'analyse préliminaire des échantillons.

### Supervision et analyse des événements
- Centralisation des événements avec Elasticsearch.
- Exploration et visualisation avec Kibana.
- Exportation des données pour une analyse complémentaire.

### Analyse et visualisation avec Python
- Exploration et manipulation de données avec Pandas.
- Visualisation statistique avec Matplotlib et Seaborn.
- Représentation géographique avec Folium.

### Environnement technique

| Domaine | Technologies |
|---|---|
| Virtualisation | Oracle VirtualBox |
| Système | Debian 11 |
| Plateforme | T-Pot 24.04 |
| Honeypots | Cowrie, Dionaea, Conpot |
| Centralisation | Elasticsearch |
| Supervision | Kibana |
| Analyse | Python, Pandas |
| Visualisation | Matplotlib, Seaborn, Folium |
| Analyse de fichiers | VirusTotal |
| Administration distante | SSH |



## 13. Démonstration et éléments visuels

### 13.1 Architecture générale du laboratoire

[Consulter le schéma d'architecture du laboratoire T-Pot](../../assets/honeypot-analysis/architecture-tpot.md)

Le schéma ci-dessous représente l'architecture technique reconstituée du laboratoire de collecte.

```text
                  MACHINE HÔTE WINDOWS
                         |
                         |
                    VirtualBox
                         |
                 Réseau en mode Bridge
                         |
                         v
              MACHINE VIRTUELLE DEBIAN 11
                    Adresse IP fixe
                         |
                    T-Pot 24.04
                   Standard / HIVE
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Cowrie         Dionaea         Conpot
          |              |              |
          +--------------+--------------+
                         |
                         v
                 ELASTICSEARCH
             Centralisation / Indexation
                         |
                         v
                      KIBANA
              Exploration / Visualisation
                         |
                         v
                  Export des données
                       CSV
                         |
                         v
                  ANALYSE PYTHON
          +--------------+--------------+
          |              |              |
          v              v              v
        Pandas        Matplotlib       Folium
          |           / Seaborn          |
          +--------------+--------------+
                         |
                         v
             Graphiques et carte géographique
```

*Schéma reconstitué à partir de l'architecture utilisée pendant l'expérimentation. Il ne constitue pas une capture originale de la plateforme.*

### 13.2 Organisation des composants

| Composant | Fonction dans le laboratoire |
|---|---|
| VirtualBox | Hébergement de la machine virtuelle |
| Debian 11 | Système d'exploitation |
| T-Pot | Plateforme de honeypots |
| Cowrie | Observation des interactions SSH |
| Dionaea | Collecte d'échantillons |
| Conpot | Simulation de services industriels |
| Elasticsearch | Centralisation et indexation |
| Kibana | Exploration et visualisation |
| Python | Analyse complémentaire des exports |

### 13.3 Illustrations complémentaires

Les illustrations pourront présenter :

- L'architecture générale du laboratoire.
- Le cheminement des données entre les honeypots et la plateforme d'analyse.
- Un exemple pédagogique de visualisation temporelle.
- Une représentation cartographique illustrative de la distribution géographique des sources.

**Note :** toute visualisation recréée à partir des résultats connus devra être identifiée comme illustrative. Elle ne devra pas être présentée comme une capture originale de Kibana ou comme une reproduction exacte des données historiques.


## 14. Considérations éthiques et précautions

Cette expérimentation avait pour objectif l'observation et l'analyse des activités dirigées vers des services volontairement exposés dans un environnement de honeypots.

Quelques précautions sont importantes dans ce type de projet :

- **Périmètre d'observation :** les événements analysés correspondent aux interactions reçues par les services déployés. Ils ne permettent pas, à eux seuls, de caractériser l'ensemble des activités malveillantes sur Internet.
- **Interprétation des événements :** une adresse IP source ne permet pas nécessairement d'identifier l'auteur réel d'une activité. Les données géographiques doivent donc être interprétées avec prudence.
- **Manipulation des échantillons :** les fichiers collectés par Dionaea doivent être considérés comme potentiellement malveillants et manipulés dans un environnement adapté.
- **Utilisation de VirusTotal :** la soumission d'un fichier à un service d'analyse externe peut entraîner son partage avec des partenaires ou d'autres utilisateurs du service. Cette précaution doit être prise en compte avant toute soumission.
- **Protection de l'infrastructure :** le déploiement d'un honeypot doit rester isolé des systèmes de production et faire l'objet d'une surveillance régulière.

Cette approche rappelle qu'une expérimentation en cybersécurité doit associer observation technique, interprétation prudente et maîtrise des risques.


---

## Navigation

- [Retour au portfolio principal](../../README.md)
- [Retour à la rubrique Cybersécurité](../README.md)

