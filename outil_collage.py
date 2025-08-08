import os
import shutil
from tkinter import Tk, filedialog

def copier_fichiers_sans_doublon():
    # Cacher la fenêtre principale de Tkinter
    Tk().withdraw()

    # Sélection du dossier source
    dossier_source = filedialog.askdirectory(title="Sélectionne le dossier SOURCE")
    if not dossier_source:
        print("Aucun dossier source sélectionné.")
        return

    # Sélection du dossier de destination
    dossier_destination = filedialog.askdirectory(title="Sélectionne le dossier DESTINATION")
    if not dossier_destination:
        print("Aucun dossier de destination sélectionné.")
        return

    # Parcours des fichiers du dossier source (non récursif)
    fichiers = os.listdir(dossier_source)

    for fichier in fichiers:
        chemin_source = os.path.join(dossier_source, fichier)

        # Vérifie si c'est un fichier
        if os.path.isfile(chemin_source):
            destination = os.path.join(dossier_destination, fichier)

            # Si le fichier existe déjà, on génère un nom unique
            if os.path.exists(destination):
                base, extension = os.path.splitext(fichier)
                compteur = 1
                nouveau_nom = f"{base}_{compteur}{extension}"
                destination = os.path.join(dossier_destination, nouveau_nom)

                while os.path.exists(destination):
                    compteur += 1
                    nouveau_nom = f"{base}_{compteur}{extension}"
                    destination = os.path.join(dossier_destination, nouveau_nom)

            # Copier le fichier
            shutil.copy2(chemin_source, destination)
            print(f"Copié : {fichier} → {os.path.basename(destination)}")

    print("Tous les fichiers ont été copiés avec succès.")

if __name__ == "__main__":
    copier_fichiers_sans_doublon()
