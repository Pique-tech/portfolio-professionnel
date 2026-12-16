# Cybersécurité

Ce répertoire regroupe mes projets académiques, laboratoires pratiques et travaux techniques consacrés à la cybersécurité.

## Domaines explorés

- Analyse des menaces et activités malveillantes.
- Déploiement et exploitation de Honeypots.
- Analyse de journaux et événements de sécurité.
- Sécurité des applications Web.
- Analyse des vulnérabilités.
- Recommandations de sécurisation.

## Projets

### 1. Honeypot Threat Analysis

Analyse d'activités malveillantes à partir de données collectées avec T-Pot, Cowrie et Dionaea.

**Technologies :** T-Pot, Cowrie, Dionaea, Conpot, Docker, Elasticsearch, Kibana.

**Dossier :** `honeypot-analysis/`

### 2. OWASP Juice Shop – Web Security Lab

Étude de la sécurité d'une application Web volontairement vulnérable dans un environnement de laboratoire autorisé.

**Outils :** OWASP Juice Shop, Burp Suite.

**Dossier :** `owasp-juice-shop/`

## Objectif

Développer des compétences pratiques en analyse, prévention, détection et investigation des incidents de sécurité informatique.

---

Retour au [portfolio principal](../README.md).

# Projets en cybersécurité

Cette rubrique rassemble des travaux pratiques et des expérimentations autour de la cybersécurité, de l'analyse des menaces et de la sécurité des systèmes d'information.

## 1. Analyse des menaces avec T-Pot

**Type :** Expérimentation de cybersécurité et Threat Intelligence

**Description :**

Déploiement d'une plateforme de honeypots T-Pot 24.04 sur une machine virtuelle Debian 11 afin d'observer les tentatives de connexion et les activités dirigées vers différents services simulés.

**Technologies utilisées :**
- T-Pot
- Cowrie, Dionaea et Conpot
- Elasticsearch et Kibana
- Python, Pandas, Matplotlib, Seaborn et Folium
- VirusTotal

**Quelques résultats :**
- Plus de 2,5 millions d'événements observés.
- Plus de 45 000 adresses IP sources recensées.
- 87 pays représentés dans les données.
- 1 247 échantillons recensés par Dionaea.

**Compétences mobilisées :** déploiement de honeypots, administration Linux, observation des menaces, supervision des événements et analyse de données.

**Documentation technique :** [Consulter le projet Honeypot](honeypot-analysis/README.md)

---

*D'autres projets et travaux pratiques en cybersécurité seront ajoutés progressivement.*


## 2. Laboratoire de sécurité Web — OWASP Juice Shop

**Type :** Laboratoire pratique de sécurité applicative Web.

**Description :**

Réalisation de travaux pratiques sur OWASP Juice Shop, une application volontairement vulnérable permettant d'étudier les failles courantes de sécurité des applications Web.

**Environnement et outils :**
- OWASP Juice Shop.
- Burp Suite pour l'interception et l'analyse des requêtes HTTP.
- Navigateur Web et outils de développement.

**Axes d'apprentissage :**
- Analyse des échanges HTTP entre le navigateur et le serveur.
- Observation des en-têtes de sécurité HTTP.
- Étude des mécanismes de contrôle d'accès.
- Observation des configurations CORS.
- Analyse des comportements liés à l'authentification.

**Compétences mobilisées :** sécurité applicative, analyse HTTP, utilisation de Burp Suite et découverte des vulnérabilités Web.

*Les travaux présentés correspondent à un laboratoire d'apprentissage réalisé dans un environnement volontairement vulnérable.*
