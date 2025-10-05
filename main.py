
"""
Module pour le calcul et l'affichage de la suite de Syracuse (Collatz).
"""

from typing import List
from plotly.graph_objects import Scatter, Figure

def syr_plot(lsyr: List[int]) -> None:
    """
    Affiche la courbe de la suite de Syracuse avec Plotly.

    Args:
        lsyr (List[int]): La suite de Syracuse
    """
    title = f"Syracuse (n = {lsyr[0]})"
    fig = Figure({
        'layout': {
            'title': {'text': title},
            'xaxis': {'title': {'text': "x"}},
            'yaxis': {'title': {'text': "y"}},
        }
    })
    x = list(range(len(lsyr)))
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color="blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')


def syracuse_sequence(n: int) -> List[int]:
    """
    Génère la suite de Syracuse (suite de Collatz) à partir d'un entier positif n.

    Args:
        n (int): Entier de départ (> 0)

    Returns:
        List[int]: Liste des termes de la suite jusqu'à 1

    Raises:
        ValueError: Si n n'est pas un entier positif
    """
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Le paramètre 'n' doit être un entier positif supérieur à zéro.")
    sequence = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        sequence.append(n)
    return sequence


def temps_de_vol(l: List[int]) -> int:
    """
    Retourne le temps de vol tv : plus petit k tel que u_k == 1.

    Si la liste contient k éléments (incluant u0 et le 1 final), tv = k - 1.
    Args:
        l (List[int]): La suite de Syracuse
    Returns:
        int: temps de vol
    """
    if not l:
        raise ValueError("la liste ne doit pas être vide")
    return len(l) - 1

def temps_de_vol_en_altitude(l: List[int]) -> int:
    """
    Retourne le temps de vol en altitude d'une suite de Syracuse

    Args:
        l (List[int]): La suite de Syracuse

    Returns:
        int: le temps de vol en altitude
    """
    if not l:
        raise ValueError("la liste ne doit pas être vide")
    if len(l) < 2:
        return 0  # convention : pas d'itération suivante
    u0 = l[0]
    for k in range(len(l) - 1):
        if l[k + 1] < u0:
            return k
    return len(l) - 1


def altitude_maximale(l: List[int]) -> int:
    """
    Retourne l'altitude maximale d'une suite de Syracuse

    Args:
        l (List[int]): La suite de Syracuse

    Returns:
        int: l'altitude maximale
    """
    if not l:
        raise ValueError("la liste ne doit pas être vide")
    return max(l)

def print_syracuse_info(n: int) -> None:
    """
    Affiche la suite de Syracuse et sa longueur pour un entier donné.

    Args:
        n (int): Entier de départ
    """
    try:
        sequence = syracuse_sequence(n)
        print(f"Suite de Syracuse pour {n} : {sequence}")
        print(f"Longueur de la suite : {len(sequence)}")
    except ValueError as error:
        print(f"Erreur : {error}")

def main() -> None:
    """
    Point d'entrée du programme.
    """
    try:
        n = int(input("Entrez un entier positif pour calculer la suite de Syracuse : "))
        print_syracuse_info(n)
    except ValueError:
        print("Veuillez entrer un entier positif valide.")

if __name__ == "__main__":
    main()
