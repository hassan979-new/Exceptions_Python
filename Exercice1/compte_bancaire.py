class SoldeInsuffisantException(Exception):
    def __init__(self, message):
        super().__init__(message)

class MontantNegatifException(Exception):
    def __init__(self, message):
        super().__init__(message)

class CompteBancaire :
    def __init__(self,nom:str,solde:float):
        self.__nom = nom
        self.__solde = solde

    def deposer(self,montan):
        if montan <= 0 :
            raise MontantNegatifException("Montant insuffisant pour ce deposer.")
        self.__solde += montan

    def retirer(self,montant):
        if montant > self.__solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
        self.__solde -= montant

    def afficher(self):
        print(f"Compte {self.__nom}, Solde : {self.__solde}DH")

