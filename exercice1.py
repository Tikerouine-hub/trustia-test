from bloc_utils import *


data = {
    "ordre_blocs": ["bloc1", "bloc2", "bloc3"],

    "blocs": {
        "bloc1": [
            {"texte": "Le code propre facilite la maintenance", "actif": True, "ordre": 1}
        ],

        "bloc2": [
            {"texte": "Tester souvent évite beaucoup d erreurs", "actif": True, "ordre": 1},
            {"texte": "Cette phrase ne doit pas s afficher", "actif": False, "ordre": 2}
        ],

        "bloc3": [
            {"texte": "Cette phrase ne doit pas s afficher", "actif": True, "ordre": 1},
            {"texte": "Un bon code doit rester simple et clair", "actif": False, "ordre": 2},
            {"texte": "La simplicité améliore la qualité du code", "actif": True, "ordre": 3},
            {"texte": "Refactoriser améliore la compréhension", "actif": True, "ordre": 4}
        ]
    }
}



print("\n=== AFFICHAGE INITIAL ===")
afficher_tous_les_blocs(data["blocs"], data["ordre_blocs"])



print("\n=== TEST AJOUT LIGNE ===")
ajouter_ligne(data, "bloc1", "nouvelle phrase ajoutée", True, 2)
afficher_tous_les_blocs(data["blocs"], data["ordre_blocs"])


print("\n=== TEST MODIFICATION TEXTE ===")
modifier_texte(data, "bloc2", "tester souvent évite beaucoup d erreurs", "tests réguliers améliorent le code")
afficher_tous_les_blocs(data["blocs"], data["ordre_blocs"])


print("\n=== TEST SUPPRESSION LIGNE ===")
supprimer_ligne(data, "bloc3", "refactoriser améliore la compréhension")
afficher_tous_les_blocs(data["blocs"], data["ordre_blocs"])


print("\n=== TEST CHANGER ORDRE BLOCS ===")
changer_ordre_blocs(data, ["bloc3", "bloc1", "bloc2"])
afficher_tous_les_blocs(data["blocs"], data["ordre_blocs"])