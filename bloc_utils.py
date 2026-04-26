
MAX_WIDTH = 100


def normaliser_texte(texte):
    return texte.lower().strip()


def filtrer_bloc(bloc):
    
    actifs = [p for p in bloc if p["actif"]]

    tries = sorted(actifs, key=lambda x: x["ordre"])

    return [normaliser_texte(p["texte"]) for p in tries]


def afficher_bloc(bloc):
    lignes = filtrer_bloc(bloc)

    if not lignes:
        return

    largeur = min(max(len(l) for l in lignes), MAX_WIDTH)
    bordure = "-" * (largeur + 4)

    print(bordure)

    for ligne in lignes:
        ligne = ligne[:largeur]
        print(f"| {ligne}{' ' * (largeur - len(ligne))} |")

    print(bordure)


def afficher_tous_les_blocs(blocs, ordre_blocs):
    
    for nom in ordre_blocs:
        if nom in blocs:
            afficher_bloc(blocs[nom])
def changer_ordre_blocs(data, nouveau_ordre):
   
    if not isinstance(nouveau_ordre, list):
        return False

    data["ordre_blocs"] = nouveau_ordre

    return True
def ajouter_ligne(data, nom_bloc, texte, actif=True, ordre=1):
   
    if nom_bloc not in data["blocs"]:
        return False

    nouvelle_ligne = {
        "texte": texte,
        "actif": actif,
        "ordre": ordre
    }

    data["blocs"][nom_bloc].append(nouvelle_ligne)
    return True
def supprimer_ligne(data, nom_bloc, texte):
    
    if nom_bloc not in data["blocs"]:
        return False

    bloc = data["blocs"][nom_bloc]

    taille_avant = len(bloc)

    data["blocs"][nom_bloc] = [
        p for p in bloc
        if p["texte"].lower() != texte.lower()
    ]

    return len(data["blocs"][nom_bloc]) != taille_avant
def modifier_texte(data, nom_bloc, ancien_texte, nouveau_texte):
   
    if nom_bloc not in data["blocs"]:
        return False

    for ligne in data["blocs"][nom_bloc]:
        if ligne["texte"].lower() == ancien_texte.lower():
            ligne["texte"] = nouveau_texte
            return True

    return False