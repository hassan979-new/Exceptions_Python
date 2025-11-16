from compte_bancaire import CompteBancaire,SoldeInsuffisantException, MontantNegatifException
import logging

logging.basicConfig(filename="Exercice1/app.log", level=logging.ERROR)
logger = logging.getLogger(__name__)

try:
    compte = CompteBancaire("Hassan",500.0)
    compte.afficher()
    compte.deposer(-23)
    compte.retirer(1000)
except SoldeInsuffisantException as e:
    print("Erreur: ",e)
    logger.exception("Ereur!")
except MontantNegatifException as e :
    print("Erreur: ",e)
    logger.exception("Ereur!")