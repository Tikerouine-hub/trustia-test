from menu_manager import *

menu = {
    "Entrées": [
        {"nom": "Salade César", "prix": 8, "disponible": True},
        {"nom": "Soupe du jour", "prix": 6, "disponible": False},
    ],
    "Plats": [
        {"nom": "Steak frites", "prix": 15, "disponible": True},
        {"nom": "Poisson grillé", "prix": 14, "disponible": True},
        {"nom": "Plat du chef", "prix": 18, "disponible": False},
    ],
    "Desserts": [
        {"nom": "Tiramisu", "prix": 7, "disponible": True},
        {"nom": "Glace", "prix": 5, "disponible": True},
        {"nom": "Dessert mystère", "prix": 9, "disponible": False},
    ]
}


resultat = ajouter_plat(menu, "Entrées", {"nom": "Harira", "prix": 3, "disponible": True})
print("Ajout réussi ?", resultat)

supprimer_plat(menu, "plats", "Steak frites")

print(menu["Plats"])

supprimer_plat(menu, "Plats", "Steak frites")
print(menu["Plats"])
print(menu)
modifier_prix(menu, "Desserts", "Tiramisu" ,5)
print(menu["Desserts"])
changer_disponibilite(menu,"Entrées" , "Soupe du jour", True)
print(menu["Entrées"])
ajouter_categorie(menu, "autre chose")
print(menu["autre chose"])
supprimer_categorie(menu, "Desserts")
print(menu["Desserts"])