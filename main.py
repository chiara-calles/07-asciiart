"""
Module qui encode une chaîne de caractère par une liste de tuples
"""

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """

    # chaîne vide
    if not s:
        return []

    # Initialisation
    chars = [s[0]]    #  C = [s[0]]
    occurs = [1]      #  O = [1]
    k = 1         #  k = 1
    n = len(s)

    #algorithme itératif

    while k < n:
        if s[k] == s[k-1]:
            occurs[-1] = occurs[-1] + 1    #même caractère
        else:
            chars.append(s[k])   #nouveau caractère
            occurs.append(1)
        k = k + 1

    #tranformation C, O => liste de tuples
    return list(zip(chars, occurs))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """


    # cas de base
    if not s:
        return[]

    # recherche nombre de caractères identiques au premier
    first = s[0]
    count = 1
    i = 1

    while i < len(s) and s[i] == first:
        count = count + 1
        i = i + 1

    # appel récursif et construction du tuple
    return [(first, count)] + artcode_r(s[count:])


#### Fonction principale


def main():
    """
    Fonction principale qui a pour but de tester
    les deux fonctions secondaires
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
