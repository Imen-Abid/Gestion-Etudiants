from etudiant import Etudiant
from note import Note, GestionNotes


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    afficher_message()

    etudiant1 = Etudiant(1, "Ben Ali", "Sami")
    print(etudiant1)

    gestion_notes = GestionNotes()

    # Commit 1 : ajout des notes
    gestion_notes.ajouter_note(Note("DevOps", 16.5, id_etudiant=1))
    gestion_notes.ajouter_note(Note("Réseaux", 14.0, id_etudiant=1))

    # Commit 2 : affichage des notes
    gestion_notes.afficher_notes(id_etudiant=1)

    # Commit 3 : calcul de la moyenne
    moyenne = gestion_notes.calculer_moyenne(id_etudiant=1)
    print(f"Moyenne : {moyenne:.2f}/20")