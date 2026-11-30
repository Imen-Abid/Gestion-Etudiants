from etudiant import Etudiant, GestionEtudiants
from note import Note


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    afficher_message()

    gestion_etudiants = GestionEtudiants()
    e1 = Etudiant(1, "Ben Ali", "Sami")
    e2 = Etudiant(2, "Trabelsi", "Amira")

    # Commit 1 : ajout
    gestion_etudiants.ajouter_etudiant(e1)
    gestion_etudiants.ajouter_etudiant(e2)

    # Commit 2 : suppression
    gestion_etudiants.supprimer_etudiant(2)

    # Commit 3 : affichage
    gestion_etudiants.afficher_etudiants()

    note1 = Note("DevOps", 16.5)
    print(note1)
