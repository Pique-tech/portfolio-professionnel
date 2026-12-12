

# Architecture du laboratoire T-Pot

> Schéma technique reconstitué à partir de l'architecture utilisée lors du projet académique. Il s'agit d'une représentation documentaire et non d'une capture originale de l'environnement.

```mermaid
flowchart TD
    A["Machine hôte Windows"]
    B["VirtualBox<br/>Réseau : Bridged Adapter"]
    C["Machine virtuelle Debian 11<br/>4 vCPU · ~10 Go RAM · 80 Go"]
    D["T-Pot 24.04<br/>Profil Standard / HIVE"]

    A --> B
    B --> C
    C --> D

    subgraph H["Honeypots déployés"]
        E["Cowrie<br/>Interactions SSH"]
        F["Dionaea<br/>Collecte d'échantillons"]
        G["Conpot<br/>Services ICS / SCADA simulés"]
    end

    D --> E
    D --> F
    D --> G

    E --> I["Elasticsearch"]
    F --> I
    G --> I

    I --> J["Kibana<br/>Tableaux de bord prédéfinis"]
    J --> K["Export des données CSV"]
    K --> L["Analyse complémentaire avec Python"]

    subgraph P["Bibliothèques Python"]
        M["Pandas"]
        N["Matplotlib / Seaborn"]
        O["Folium"]
    end

    L --> M
    M --> N
    M --> O
```

## Description des flux

1. La machine hôte Windows exécute VirtualBox.
2. VirtualBox héberge Debian 11 avec une configuration réseau en mode Bridge.
3. T-Pot 24.04 est installé sur Debian avec le profil Standard / HIVE.
4. Cowrie, Dionaea et Conpot collectent différents types d'interactions.
5. Elasticsearch centralise et indexe les données.
6. Kibana permet d'explorer les événements et d'exporter les données.
7. Python est utilisé pour les analyses complémentaires et les visualisations.

**Note :** le diagramme représente le cheminement logique des données. Il ne prétend pas décrire tous les détails internes de l'architecture Docker de T-Pot.

