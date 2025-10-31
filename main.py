#!/usr/bin/env python3
import os
import argparse

# python rename.py "_OLD" -d /mon/dossier -p


def lister_renommages(chemin, chaine_a_retirer):
    """Retourne la liste des renommages à effectuer (ancien, nouveau)."""
    renommages = []
    for dossier, _, fichiers in os.walk(chemin):
        for fichier in fichiers:
            if chaine_a_retirer in fichier:
                ancien_nom = os.path.join(dossier, fichier)
                nouveau_nom = os.path.join(
                    dossier, fichier.replace(chaine_a_retirer, "")
                )

                # Anti-écrasement
                if os.path.exists(nouveau_nom):
                    base, ext = os.path.splitext(nouveau_nom)
                    suffixe = 1
                    while os.path.exists(f"{base}_{suffixe}{ext}"):
                        suffixe += 1
                    nouveau_nom = f"{base}_{suffixe}{ext}"
                renommages.append((ancien_nom, nouveau_nom))
    return renommages


def appliquer_renommages(renommages):
    """Effectue réellement les renommages."""
    for ancien, nouveau in renommages:
        os.rename(ancien, nouveau)
        print(f"Renommé : {ancien} → {nouveau}")


def main():
    parser = argparse.ArgumentParser(
        description="Retire une chaîne de caractères des noms de fichiers (récursif, prévisualisation incluse)."
    )
    parser.add_argument(
        "chaine", nargs="?", help="La chaîne à retirer des noms de fichiers."
    )
    parser.add_argument(
        "-d",
        "--dir",
        dest="chemin",
        nargs="?",
        help="Chemin du dossier à traiter (défaut: dossier courant).",
    )
    parser.add_argument(
        "-p",
        "--preview",
        action="store_true",
        help="Forcer le mode prévisualisation avant confirmation.",
    )

    args = parser.parse_args()

    # Mode interactif si pas d’arguments
    if not args.chaine:
        print(" Aucun argument détecté, passage en mode interactif.")
        chemin = (
            input(
                " Chemin du dossier à traiter (laisser vide pour le dossier courant) : "
            ).strip()
            or "."
        )
        chaine_a_retirer = input(" Chaîne de caractères à retirer : ").strip()
    else:
        chemin = args.chemin or "."
        chaine_a_retirer = args.chaine

    if not os.path.isdir(chemin):
        print(f" Erreur : le chemin '{chemin}' n'existe pas ou n'est pas un dossier.")
        return

    print(f"\n Prévisualisation dans : {os.path.abspath(chemin)}")
    print(f"Chaîne à retirer : '{chaine_a_retirer}'\n")

    renommages = lister_renommages(chemin, chaine_a_retirer)

    if not renommages:
        print(" Aucun fichier ne contient cette chaîne. Rien à faire.")
        return

    # Affichage de la prévisualisation
    for ancien, nouveau in renommages:
        print(f" {ancien} → {nouveau}")

    print(f"\n Total : {len(renommages)} fichier(s) à renommer.")

    # Confirmation utilisateur
    reponse = (
        input("\nSouhaitez-vous exécuter ces renommages ? (o/n) : ").lower().strip()
    )
    if reponse.startswith("o"):
        appliquer_renommages(renommages)
        print("\n Renommage terminé avec succès !")
    else:
        print("\n Opération annulée. Aucun fichier n’a été modifié.")


if __name__ == "__main__":
    main()
