class Etudiant:
    def __init__(self, id_etudiant, nom, prenom):
        self.id_etudiant = id_etudiant
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Étudiant [{self.id_etudiant}] : {self.prenom} {self.nom}"