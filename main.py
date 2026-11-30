from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue")


if __name__ == "__main__":
    afficher_message()

    etudiant1 = Etudiant(1, "Ben Ali", "Sami")
    note1 = Note("DevOps", 16.5)

    print(etudiant1)
    print(note1)