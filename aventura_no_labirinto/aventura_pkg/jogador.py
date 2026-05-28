"""Módulo que controla as ações do jogador."""

def mover(pos, comando):

    nova_pos = pos.copy()

    match comando:

        case 'w':
            nova_pos[0] -= 1

        case 's':
            nova_pos[0] += 1

        case 'a':
            nova_pos[1] -= 1

        case 'd':
            nova_pos[1] += 1

    return nova_pos