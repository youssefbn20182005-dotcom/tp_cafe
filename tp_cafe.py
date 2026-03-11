# ****************************
# TP POO Python : Système de boissons
# ****************************

from abc import ABC, abstractmethod
from dataclasses import dataclass


# ****************************
# Classe abstraite Boisson
# ****************************
class Boisson(ABC):

    @abstractmethod
    def cout(self):
        pass

    @abstractmethod
    def description(self):
        pass

    # Permet de combiner deux boissons
    def __add__(self, other):
        return BoissonCombinee(self, other)


# ****************************
# Boissons concrètes
# ****************************
class Cafe(Boisson):

    def cout(self):
        return 2.0

    def description(self):
        return "Café simple"


class The(Boisson):

    def cout(self):
        return 1.5

    def description(self):
        return "Thé"

# ****************************
# Classe décorateur
# ****************************

class Ingredient(Boisson):

    def __init__(self, boisson):
        self.boisson = boisson


class Lait(Ingredient):

    def cout(self):
        return self.boisson.cout() + 0.5

    def description(self):
        return self.boisson.description() + ", Lait"


class Sucre(Ingredient):

    def cout(self):
        return self.boisson.cout() + 0.2

    def description(self):
        return self.boisson.description() + ", Sucre"


class Caramel(Ingredient):

    def cout(self):
        return self.boisson.cout() + 0.7

    def description(self):
        return self.boisson.description() + ", Caramel"


# ****************************
# Combinaison de boissons
# ****************************

class BoissonCombinee(Boisson):

    def __init__(self, b1, b2):
        self.b1 = b1
        self.b2 = b2

    def cout(self):
        return self.b1.cout() + self.b2.cout()

    def description(self):
        return self.b1.description() + " + " + self.b2.description()


# ****************************
# Classe Client
# ****************************

@dataclass
class Client:
    nom: str
    numero: int
    points: int = 0


# ****************************
# Classe Commande
# ****************************
class Commande:

    def __init__(self, client):
        self.client = client
        self.boissons = []

    def ajouter_boisson(self, boisson):
        self.boissons.append(boisson)

    def prix_total(self):
        total = 0
        for b in self.boissons:
            total += b.cout()
        return total

    def afficher(self):
        print("Client :", self.client.nom)
        print("Boissons commandées :")

        for b in self.boissons:
            print("-", b.description())

        print("Prix total :", self.prix_total(), "€")


# ****************************
# Commande sur place
# ****************************
class CommandeSurPlace(Commande):

    def afficher(self):
        print("Commande sur place")
        super().afficher()


# ****************************
# Commande à emporter
# ****************************
class CommandeEmporter(Commande):

    def afficher(self):
        print("Commande à emporter")
        super().afficher()


# ****************************
# Programme fidélité
# ****************************
class Fidelite:

    def ajouter_points(self, client, montant):
        points = int(montant)
        client.points += points


# ****************************
# Commande avec fidélité     
# ****************************
class CommandeFidele(Commande, Fidelite):

    def valider(self):
        total = self.prix_total()
        self.ajouter_points(self.client, total)
        print("Points ajoutés :", int(total))


# ****************************
# Programme principal (test)
# ****************************

if __name__ == "__main__":

    # Création d'un client
    client1 = Client("Youssef", 1)

    # Création des boissons
    cafe = Cafe()
    cafe = Lait(cafe)
    cafe = Sucre(cafe)

    the = The()
    the = Caramel(the)

    # Combinaison des boissons
    menu = cafe + the

    # Création d'une commande fidèle
    commande = CommandeFidele(client1)

    commande.ajouter_boisson(menu)

    commande.afficher()

    # Validation et ajout des points
    commande.valider()

    print("Points du client :", client1.points)