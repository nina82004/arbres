import config

db = config.get_database()
collection = db[config.COLLECTION_NAME]

arbres = collection.find()

for arbre in arbres:
    print("---------------")
    print("Source        :", arbre.get("source"))
    print("Commune       :", arbre.get("commune"))
    print("Code INSEE    :", arbre.get("code_insee"))
    print("Nom           :", arbre.get("nom"))
    print("Nom latin     :", arbre.get("latin"))
    print("Hauteur (m)   :", arbre.get("hauteur"))
    print("Circonf. (m)  :", arbre.get("circonference"))

    localisation = arbre.get("localisation", {})
    print("Longitude     :", localisation.get("lon"))
    print("Latitude      :", localisation.get("lat"))
