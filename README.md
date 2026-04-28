# Alphabet Generator

API REST avec Flask pour générer aléatoirement des signes Odu d'Ifa.

## Installation

pip install -r requirements.txt

### Lancer le serveur

python app.py
Le serveur démarre sur http://localhost:3000

#### Avec curl

curl http://localhost:3000/fa/random

##### Ce qui a etet fait

Route GET /fa/random retournant un signe aléatoire

Lecture des signes depuis signes.json

Interface frontend avec bouton et affichage

Appel fetch AJAX sans rechargement de page

Gestion d'erreur si fichier JSON introuvable

###### Ce qui n'a pas ete fait

Base de données SQLite/PostgreSQL

Paramètre pour plusieurs signes

Prescriptions associées aux signes
