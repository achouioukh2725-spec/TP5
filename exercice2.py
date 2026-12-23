
# ==========================================
# 1. Hiérarchie des exceptions personnalisées
# ==========================================

class ReservationException(Exception):

    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


# ==========================================
# 2. Classe Evenement
# ==========================================

class Evenement:

    def __init__(self, nom, capacite):

        if not nom.strip():
            raise ValueError("Le nom de l'événement est obligatoire.")

        if capacite <= 0:
            raise ValueError("La capacité doit être positive.")

        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client, nb_places):

        # Vérification du nom du client
        if not nom_client.strip():
            raise NomClientInvalideException(
                "Nom du client requis."
            )

        # Vérification du nombre de places
        if nb_places <= 0:
            raise NombreInvalideException(
                "Nombre de places invalide."
            )

        # Vérification de la capacité
        if self.places_reservees + nb_places > self.capacite:
            raise CapaciteDepasseeException(
                "Capacité dépassée."
            )

        # Confirmation de la réservation
        self.places_reservees += nb_places

        print(
            f"Réservation confirmée pour {nom_client} "
            f"({nb_places} places)."
        )

    def afficher(self):

        print(
            f"Événement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} "
            f"places réservées"
        )


# ==========================================
# 3. Programme principal
# ==========================================

if __name__ == "__main__":

    event = Evenement("Concert", 5)

    try:
        event.reserver("", 2)

    except ReservationException as e:
        print("Erreur:", e)

    event.afficher()
