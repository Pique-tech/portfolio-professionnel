# Administration systèmes et réseaux

## 1. Présentation

Cette rubrique regroupe mes travaux pratiques, expériences techniques et apprentissages dans les domaines de l'administration systèmes, de l'administration réseau et de la sécurisation des infrastructures informatiques.

Elle met en évidence ma capacité à comprendre le fonctionnement des environnements informatiques, à administrer des systèmes, à analyser des configurations techniques et à appliquer des principes de sécurité.

## 2. Domaines de compétences

- Administration des systèmes Linux et Windows.
- Gestion des utilisateurs, groupes et permissions.
- Configuration et gestion des services systèmes.
- Administration et diagnostic réseau.
- Sécurisation des systèmes et des infrastructures.
- Supervision et analyse des journaux.
- Gestion des accès et des services distants.

## 3. Environnements et technologies

### 3.1 Administration Linux

**Environnement utilisé :**
- Debian 11 (Bullseye).
- Terminal Linux.
- SSH pour l'administration à distance.

**Opérations pratiquées :**

- Gestion des utilisateurs et des groupes.
- Attribution et modification des permissions sur les fichiers et répertoires.
- Gestion des propriétaires de fichiers.
- Installation et configuration de services.
- Gestion des services et des processus avec `systemctl`.
- Consultation et analyse des journaux système avec `journalctl`.
- Mise à jour et maintenance du système avec APT.
- Administration distante à travers SSH.

**Compétences développées :**

- Administration courante d'un système Linux.
- Gestion des accès et des permissions.
- Contrôle de l'état des services.
- Diagnostic de problèmes à partir des journaux système.
- Maintenance et sécurisation de base d'un environnement Linux.

### 3.2 Autres outils et environnements d'administration

Au-delà de l'environnement Debian utilisé pour le projet T-Pot, mes travaux pratiques et exercices d'administration m'ont permis de manipuler plusieurs outils et technologies :

| Domaine | Outils et technologies |
|---|---|
| Accès distant | SSH |
| Services web | Nginx |
| Pare-feu et sécurité | UFW, Fail2ban |
| Gestion des services | systemd |
| Conteneurisation | Docker, Docker Compose |
| Supervision | Node Exporter, Prometheus |
| Automatisation | Bash |
| Analyse système | Journaux système, diagnostic technique |

Ces manipulations couvrent notamment la configuration de services, la sécurisation des accès, la maintenance des serveurs, la supervision et le diagnostic des environnements Linux.

### 3.3 Administration Windows

**Environnement :**
- Windows.
- PowerShell.
- Invite de commandes (CMD).

**Opérations pratiquées :**

- Gestion des comptes utilisateurs et des groupes.
- Gestion des droits d'accès et des permissions NTFS.
- Utilisation de PowerShell pour les opérations d'administration et de diagnostic.
- Gestion des services et des processus Windows.
- Configuration et diagnostic réseau.
- Manipulation des paramètres du pare-feu Windows.
- Utilisation des connexions à distance avec RDP.
- Découverte et manipulation des mécanismes d'administration Windows Server et Active Directory.

**Compétences développées :**

- Administration courante des environnements Windows.
- Gestion des utilisateurs et des autorisations.
- Diagnostic des incidents système et réseau.
- Utilisation des outils natifs d'administration Windows.
- Compréhension des mécanismes d'administration centralisée.

### 3.4 Administration réseau

**Domaines techniques pratiqués :**

- **Adressage IP :** configuration IPv4, masques de sous-réseau, passerelles, adressage statique et DHCP.
- **Services réseau :** configuration et compréhension des mécanismes DNS et DHCP.
- **Diagnostic réseau :** utilisation de ping, traceroute, ipconfig, ip, netstat, ss et nslookup.
- **Routage et segmentation :** compréhension du routage IP, des sous-réseaux et des VLAN.
- **Sécurité réseau :** configuration de règles de filtrage, gestion des ports et contrôle des accès.
- **Services distants :** utilisation de SSH et RDP.
- **Analyse du trafic :** capture et inspection des communications réseau avec Wireshark.
- **Infrastructure réseau :** manipulation et configuration d'équipements réseau, notamment les routeurs et commutateurs.

**Compétences développées :**

- Compréhension de l'architecture et du fonctionnement des réseaux TCP/IP.
- Configuration et diagnostic des paramètres réseau.
- Analyse des communications et identification d'anomalies.
- Compréhension des mécanismes de routage et de segmentation.
- Application des principes de sécurité réseau.

### 3.5 Outils et technologies réseau

| Domaine | Outils et technologies |
|---|---|
| Simulation d'infrastructures réseau | GNS3, EVE-NG |
| Sécurité périmétrique | FortiGate |
| Analyse réseau | Wireshark, Nmap |
| Administration Linux | SSH, Bash, UFW |
| Administration Windows | PowerShell, CMD, RDP |
| Virtualisation | VirtualBox, VMware |
| Sécurité système | Fail2ban, iptables |

Ces outils permettent de travailler sur la simulation d'environnements réseau, l'administration des systèmes, l'analyse du trafic et la sécurisation des infrastructures.

## 4. Travaux pratiques et expériences

### 4.1 Simulation et configuration d'infrastructures réseau

**Environnements utilisés :**
- EVE-NG
- GNS3

**Opérations réalisées :**

- Création de topologies réseau intégrant plusieurs équipements.
- Interconnexion de routeurs, commutateurs et machines virtuelles.
- Configuration des interfaces et des adresses IP.
- Mise en place de routes et de mécanismes de routage.
- Configuration de VLAN et du routage inter-VLAN.
- Mise en place de règles de filtrage et de sécurité.
- Tests de connectivité entre les différents équipements.
- Diagnostic des problèmes de communication.
- Intégration d'un pare-feu FortiGate dans des topologies simulées.

**Compétences développées :**

- Conception et compréhension d'architectures réseau.
- Configuration d'équipements réseau.
- Segmentation et interconnexion de réseaux.
- Application de règles de sécurité réseau.
- Analyse et résolution de problèmes de connectivité.

### 4.2 Configuration et sécurisation avec FortiGate

**Équipement / environnement :**
- Pare-feu FortiGate.

**Opérations réalisées :**

- Configuration initiale du pare-feu.
- Configuration des interfaces réseau.
- Attribution des adresses IP et configuration des passerelles.
- Création et paramétrage de politiques de sécurité (Firewall Policies).
- Configuration de mécanismes de traduction d'adresses réseau (NAT).
- Mise en place de routes statiques.

**Compétences développées :**

- Configuration d'un pare-feu de nouvelle génération.
- Contrôle des communications entre réseaux.
- Application de politiques de filtrage.
- Compréhension et mise en œuvre du NAT.
- Configuration du routage sur un équipement de sécurité.

### 4.3 Analyse et diagnostic réseau

**Outils utilisés :**

- Wireshark
- Nmap
- Tcpdump
- Netcat (nc)
- Ping et Traceroute
- Netstat et ss

**Opérations pratiquées :**

- Capture et inspection des paquets réseau avec Wireshark.
- Analyse des communications et des protocoles réseau.
- Découverte d'hôtes et identification des ports et services avec Nmap.
- Capture du trafic réseau depuis le terminal avec Tcpdump.
- Tests de connectivité et de communication avec Netcat.
- Vérification de la disponibilité des équipements avec Ping.
- Analyse du chemin réseau avec Traceroute.
- Consultation des connexions actives et des ports en écoute avec Netstat et ss.

**Compétences développées :**

- Diagnostic des problèmes de connectivité.
- Analyse des communications réseau.
- Compréhension des protocoles et des échanges TCP/IP.
- Identification des services accessibles.
- Utilisation d'outils de diagnostic et d'investigation réseau.

### 4.4 Environnements de pratique

Mes travaux pratiques en administration systèmes et réseaux ont été réalisés dans différents environnements virtualisés et de laboratoire.

**Environnements utilisés :**

- VirtualBox et VMware pour la virtualisation des systèmes.
- EVE-NG et GNS3 pour la simulation d'infrastructures réseau.
- Laboratoires composés de plusieurs machines virtuelles interconnectées.
- Serveurs Linux et Windows accessibles à distance.

Ces environnements ont permis de pratiquer l'administration des systèmes, la configuration des équipements réseau, les tests de connectivité, le diagnostic et l'application de mécanismes de sécurité.

## 5. Compétences techniques mobilisées

### Administration systèmes
- Administration des environnements Linux et Windows.
- Gestion des utilisateurs, groupes et permissions.
- Installation, configuration et gestion des services.
- Administration distante et maintenance des serveurs.
- Diagnostic système et analyse des journaux.

### Administration et ingénierie réseau
- Configuration IPv4 et compréhension des réseaux TCP/IP.
- Gestion du routage, des sous-réseaux et des VLAN.
- Simulation et conception de topologies réseau.
- Configuration de politiques de sécurité et de mécanismes NAT.
- Diagnostic et analyse des communications réseau.

### Sécurité des infrastructures
- Configuration de pare-feu et filtrage du trafic.
- Gestion des accès et sécurisation des services.
- Analyse des ports et services réseau.
- Inspection du trafic et recherche d'anomalies.
- Application de principes de sécurisation des systèmes et réseaux.

### Outils et technologies
- Linux, Debian, Windows et PowerShell.
- VirtualBox, VMware, EVE-NG et GNS3.
- FortiGate, Wireshark, Nmap et Tcpdump.
- SSH, RDP, Bash, UFW et Fail2ban.
- Docker, Docker Compose et Prometheus.

## 6. Navigation

- [Retour au portfolio principal](../README.md)
- [Découvrir les projets de cybersécurité](../cybersecurity/README.md)
- [Découvrir les projets DevOps et Cloud](../devops-cloud/README.md)
- [Découvrir les projets de développement](../development/README.md)
