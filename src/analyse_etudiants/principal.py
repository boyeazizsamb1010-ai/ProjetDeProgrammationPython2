"""Point d'entrée."""

from .rapport import executer


def principal():
    executer("donnees", "sorties")


if __name__ == "__main__":
    principal()
