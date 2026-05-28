"""Módulo responsável pela estrutura do labirinto."""
from rich.console import Console

console = Console()

def criar_labirinto():

    return [

        [1,1,1,1,1,1,1,1,1,1,1],
        [1,0,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,1,1,1,1,1,0,1],
        [1,0,1,0,0,0,0,0,1,0,1],
        [1,0,1,0,1,1,1,0,1,0,1],
        [1,0,0,0,1,0,1,0,0,0,1],
        [1,1,1,0,1,0,1,1,1,0,1],
        [1,0,0,0,0,0,0,0,1,0,1],
        [1,0,1,1,1,1,1,0,1,0,1],
        [1,0,0,0,0,0,1,0,0,0,1],
        [1,1,1,1,1,1,1,1,1,0,1]

    ]


def imprimir_labirinto(mapa, pos_jogador):

    console.clear()

    for i, linha in enumerate(mapa):

        for j, celula in enumerate(linha):

            if [i,j] == pos_jogador:

                console.print(
                    "[bold yellow]😀[/]",
                    end=""
                )

            elif celula == 1:

                console.print(
                    "[bright_blue]█[/]",
                    end=""
                )

            else:

                console.print(
                    "[grey70]·[/]",
                    end=""
                )

        print()