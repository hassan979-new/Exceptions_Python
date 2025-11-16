from csv_reader import *
import logging

logging.basicConfig(filename="Exercice3/erreurs.log",level=logging.ERROR)
if __name__ == "__main__":
    chemin = "Exercice3/articles.csv"
    try:
        articles = csvReader.charger_csv(chemin)
        print("Articles chargés :", articles)
    except CsvException as e:
        print("Erreur :", e)
        logging.exception(e)
