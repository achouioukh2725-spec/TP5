
# Exception personnalisée
class SoldeInsuffisantException(Exception):

    def __init__(self, message):
        super().__init__(message)


# Classe CompteBancaire
class CompteBancaire:

    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant du dépôt doit être positif.")

        self.solde += montant
        print(f"Dépôt de {montant}€ effectué avec succès.")

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant du retrait doit être positif.")

        if montant > self.solde:
            raise SoldeInsuffisantException(
                "Solde insuffisant pour ce retrait."
            )

        self.solde -= montant
        print(f"Retrait de {montant}€ effectué avec succès.")

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde}€")


# Programme principal
if __name__ == "__main__":

    compte = CompteBancaire("Alice", 100)

    compte.afficher()

    try:
        compte.retirer(150)

    except SoldeInsuffisantException as e:
        print("Erreur:", e)

    compte.afficher()
