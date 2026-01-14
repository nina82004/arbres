import csv
import json
from pathlib import Path

data_dir = Path("../data")
output_dir = Path("../output")
output_dir.mkdir(exist_ok=True)

arbres = []

with open(data_dir / "arbres_paris.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter=";")

    for row in reader:
        if row.get("REMARQUABLE", "").lower() == "oui":
            arbres.append({
                "nom_francais": row.get("LIBELLE FRANCAIS"),
                "genre": row.get("GENRE"),
                "espece": row.get("ESPECE"),
                "hauteur": row.get("HAUTEUR (m)"),
                "circonference":  float(row.get("CIRCONFERENCE (cm)")) /100,
                "localisation": row.get("ARRONDISSEMENT"),
                "domaine": row.get("DOMANIALITE"),
                "geo_point": row.get("geo_point_2d")
            })

with open(data_dir / "arbres_92.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f, delimiter=";")

    for row in reader:
        arbres.append({
            "nom_francais": row.get("NOM_FRANCAIS"),
            "genre": row.get("NOM_LATIN").split(" ")[0] if row.get("NOM_LATIN") else None,
            "espece": row.get("NOM_LATIN"),
            "hauteur": row.get("HAUTEUR"),
            "circonference": row.get("CIRCONFERENCE"),
            "localisation": row.get("COMMUNE"),
            "domaine": row.get("DOMAINE"),
            "geo_point": row.get("geo_point_2d")
        })

arbres_clean = [
    a for a in arbres
    if all(a.values())
]

with open(output_dir / "arbres_unifies.json", "w", encoding="utf-8") as f:
    json.dump(arbres_clean, f, ensure_ascii=False, indent=2)

print(f"JSON généré avec {len(arbres_clean)} arbres")
