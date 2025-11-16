
# 🧮 Exceptions

## 📘 Description

Cette série de projets Python explore les exceptions personnalisées, la validation stricte des données et la journalisation des erreurs métier :

- Utilisation de try/except avec des classes d’exception spécialisées (MontantNegatifException, CapaciteDepasseeException, etc.)

- Encapsulation des données avec des attributs privés et des méthodes d’accès

- Validation des entrées utilisateur et des fichiers externes (prix, nom, nombre de places)

- Journalisation des anomalies dans des fichiers log avec le module logging

## 📂 Project Structure
````
projets/
├── Exercice1/
│   ├── compte_bancaire.py
│   ├── app.log
│   └── main.py
├── Exercice2/
│   ├── evenement.py
│   ├── erreur.log
│   └── main.py
├── Exercice3/
│   ├── csv_reader.py
│   ├── articles.csv
│   ├── articles2.csv
│   ├── articles3.csv
│   ├── articles4.csv
│   ├── articles5.csv
│   └── main.py
│   ├── erreurs.log
│   └── tests_csv.py
└── README.md
````


## ⚙️ Features

### **1.** CompteBancaire – Gestion des dépôts et retraits 
Classe SoldeInsuffisantException (hérite de Exception) 

Classe MontantNegatifException (hérite de Exception)

Classe CompteBancaire 
- Attributs privés : __nom, __solde 

Méthodes :

- deposer(montant) : ajoute au solde, lève MontantNegatifException si montant ≤ 0

- retirer(montant) : soustrait du solde, lève SoldeInsuffisantException si montant > solde

- afficher() : affiche le nom et le solde du compte

Programme principal :

- Création d’un compte

- Tentatives de dépôt et retrait invalides

- Gestion des exceptions avec affichage et journalisation

### **2.** venement – Réservations avec contrôle de capacité 
Classe ReservationException (hérite de Exception) 

Sous-classes : CapaciteDepasseeException, NombreInvalideException, NomClientInvalideException

Classe Evenement 
- Attributs privés : __nom, __capacite, __places_reservees 

- Méthodes :

- reserver(nom_client, nb_places) : vérifie nom, nombre et capacité, lève exceptions si invalides

- afficher() : affiche l’état des réservations

Programme principal :

- Création d’un événement

- Tentatives de réservation invalides (nom vide, nombre négatif, capacité dépassée)

- Gestion des exceptions avec affichage et journalisation

### **3.** svReader – Chargement et validation de fichiers CSV
Classe CsvException(Hérite de Exception)

Sous-classes

- FichierIntrouvableException

- LigneInvalideException

- PrixNegatifException

Classe csvReader

Méthode statique (charger_csv(chemin) ) :

- Vérifie l’existence du fichier

- Vérifie les colonnes attendues (id, nom, prix)

- Contrôle chaque ligne (prix numérique et positif)

- Lève des exceptions si données invalides

- Retourne une liste de dictionnaires valides

Programme principal

- Chargement du fichier articles.csv

- Tests sur plusieurs fichiers CSV

- Gestion des exceptions avec affichage et journalisation (logging)
## 🖥️ Example Execution


### Exercice1 :
##### MontantNegatifException:
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/da8b5f29-ad73-42d2-981d-104f3941e0b2" />
##### SoldeInsuffisantException:
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/0b891735-7868-4755-af70-dcc4a6275f1e" />
###  Exercice2 : 
##### NomClientInvalideException :
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/677fd6be-5de7-436c-9bd4-8a62447c29af" />
##### NombreInvalideException :
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/cbaed753-1729-453d-b499-5a29b6c5c0b7" />
##### CapaciteDepasseeException :
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/91e52bf2-3cd5-4ad3-8a12-8df74d65a5cb" />

###  Exercice3 : 
##### articles.csv :
- <img width="480" height="209" alt="image" src="https://github.com/user-attachments/assets/5824bc14-ced6-435a-8c7b-31d098e2aadc" />
##### main :
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/ed42e654-cc39-4e6c-944d-acc750c26383" />
##### test :
- <img width="480" height="504" alt="image" src="https://github.com/user-attachments/assets/1014f649-b8c7-4299-8ff0-d4f4196585ea" />
## 💡 Concepts Practiced

- Créer des exceptions personnalisées pour gérer des cas métier spécifiques

- Utiliser la journalisation pour tracer les erreurs dans des fichiers log

- Valider les entrées utilisateur et données externes (montants, réservations, fichiers CSV)

## 🧑‍💻 Author

- 👤 Agouram Hassan
- 🏫 Programmation orientée objet : python
- 🎓 Instructor	Mr.LACHGAR
- 📅 16	novembre 2025
