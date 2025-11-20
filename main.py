"""
Module principal pour la vérification des nombres premiers.
"""
from math import sqrt

#### Fonction secondaire


def isprime(p):
    """
    Vérifie si l'entier p est un nombre premier.
    """
    if p<=1:
        return False
    for i in range(2, int(sqrt(p)+1)):
        if p%i==0:
            return False
    return True

#### Fonction principale


def main():

    """
    Fonction principale du programme.
    Affiche les nombres premiers trouvés entre 0 et 99.
    """

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
