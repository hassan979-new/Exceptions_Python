import csv,os

class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)

class FichierIntrouvableException(CsvException):pass
class LigneInvalideException(CsvException):pass
class PrixNegatifException(CsvException):pass

class csvReader:
    @staticmethod
    def charger_csv(chemin : str):
        list=[]
        if not os.path.exists(chemin):
            raise FichierIntrouvableException(f"Le fichier '{chemin}' est introuvable")
        with open(chemin,newline="",encoding="utf-8") as fichier:
            lire = csv.DictReader(fichier,delimiter=';')
            expected_fields  = ['id','nom','prix']
            if lire.fieldnames != expected_fields:
                raise LigneInvalideException(f"Colonnes invalides dans le fichier : {lire.fieldnames}")
            for num_line, column in enumerate(lire,start=2):
                if not any(column.values()):
                    continue

                if None in column or len(column) != len(expected_fields):
                    raise LigneInvalideException(f"Ligne {num_line} invalide : {column}")
                
                prix = column["prix"]
                try:
                    prix = float(prix)
                except ValueError :
                    raise PrixNegatifException(f"Ligne {num_line} : prix non numérique ({prix})")
                if prix<=0:
                    raise PrixNegatifException(f"Ligne {num_line} : prix négatif ou nul ({prix})")
                
                column['prix'] = prix
                list.append(column)
    
        return list
        