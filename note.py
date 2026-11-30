class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"Note en {self.matiere} : {self.valeur}/20"