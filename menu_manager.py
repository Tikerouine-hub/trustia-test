# menu_utils.py

def plat_valide(plat):
   
    return (
        isinstance(plat, dict)
        and "nom" in plat
        and "prix" in plat
        and "disponible" in plat
        and isinstance(plat["nom"], str)
        and isinstance(plat["prix"], (int, float))
        and isinstance(plat["disponible"], bool)
        and plat["nom"].strip() != ""
        and plat["prix"] > 0
    )


def afficher_plat(plat):
   
    if plat_valide(plat) and plat["disponible"]:
        nom = plat["nom"].lower()
        prix = f"{plat['prix']}€"
        print(f"- {nom} : {prix}")



def afficher_categorie(nom_categorie, plats):
   
    print(f"\n{nom_categorie.upper()}")

    for plat in plats:
        afficher_plat(plat)
def ajouter_categorie(menu, categorie):
   

    if not isinstance(categorie, str) or categorie.strip() == "":
        return False

    categorie = categorie.lower()

    if categorie in menu:
        return False

    menu[categorie] = []
    return True
def supprimer_categorie(menu, categorie):
   

    if categorie not in menu:
        return False

    del menu[categorie]
    return True


def afficher_menu(menu):
   
    for categorie, plats in menu.items():
        afficher_categorie(categorie, plats)


def ajouter_plat(menu, categorie, plat):
  
    if not plat_valide(plat):
        return False

    if categorie not in menu:
        menu[categorie] = []

    menu[categorie].append(plat)
    return True


def supprimer_plat(menu, categorie, nom_plat):
    if categorie not in menu:
        return False


    menu[categorie] = [
        plat for plat in menu[categorie]
        if plat.get("nom", "").lower() != nom_plat.lower()
    ]




def modifier_prix(menu, categorie, nom_plat, nouveau_prix):
    
    if nouveau_prix <= 0:
        return False

    if categorie not in menu:
        return False

    for plat in menu[categorie]:
        if plat.get("nom", "").lower() == nom_plat.lower():
            plat["prix"] = nouveau_prix
            return True  

    return False


def changer_disponibilite(menu, categorie, nom_plat, dispo):
   

    if not isinstance(dispo, bool):
        return False

    if categorie not in menu:
        return False

    for plat in menu[categorie]:
        if plat.get("nom", "").lower() == nom_plat.lower():
            plat["disponible"] = dispo
            return True

    return False