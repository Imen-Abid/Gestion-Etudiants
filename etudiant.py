class Etudiant:
    def __init__(self, id_etudiant, nom, prenom):
        self.id_etudiant = id_etudiant
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Bonjour ! Étudiant [{self.id_etudiant}] : {self.prenom} {self.nom}"


class GestionEtudiants:
    def __init__(self):
        self.etudiants = []

    def ajouter_etudiant(self, etudiant):
        if any(e.id_etudiant == etudiant.id_etudiant for e in self.etudiants):
            raise ValueError(f"Un étudiant avec l'ID {etudiant.id_etudiant} existe déjà.")
        self.etudiants.append(etudiant)

    def supprimer_etudiant(self, id_etudiant):
        for i, e in enumerate(self.etudiants):
            if e.id_etudiant == id_etudiant:
                return self.etudiants.pop(i)
        raise KeyError(f"Aucun étudiant trouvé avec l'ID {id_etudiant}.")

    def afficher_etudiants(self):
        if not self.etudiants:
            print("Aucun étudiant enregistré.")
            return
        print("=== Liste des étudiants ===")
        for etudiant in self.etudiants:
            print(etudiant)
# test modification
