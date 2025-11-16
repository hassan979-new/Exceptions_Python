from csv_reader import *
try:
    # list = csvReader.charger_csv("articles.csv")
    # list = csvReader.charger_csv("Exercice3/articles.csv")
    # list = csvReader.charger_csv("Exercice3/articles2.csv")
    # list = csvReader.charger_csv("Exercice3/articles3.csv")
    # list = csvReader.charger_csv("Exercice3/articles4.csv")
    list = csvReader.charger_csv("Exercice3/articles5.csv")
    print("Fichier csv : \n",list)
except CsvException as e:
    print("Erreur: ",e)