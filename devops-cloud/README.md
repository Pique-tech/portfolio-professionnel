# DevOps et Cloud

## 1. Présentation

Cette rubrique regroupe mes travaux pratiques, projets techniques et apprentissages dans les domaines du DevOps, de l'automatisation, du déploiement d'applications et des infrastructures Cloud.

Elle met en évidence ma compréhension du cycle de vie des applications, de leur intégration et de leur déploiement, ainsi que des mécanismes permettant d'assurer leur disponibilité, leur supervision et leur sécurité.

## 2. Domaines de compétences

- Conteneurisation et gestion des environnements applicatifs.
- Intégration et déploiement continus (CI/CD).
- Automatisation de l'administration des infrastructures.
- Déploiement et maintenance d'applications.
- Supervision et monitoring des systèmes.
- Gestion des infrastructures Cloud.
- Sécurisation des environnements de déploiement.

## 3. Environnements et technologies

### 3.1 Conteneurisation avec Docker

**Technologies utilisées :**
- Docker Engine.
- Dockerfile.
- Docker Compose.
- Images et conteneurs Docker.

**Opérations pratiquées :**

- Installation et configuration de Docker.
- Création, construction et exécution de conteneurs.
- Rédaction et utilisation de Dockerfiles.
- Définition et orchestration de services avec Docker Compose.
- Création et gestion de réseaux Docker.
- Gestion des volumes et de la persistance des données.
- Consultation des journaux et diagnostic des conteneurs.
- Construction, téléchargement et gestion d'images Docker.

**Compétences développées :**

- Conteneurisation d'applications.
- Gestion des environnements applicatifs.
- Orchestration de plusieurs services avec Docker Compose.
- Gestion des communications entre conteneurs.
- Diagnostic et maintenance des environnements conteneurisés.

### 3.2 Gestion du code source et CI/CD

**Technologies utilisées :**
- Git.
- GitLab.
- GitLab CI/CD.
- Fichiers de configuration `.gitlab-ci.yml`.

**Opérations pratiquées :**

- Initialisation et gestion de dépôts Git.
- Suivi des modifications avec les commandes `add`, `commit`, `push` et `pull`.
- Création et gestion de dépôts GitLab.
- Configuration de pipelines CI/CD.
- Organisation des pipelines en différentes étapes (stages).
- Automatisation de la compilation et de l'exécution des tests.
- Intégration de contrôles de sécurité dans les pipelines.
- Génération et gestion des artefacts de build.
- Automatisation du déploiement vers un environnement de staging.
- Analyse des erreurs et diagnostic des échecs de pipeline.

**Compétences développées :**

- Gestion du cycle de vie du code source.
- Automatisation des processus de build et de test.
- Structuration de pipelines CI/CD.
- Intégration de contrôles de sécurité dans les processus de livraison.
- Automatisation du déploiement applicatif.
- Diagnostic et amélioration des chaînes d'intégration et de livraison continues.

### 3.3 Automatisation et gestion de configuration avec Ansible

**Technologies utilisées :**
- Ansible.
- YAML.
- SSH.
- Linux.

**Opérations pratiquées :**

- Création et configuration de fichiers d'inventaire (`inventory.ini`).
- Déclaration et organisation des hôtes à administrer.
- Rédaction et exécution de playbooks Ansible (`.yml`).
- Définition de tâches (`tasks`) pour automatiser les opérations d'administration.
- Déclaration et utilisation de variables Ansible.
- Exécution de commandes et de tâches à distance via SSH.
- Vérification de l'état des services et de la disponibilité des ports réseau.
- Contrôle des ressources système, notamment l'espace disque disponible.
- Vérification de la connectivité avec des services externes, notamment les bases de données.
- Organisation des automatisations avec des rôles (`roles`) et des handlers.

**Exemple de vérifications automatisées :**

Dans le cadre d'un scénario de déploiement applicatif, Ansible a notamment été utilisé pour contrôler :
- La présence de Java 21.
- La disponibilité du port applicatif 8080.
- La connectivité avec une base de données PostgreSQL.
- La disponibilité d'un espace disque minimal.

**Compétences développées :**

- Automatisation des tâches d'administration système.
- Gestion centralisée de configurations.
- Administration de serveurs Linux à distance.
- Structuration et réutilisation de playbooks.
- Vérification automatisée des prérequis techniques.
- Réduction des interventions manuelles dans les opérations de déploiement.

### 3.4 Supervision et monitoring avec Prometheus et Grafana

**Technologies utilisées :**
- Prometheus.
- Grafana.
- Node Exporter.
- Alertmanager.
- HikariCP.
- YAML.

**Opérations pratiquées :**

- Installation et configuration de Prometheus.
- Déclaration et configuration des sources de métriques (*targets*).
- Utilisation de Node Exporter pour la collecte des métriques système.
- Configuration de Grafana comme outil de visualisation.
- Création et personnalisation de tableaux de bord (*dashboards*).
- Configuration des règles d'alerte Prometheus.
- Utilisation d'Alertmanager pour la gestion des alertes.
- Définition de seuils de surveillance de type Warning et Critical.
- Surveillance des métriques applicatives, notamment celles du pool de connexions HikariCP.
- Analyse des alertes afin d'identifier les problèmes potentiels de disponibilité et de performance.

**Exemples de supervision :**

Dans le cadre des travaux pratiques et du scénario de déploiement applicatif, les éléments suivants ont été étudiés ou surveillés :

- Disponibilité des services.
- Utilisation des ressources système.
- État des composants applicatifs.
- Nombre et disponibilité des connexions du pool HikariCP.
- Déclenchement d'alertes selon des seuils prédéfinis.

**Compétences développées :**

- Mise en place d'une chaîne de supervision technique.
- Collecte et exploitation de métriques système et applicatives.
- Création de tableaux de bord de monitoring.
- Définition de règles d'alerte.
- Surveillance de la disponibilité et des performances.
- Analyse des anomalies et aide au diagnostic technique.

### 3.5 Infrastructure Cloud avec Amazon Web Services (AWS)

**Technologies et services étudiés :**
- Amazon Web Services (AWS).
- Amazon EC2.
- Amazon VPC.
- Amazon RDS.
- Amazon S3.
- AWS IAM.
- Internet Gateway et NAT Gateway.
- Security Groups et Network ACL.

**Architecture réseau et infrastructure :**

- Étude de l'organisation des régions AWS et des zones de disponibilité (*Availability Zones*).
- Création et configuration de réseaux virtuels avec Amazon VPC.
- Organisation des sous-réseaux publics et privés.
- Étude de la connectivité réseau avec Internet Gateway et NAT Gateway.
- Configuration des règles de filtrage avec Security Groups et Network ACL.
- Étude du déploiement d'instances virtuelles avec Amazon EC2.

**Gestion des identités et des accès :**

- Compréhension du fonctionnement d'AWS IAM.
- Gestion des utilisateurs, groupes, rôles et permissions.
- Étude du principe du moindre privilège.
- Utilisation des rôles IAM pour limiter le recours aux identifiants permanents.

**Stockage et bases de données :**

- Étude du stockage objet avec Amazon S3.
- Configuration et compréhension du versioning.
- Étude des règles de cycle de vie (*Lifecycle Policies*).
- Compréhension du fonctionnement d'Amazon RDS.
- Comparaison entre les architectures Multi-AZ et les Read Replicas.

**Haute disponibilité et résilience :**

- Étude des architectures réparties sur plusieurs zones de disponibilité.
- Compréhension des mécanismes de haute disponibilité.
- Analyse des stratégies de réplication et de continuité de service.
- Étude des mécanismes de sécurisation des ressources cloud.

**Compétences développées :**

- Compréhension de l'architecture AWS.
- Conception de réseaux virtuels et segmentation réseau.
- Gestion des identités et des permissions cloud.
- Compréhension des services de calcul, de stockage et de bases de données.
- Analyse des architectures hautement disponibles.
- Application des principes de sécurité dans les environnements cloud.

## 4. Projets et travaux pratiques

### 4.1 Projet de déploiement DevOps – Gestion Stock

<badge color="success">Environnement de laboratoire</badge>

**Présentation du projet**

Ce projet consiste à étudier et mettre en œuvre une chaîne de déploiement DevOps pour une application de gestion de stock développée avec Spring Boot et utilisant PostgreSQL comme système de gestion de base de données.

L'objectif est de structurer et d'automatiser les différentes étapes du cycle de livraison applicative, depuis la compilation du code source jusqu'au déploiement dans un environnement de staging.

**Environnement technique**

| Composant | Technologie / Configuration |
|---|---|
| Application | Spring Boot 3.5 |
| Langage | Java 21 |
| Base de données | PostgreSQL 16 |
| Serveur | 4 vCPU, 8 Go RAM, 100 Go |
| Gestion des services | systemd |
| Automatisation | Ansible |
| CI/CD | GitLab CI/CD |
| Sécurité | OWASP Dependency-Check |
| Supervision | Prometheus et Grafana |

**Objectifs techniques**

- Structurer une chaîne d'intégration et de livraison continues.
- Automatiser la compilation et l'exécution des tests.
- Intégrer des contrôles de sécurité dans le pipeline.
- Préparer et automatiser le déploiement applicatif.
- Contrôler les prérequis techniques du serveur.
- Mettre en place une stratégie de supervision.
- Étudier les mécanismes de disponibilité et de retour arrière.

#### Architecture technique

L'architecture du projet repose sur plusieurs composants complémentaires :

**1. Gestion du code source**
- Git pour le suivi des modifications.
- GitLab pour l'hébergement du dépôt et la gestion du projet.

**2. Intégration et livraison continues**
- GitLab CI/CD pour orchestrer les différentes étapes du pipeline.
- Compilation de l'application Spring Boot.
- Exécution des tests automatisés.
- Analyse des dépendances avec OWASP Dependency-Check.
- Génération du package applicatif.
- Préparation du déploiement vers l'environnement de staging.

**3. Automatisation du déploiement**
- Ansible pour vérifier les prérequis du serveur.
- Connexion distante via SSH.
- Préparation de l'environnement Java 21.
- Vérification de la disponibilité du port applicatif 8080 et de PostgreSQL.
- Gestion du service applicatif avec systemd.

**4. Stockage des données**
- PostgreSQL 16 pour la persistance des données.
- Communication entre l'application Spring Boot et le serveur de base de données.

**5. Supervision**
- Prometheus pour la collecte des métriques.
- Grafana pour la visualisation et le suivi des indicateurs.
- Alertes pour surveiller la disponibilité et les performances applicatives.

**Configuration réseau étudiée**

| Service | Port |
|---|---:|
| HTTPS | 443 |
| Application Spring Boot | 8080 |
| PostgreSQL | 5432 |

Cette architecture permet d'organiser les responsabilités entre le code source, l'automatisation, l'exécution applicative, la persistance des données et la supervision.

#### Pipeline d'intégration et de livraison continues (CI/CD)

Le pipeline GitLab CI/CD a été conçu pour automatiser les principales étapes du cycle de livraison de l'application Gestion Stock.

**Étapes du pipeline :**

1. **Build**
   - Compilation du projet Spring Boot avec Java 21.
   - Vérification de la génération de l'application.

2. **Test**
   - Exécution des tests automatisés.
   - Vérification du comportement des composants applicatifs.

3. **Security**
   - Analyse des dépendances avec OWASP Dependency-Check.
   - Identification des dépendances présentant des vulnérabilités connues.
   - Application d'un seuil de tolérance CVSS de 7.0.

4. **Package**
   - Génération de l'artefact applicatif.
   - Préparation du package destiné au déploiement.

5. **Deploy – Staging**
   - Automatisation du déploiement vers l'environnement de staging.
   - Utilisation d'Ansible pour les opérations d'administration et les vérifications nécessaires.
   - Préparation du service applicatif avec systemd.

**Objectifs du pipeline :**

- Réduire les interventions manuelles.
- Détecter les erreurs avant le déploiement.
- Intégrer les contrôles de sécurité au processus de livraison.
- Améliorer la reproductibilité des déploiements.
- Structurer le passage du code source vers un environnement de staging.

#### Stratégies de déploiement et de retour arrière

Dans le cadre du projet Gestion Stock, différentes stratégies de déploiement et de gestion des versions ont été étudiées afin de limiter les risques liés aux mises à jour applicatives.

**1. Rolling Deployment**

- Déploiement progressif des nouvelles versions.
- Remplacement graduel des instances applicatives.
- Réduction des interruptions de service.
- Possibilité de surveiller le comportement de chaque nouvelle instance.

**2. Blue-Green Deployment**

- Préparation de deux environnements distincts : Blue et Green.
- Maintien de la version actuelle pendant la préparation de la nouvelle.
- Basculement du trafic vers le nouvel environnement après validation.
- Possibilité de revenir à l'environnement précédent en cas de problème.

**3. Expand and Contract**

Cette stratégie concerne principalement l'évolution du schéma de base de données.

- Ajout de nouvelles structures sans supprimer immédiatement les anciennes.
- Adaptation progressive de l'application pour prendre en charge les changements.
- Migration des données si nécessaire.
- Suppression des anciennes structures uniquement après vérification de leur inutilité.

**Gestion du retour arrière (Rollback)**

Les mécanismes de retour arrière étudiés comprennent :

- Conservation des versions applicatives précédentes.
- Identification des erreurs après déploiement.
- Retour à une version applicative stable.
- Surveillance des métriques et des alertes avant et après déploiement.
- Prise en compte de la compatibilité entre les versions applicatives et le schéma de base de données.

**Objectifs techniques :**

- Réduire les risques liés aux mises à jour.
- Améliorer la disponibilité des applications.
- Prévoir des mécanismes de récupération après échec.
- Maîtriser les évolutions applicatives et celles de la base de données.

#### Supervision, monitoring et observabilité

La supervision constitue un élément essentiel du projet Gestion Stock. Elle permet de suivre l'état de l'application, de surveiller les ressources et de détecter les anomalies susceptibles d'affecter le fonctionnement du service.

**Outils utilisés :**
- Prometheus : collecte et exploitation des métriques.
- Grafana : visualisation des indicateurs et tableaux de bord.
- Node Exporter : collecte des métriques système.
- Alertmanager : gestion et transmission des alertes.

**Indicateurs surveillés :**

- Disponibilité du service applicatif.
- Utilisation du processeur et de la mémoire.
- Espace disque disponible.
- État des composants applicatifs.
- Nombre de connexions actives du pool HikariCP.
- Utilisation et disponibilité des connexions à PostgreSQL.

**Gestion des alertes :**

Des seuils de surveillance de type Warning et Critical permettent de distinguer les anomalies nécessitant une attention particulière des situations plus critiques.

Une attention particulière est portée au pool de connexions HikariCP afin d'identifier les risques de saturation et les difficultés d'accès à la base de données.

**Objectifs techniques :**

- Améliorer la visibilité sur l'état de l'application.
- Détecter rapidement les anomalies.
- Anticiper les problèmes de disponibilité et de performance.
- Faciliter le diagnostic technique.
- Appuyer les décisions de retour arrière à partir des indicateurs observés.

#### Bilan technique et compétences mobilisées

Ce projet de laboratoire a permis d'explorer et de mettre en pratique plusieurs composantes d'une chaîne DevOps moderne.

**Principales compétences mobilisées :**

- Conteneurisation et gestion des environnements avec Docker.
- Gestion du code source avec Git et GitLab.
- Automatisation des processus CI/CD.
- Contrôle de sécurité des dépendances applicatives.
- Automatisation de l'administration avec Ansible.
- Déploiement et gestion des services Linux avec systemd.
- Gestion d'une base de données PostgreSQL.
- Supervision et monitoring avec Prometheus et Grafana.
- Étude des stratégies de déploiement progressif et de retour arrière.

**Apports du projet :**

- Compréhension du cycle de livraison d'une application.
- Structuration d'un pipeline d'intégration et de déploiement.
- Prise en compte de la sécurité dans le processus DevOps.
- Automatisation des vérifications techniques.
- Compréhension des mécanismes de supervision et de disponibilité.

**Limites du projet :**

Les travaux ont été réalisés dans un environnement de laboratoire. Les résultats ne constituent donc pas une validation en conditions réelles de production.

## 5. Compétences techniques mobilisées

*Cette section présentera les compétences développées à travers les différents projets.*

## 6. Navigation

- [Retour au portfolio principal](../README.md)
