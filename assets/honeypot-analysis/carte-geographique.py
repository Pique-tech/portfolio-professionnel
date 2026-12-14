
import folium

# Carte mondiale illustrative.
# Les marqueurs sont des repères visuels fictifs :
# ils ne représentent pas les origines réelles des adresses IP.

carte = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="OpenStreetMap dark_matter"
)

zones_illustratives = [
    {
        "nom": "Amérique du Nord",
        "coordonnees": [40, -100]
    },
    {
        "nom": "Amérique du Sud",
        "coordonnees": [-15, -60]
    },
    {
        "nom": "Europe",
        "coordonnees": [50, 15]
    },
    {
        "nom": "Afrique",
        "coordonnees": [5, 20]
    },
    {
        "nom": "Asie",
        "coordonnees": [35, 100]
    },
    {
        "nom": "Océanie",
        "coordonnees": [-25, 135]
    }
]

for zone in zones_illustratives:
    folium.CircleMarker(
        location=zone["coordonnees"],
        radius=7,
        color="#38BDF8",
        fill=True,
        fill_color="#34D399",
        fill_opacity=0.85,
        popup=f"Repère illustratif : {zone['nom']}"
    ).add_to(carte)

# Mention visible sur la carte
titre = """
<div style="
    position: fixed;
    top: 20px;
    left: 50px;
    z-index: 9999;
    background-color: #172438;
    color: white;
    padding: 12px 18px;
    border-radius: 8px;
    font-family: Arial;
    font-size: 15px;
    border: 1px solid #38BDF8;">
    <b>Distribution géographique des sources</b><br>
    87 pays représentés dans les données du projet<br>
    <small>Marqueurs symboliques — non géolocalisés à partir des données originales</small>
</div>
"""

carte.get_root().html.add_child(folium.Element(titre))

# Enregistrement de la carte
carte.save("carte-geographique-illustrative.html")

print("Carte générée : carte-geographique-illustrative.html")
