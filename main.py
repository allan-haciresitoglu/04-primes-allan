"""
Ce script vérifie quels nombres sont premiers jusqu'à 99
et les affiche dans le terminal.
"""
from math import sqrt

#### Fonction secondaire


def isprime(p: int) -> bool:
    """Vérifie si un nombre est premier.

    Args:
        p (int): Le nombre a vérifié.

    Returns:
        bool: Résultat si p est premier ou non
    """
    if p==1:
        return False
    div_potentiel=sqrt(p)
    for i in range (2,int(div_potentiel)+1):
        if p%i==0 :
            return False
    return True

#### Fonction principale


def main():
    """
    Itère sur les nombres de 0 à 99, appelle isprime() pour chacun,
    et affiche les nombres premiers trouvés à la console.

    Args:
        Aucun.

    Returns:
        Rien.
    """
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()


if __name__ == "__main__":
    main()
