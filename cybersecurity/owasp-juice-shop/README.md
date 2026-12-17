# OWASP Juice Shop — Laboratoire de sécurité Web

## Table des matières

1. [Présentation du projet](#1-présentation-du-projet)
2. [Environnement technique](#2-environnement-technique)
3. [Objectifs techniques](#3-objectifs-techniques)
4. [Périmètre du laboratoire](#4-périmètre-du-laboratoire)
5. [Analyse des en-têtes HTTP](#5-analyse-des-en-têtes-http)
6. [Interception et analyse du trafic avec Burp Suite](#6-interception-et-analyse-du-trafic-avec-burp-suite)
7. [Manipulation et rejeu de requêtes avec Repeater](#7-manipulation-et-rejeu-de-requêtes-avec-repeater)
8. [Observation des mécanismes d'authentification et de contrôle d'accès](#8-observation-des-mécanismes-dauthentification-et-de-contrôle-daccès)
9. [Observation et analyse des jetons JWT](#9-observation-et-analyse-des-jetons-jwt)
10. [Analyse de la configuration CORS](#10-analyse-de-la-configuration-cors)
11. [Résultats et acquis techniques](#11-résultats-et-acquis-techniques)
12. [Limites du travail réalisé](#12-limites-du-travail-réalisé)
13. [Compétences techniques mobilisées](#13-compétences-techniques-mobilisées)
14. [Considérations éthiques](#14-considérations-éthiques)
15. [Navigation](#15-navigation)

## 1. Présentation du projet

Ce projet consiste à étudier la sécurité d'une application Web volontairement vulnérable à travers le laboratoire OWASP Juice Shop.

L'objectif est de comprendre le fonctionnement des échanges entre un navigateur et un serveur Web, d'identifier des comportements potentiellement dangereux et de se familiariser avec les méthodes d'analyse de la sécurité applicative.

Les travaux pratiques ont notamment porté sur l'observation des requêtes et réponses HTTP à l'aide de Burp Suite.

## 2. Environnement technique

| Composant | Outil |
|---|---|
| Application cible | OWASP Juice Shop |
| Proxy d'interception | Burp Suite |
| Interface d'analyse | Navigateur Web |
| Protocole étudié | HTTP / HTTPS |

## 3. Objectifs techniques

- Comprendre le fonctionnement des échanges HTTP.
- Intercepter et examiner les requêtes et réponses.
- Étudier les en-têtes HTTP liés à la sécurité.
- Observer les mécanismes d'authentification.
- Comprendre les enjeux liés aux politiques CORS.
- Découvrir les principes de sécurité des applications Web.

## 4. Périmètre du laboratoire

Les manipulations sont réalisées dans un environnement volontairement vulnérable, à des fins pédagogiques.

Les observations doivent être distinguées des vulnérabilités effectivement confirmées et des scénarios d'exploitation réussis.

## 5. Analyse des en-têtes HTTP

L'analyse des réponses HTTP avec Burp Suite a permis d'observer plusieurs en-têtes liés à la sécurité de l'application.

| En-tête | Observation technique |
|---|---|
| `Access-Control-Allow-Origin: *` | Autorise les requêtes cross-origin depuis toutes les origines pour les ressources concernées. |
| `X-Content-Type-Options: nosniff` | Empêche le navigateur de déduire automatiquement un type MIME différent de celui déclaré. |
| `X-Frame-Options: SAMEORIGIN` | Limite l'intégration de la page dans une frame aux pages de même origine. |
| `Feature-Policy: payment 'self'` | Ancienne directive visant à restreindre l'utilisation de fonctionnalités du navigateur. |
| `Content-Type: application/json; charset=utf-8` | Indique que la réponse contient des données JSON encodées en UTF-8. |

### 5.1. Points d'attention

La présence de `Access-Control-Allow-Origin: *` mérite une analyse du contexte de la ressource et des mécanismes d'authentification associés. Cette configuration n'est pas automatiquement une vulnérabilité.

De même, `Feature-Policy` est un ancien mécanisme remplacé par `Permissions-Policy` dans les navigateurs modernes.

L'observation d'un en-tête ne suffit pas à confirmer une vulnérabilité : son impact doit être évalué dans le contexte de l'application.

## 6. Interception et analyse du trafic avec Burp Suite

Burp Suite a été utilisé comme proxy d'interception afin d'observer les communications HTTP entre le navigateur et l'application OWASP Juice Shop.

### 6.1. Principe de fonctionnement

Le navigateur envoie ses requêtes vers le proxy Burp Suite, qui permet d'examiner les échanges avant leur transmission au serveur cible.

Les réponses du serveur peuvent également être interceptées et analysées.

### 6.2. Éléments examinés

L'analyse du trafic HTTP a notamment porté sur :

- Les méthodes HTTP utilisées.
- Les URL et les points de terminaison sollicités.
- Les en-têtes des requêtes et des réponses.
- Les types de contenu retournés par le serveur.
- Les codes de statut HTTP.
- Les données JSON présentes dans certaines réponses.

### 6.3. Intérêt pour l'analyse de sécurité

L'inspection du trafic permet de mieux comprendre les interactions entre le client et le serveur, d'identifier les informations échangées et de repérer des configurations qui méritent une investigation complémentaire.

Cette démarche constitue une étape préalable à l'évaluation de la sécurité d'une application Web.

## 7. Manipulation et rejeu de requêtes avec Repeater

Burp Suite Repeater a également été utilisé pour examiner et renvoyer manuellement des requêtes HTTP vers l'application cible.

### 7.1. Fonctionnement

Repeater permet de récupérer une requête interceptée, de modifier certains de ses éléments et de la renvoyer au serveur afin d'observer le comportement de l'application.

### 7.2. Éléments manipulables

Selon la nature de la requête, les éléments suivants peuvent être examinés ou modifiés :

- La méthode HTTP (GET, POST, PUT, DELETE, etc.).
- Le chemin de la ressource sollicitée.
- Les en-têtes HTTP.
- Les paramètres transmis dans l'URL.
- Les données du corps de la requête, notamment au format JSON.

### 7.3. Objectif de l'utilisation

L'utilisation de Repeater permet de mieux comprendre comment le serveur traite les requêtes reçues et comment il réagit aux différentes valeurs transmises par le client.

Cette approche facilite l'étude des mécanismes de validation des entrées, du contrôle d'accès et du comportement des points de terminaison de l'application.

Les résultats doivent être interprétés à partir des réponses effectivement observées, sans assimiler une simple modification de requête à la découverte d'une vulnérabilité.

## 8. Observation des mécanismes d'authentification et de contrôle d'accès

L'analyse du trafic HTTP a également permis d'étudier les échanges associés aux mécanismes d'authentification de l'application.

### 8.1. Points d'observation

Les éléments suivants constituent des axes d'analyse :

- Les requêtes liées à la connexion et à la déconnexion.
- Les réponses du serveur après une tentative d'authentification.
- La gestion des informations de session.
- La présence éventuelle de jetons d'authentification dans les échanges.
- Les réponses retournées lors de l'accès à des ressources protégées.

### 8.2. Contrôle d'accès

Le contrôle d'accès permet de déterminer si un utilisateur dispose des autorisations nécessaires pour consulter ou modifier une ressource.

L'analyse des requêtes permet notamment de comprendre comment le serveur traite les demandes d'accès et quelles réponses il retourne selon le contexte.

### 8.3. Intérêt pour la sécurité applicative

L'étude de ces mécanismes contribue à la compréhension de risques tels que :

- Les contrôles d'accès insuffisants.
- Les défauts de gestion des sessions.
- Les erreurs de validation des autorisations.
- L'exposition involontaire de ressources protégées.

Ces éléments constituent des pistes d'investigation et ne sont pas présentés comme des vulnérabilités confirmées dans le cadre de ce laboratoire.

## 9. Observation et analyse des jetons JWT

Dans le cadre de l'étude des mécanismes d'authentification, des jetons JSON Web Token (JWT) ont été examinés à partir des échanges HTTP interceptés avec Burp Suite.

### 9.1. Structure d'un JWT

Un JWT standard est composé de trois parties :

- **Header :** contient les informations relatives au type de jeton et à l'algorithme de signature.
- **Payload :** contient les revendications (*claims*), qui peuvent inclure des informations relatives à l'utilisateur et aux autorisations.
- **Signature :** permet de vérifier l'intégrité du jeton et son authenticité selon le mécanisme de signature utilisé.

### 9.2. Axes d'analyse

L'examen des jetons JWT a porté sur :

- Le décodage des différentes parties du jeton.
- L'examen des informations présentes dans le Header et le Payload.
- L'identification de l'algorithme de signature déclaré.
- L'observation des revendications (*claims*) contenues dans le Payload.
- La compréhension du rôle de la signature dans la vérification du jeton.

Cette manipulation était limitée à l'observation et à l'analyse de la structure du JWT. Aucune modification du Payload ni tentative de falsification du jeton n'a été réalisée.

### 9.3. Points de vigilance en matière de sécurité

L'analyse d'un JWT doit notamment tenir compte de :

- La validation correcte de la signature côté serveur.
- La vérification de l'expiration du jeton (`exp`).
- La validation des revendications et des autorisations.
- La protection des clés secrètes ou privées utilisées pour la signature.
- L'absence de données sensibles inutilement exposées dans le Payload.

Le décodage d'un JWT ne signifie pas que son contenu peut être modifié librement : la signature doit être vérifiée par le serveur.

**Note :** cette section décrit les axes d'analyse étudiés. Elle ne prétend pas qu'une faille JWT particulière a été découverte ou exploitée.

## 10. Analyse de la configuration CORS

L'analyse des réponses HTTP a permis d'observer la configuration Cross-Origin Resource Sharing (CORS) de l'application.

### 10.1. Observation

L'en-tête suivant a notamment été relevé :

```http
Access-Control-Allow-Origin: *
```

Cette directive indique que les ressources concernées peuvent être demandées depuis n'importe quelle origine, sous réserve des autres règles applicables.

### 10.2. Compréhension du mécanisme

CORS est un mécanisme de sécurité appliqué par les navigateurs Web. Il définit les conditions dans lesquelles une page provenant d'une origine donnée peut accéder aux ressources d'une autre origine.

Son fonctionnement repose notamment sur des en-têtes HTTP échangés entre le navigateur et le serveur.

### 10.3. Points de vigilance

Une configuration permissive doit être analysée en tenant compte :

- De la sensibilité des ressources accessibles.
- Des mécanismes d'authentification utilisés.
- De la présence éventuelle de données confidentielles.
- De l'utilisation ou non des requêtes avec identifiants (*credentials*).
- Des autres protections mises en place côté serveur.

L'utilisation de `Access-Control-Allow-Origin: *` ne constitue pas automatiquement une vulnérabilité. Son impact dépend du contexte et des ressources concernées.

### 10.4. Compétence acquise

Cette observation a permis de mieux comprendre le fonctionnement des politiques CORS et leur rôle dans la protection des échanges entre applications Web d'origines différentes.

## 11. Résultats et acquis techniques

Les travaux pratiques réalisés sur OWASP Juice Shop ont permis de développer une première approche structurée de l'analyse de sécurité des applications Web.

Les principaux acquis sont les suivants :

- Compréhension des échanges HTTP entre un navigateur et un serveur.
- Utilisation de Burp Suite Proxy pour intercepter et examiner le trafic.
- Utilisation de Repeater pour modifier et renvoyer des requêtes.
- Lecture et interprétation des principaux en-têtes HTTP de sécurité.
- Observation des mécanismes d'authentification et de contrôle d'accès.
- Décodage et examen de la structure des jetons JWT.
- Compréhension du fonctionnement de CORS et de ses implications en matière de sécurité.

## 12. Limites du travail réalisé

Ce laboratoire était principalement orienté vers l'apprentissage et l'observation technique.

Les manipulations documentées ne constituent pas un audit exhaustif de l'application.

Les limites identifiées sont notamment :

- Absence de rapport complet de vulnérabilités confirmées.
- Absence de mesures quantitatives permettant d'évaluer le niveau de sécurité global.
- Documentation limitée de certaines manipulations effectuées.
- Absence de captures originales permettant d'illustrer toutes les étapes.

Les résultats présentés doivent donc être considérés comme des acquis pratiques et des observations techniques, et non comme la preuve d'une compromission ou d'une exploitation réussie.

## 13. Compétences techniques mobilisées

### Sécurité applicative Web
- Compréhension du fonctionnement HTTP et HTTPS.
- Analyse des en-têtes de sécurité.
- Observation des mécanismes d'authentification.
- Compréhension des contrôles d'accès.
- Étude des configurations CORS.
- Décodage et examen des jetons JWT.

### Outils de sécurité
- Burp Suite Proxy.
- Burp Suite Repeater.
- Navigateur Web et outils de développement.

### Analyse technique
- Lecture et interprétation des requêtes HTTP.
- Analyse des réponses serveur.
- Compréhension des échanges au format JSON.
- Identification de configurations nécessitant une investigation complémentaire.

## 14. Considérations éthiques

Les manipulations présentées ont été réalisées dans le cadre d'un laboratoire pédagogique utilisant OWASP Juice Shop, une application volontairement vulnérable.

Les bonnes pratiques suivantes doivent être respectées :

- Réaliser les tests uniquement sur des applications autorisées.
- Respecter le périmètre défini pour chaque exercice.
- Éviter toute manipulation sur des systèmes de production sans autorisation.
- Ne pas divulguer de jetons, identifiants ou données sensibles.
- Documenter les observations sans exagérer les résultats obtenus.

## 15. Navigation

- [Retour au portfolio principal](../../README.md)
- [Retour à la rubrique Cybersécurité](../README.md)

