class Note:
    def __init__(self, matiere, valeur, id_etudiant=None):
        if not (0 <= valeur <= 20):
            raise ValueError("La note doit être comprise entre 0 et 20.")
        self.matiere = matiere
        self.valeur = valeur
        self.id_etudiant = id_etudiant

    def __str__(self):
        cible = f" (Étudiant #{self.id_etudiant})" if self.id_etudiant is not None else ""
        return f"Note en {self.matiere}{cible} : {self.valeur}/20"


class GestionNotes:
    def __init__(self):
        self.notes = []

    def ajouter_note(self, note):
        self.notes.append(note)

    def afficher_notes(self, id_etudiant=None):
        filtrees = (
            [n for n in self.notes if n.id_etudiant == id_etudiant]
            if id_etudiant is not None
            else self.notes
        )
        if not filtrees:
            print("Aucune note enregistrée.")
            return
        print("=== Liste des notes ===")
        for note in filtrees:
            print(note)

    def calculer_moyenne(self, id_etudiant=None):
        filtrees = (
            [n for n in self.notes if n.id_etudiant == id_etudiant]
            if id_etudiant is not None
            else self.notes
        )
        if not filtrees:
            return 0.0
        return sum(n.valeur for n in filtrees) / len(filtrees)