from evenement import *
import logging

logging.basicConfig(filename="Exercice2/erreur.log",level=logging.ERROR)
try:
    event = Evenement("mariage",50)
    # event.reserver("",5)
    # event.reserver("hassan",-14)
    event.reserver("mohammed",70)
except ReservationException as e:
    print("Erreur: ",e)
    logging.exception("ReservationException")