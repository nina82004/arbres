import config

db = config.get_database()
collection = db[config.COLLECTION_NAME]


def q1_arbres_vincennes():
    print("\n--- 10 premiers arbres du Bois de Vincennes ---")
    arbres = collection.find(
        {"commune": "BOIS DE VINCENNES"}
    ).limit(10)

    for a in arbres:
        print(a.get("nom"), "-", a.get("commune"))


def q2_arbres_plus_20m():
    print("\n--- Arbres de plus de 20 m ---")
    arbres = collection.find(
        {"hauteur": {"$gt": 20}}
    )

    for a in arbres:
        print(a.get("nom"), "-", a.get("hauteur"), "m")


def q3_arbres_chene():
    print("\n--- Arbres dont le nom contient 'Chêne' ---")
    arbres = collection.find(
        {"nom": {"$regex": "chêne", "$options": "i"}}
    )

    for a in arbres:
        print(a.get("nom"))


def q4_arbres_plus_hauts():
    print("\n--- Les 10 arbres les plus hauts ---")
    arbres = collection.find().sort("hauteur", -1).limit(10)

    for a in arbres:
        print(a.get("nom"), "-", a.get("hauteur"), "m")


def q5_circonference_gt_3m():
    print("\n--- Arbres avec circonférence > 3 m ---")
    arbres = collection.find(
        {
            "circonference": {
                "$exists": True,
                "$gt": 3
            }
        }
    )

    for a in arbres:
        print(a.get("nom"), "-", a.get("circonference"), "m")


def q6_nb_arbres_par_commune():
    print("\n--- Nombre d’arbres par commune ---")
    pipeline = [
        {"$group": {"_id": "$commune", "count": {"$sum": 1}}}
    ]

    for r in collection.aggregate(pipeline):
        print(r["_id"], ":", r["count"])


def q7_top_5_especes():
    print("\n--- Top 5 des espèces les plus représentées ---")
    pipeline = [
        {"$group": {"_id": "$nom", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ]

    for r in collection.aggregate(pipeline):
        print(r["_id"], ":", r["count"])


def q8_communes_plus_50():
    print("\n--- Communes avec plus de 50 arbres ---")
    pipeline = [
        {"$group": {"_id": "$commune", "count": {"$sum": 1}}},
        {"$match": {"count": {"$gt": 50}}}
    ]

    for r in collection.aggregate(pipeline):
        print(r["_id"], ":", r["count"])


if __name__ == "__main__":
    #q1_arbres_vincennes()
    # q2_arbres_plus_20m()
    # q3_arbres_chene()
    # q4_arbres_plus_hauts()
    # q5_circonference_gt_3m()
    # q6_nb_arbres_par_commune()
     q7_top_5_especes()
    # q8_communes_plus_50()
