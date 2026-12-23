
import os
import csv


# Exceptions personnalisées
class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


# Fonction de lecture CSV
def charger_csv(chemin):

    if not os.path.exists(chemin):
        raise FichierIntrouvableException(
            "Fichier CSV introuvable."
        )

    articles = []

    with open(chemin, "r", encoding="utf-8") as fichier:
        lecteur = csv.reader(fichier, delimiter=";")

        for numero, ligne in enumerate(lecteur, start=1):

            if not ligne or all(col.strip() == "" for col in ligne):
                continue

            if numero == 1 and ligne == ["id", "nom", "prix"]:
                continue

            if len(ligne) != 3:
                raise LigneInvalideException(
                    f"Ligne {numero} : trois colonnes sont requises."
                )

            identifiant, nom, prix = [col.strip() for col in ligne]

            if not identifiant or not nom:
                raise LigneInvalideException(
                    f"Ligne {numero} : identifiant ou nom manquant."
                )

            try:
                prix = float(prix)
            except ValueError:
                raise LigneInvalideException(
                    f"Ligne {numero} : prix non numérique."
                )

            if prix <= 0:
                raise PrixNegatifException(
                    f"Ligne {numero} : le prix doit être positif."
                )

            articles.append({
                "id": identifiant,
                "nom": nom,
                "prix": prix
            })

    return articles
