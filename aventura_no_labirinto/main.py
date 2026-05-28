import os
import argparse
from aventura_pkg import labirinto, jogador, utils


def iniciar_jogo():
    # 1. Configurando a CLI
    parser = argparse.ArgumentParser(
        description="Aventura no Labirinto"
    )

    parser.add_argument(
        '--name',
        required=True,
        help="Nome do jogador"
    )

    parser.add_argument(
        '--color',
        default="blue",
        help="Cor das paredes"
    )

    parser.add_argument(
        '--dificuldade',
        type=int,
        choices=[1, 4, 10],
        default=1
    )

    parser.add_argument(
        '--vitorias',
        action='store_true',
        help="Mostrar recordes"
    )

    parser.add_argument(
        '--rapido',
        action='store_true',
        help="Modo turbo"
    )

    args = parser.parse_args()

    print(f"Bem-vindo(a), {args.name}! Prepare-se.")

    # 2. Lógica principal
    mapa = labirinto.criar_labirinto()

    # jogador começa em linha 0, coluna 0
    pos = [1,1]

    # posição da saída do labirinto
    posicao_da_saida = [10,9]

    opcao = input(
        "Digite 1 para Jogar ou 2 para Instruções: "
    )

    match opcao:

        case "1":
            jogando = True

            while jogando:

                os.system(
                    'cls' if os.name == 'nt' else 'clear'
                )

                labirinto.imprimir_labirinto(
                    mapa,
                    pos
                )

                comando = input(
                    "Mova (W/A/S/D) ou 'q' para sair: "
                ).lower()

                if comando == 'q':
                    break

                nova_pos = jogador.mover(
                    pos,
                    comando
                )

                # valida movimento
                if mapa[nova_pos[0]][nova_pos[1]] == 0:
                    pos = nova_pos

                # vitória
                if pos == posicao_da_saida:
                    jogando = False
                    utils.animacao_vitoria(3)

        case "2":
            utils.imprime_instrucoes()


if __name__ == "__main__":
    iniciar_jogo()