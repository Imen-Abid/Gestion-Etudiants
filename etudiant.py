class Etudiant:
    def __init__(self, id_etudiant, nom, prenom):
        self.id_etudiant = id_etudiant
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Étudiant [{self.id_etudiant}] : {self.prenom} {self.nom}"


class GestionEtudiants:
    def __init__(self):
        self.etudiants = []

    def ajouter_etudiant(self, etudiant):
        if any(e.id_etudiant == etudiant.id_etudiant for e in self.etudiants):
            raise ValueError(f"Un étudiant avec l'ID {etudiant.id_etudiant} existe déjà.")
        self.etudiants.append(etudiant)
