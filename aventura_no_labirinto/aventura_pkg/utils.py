"""Funções utilitárias e animações."""
import time

def animacao_vitoria(vezes):
    """Função recursiva que faz um brilho na tela ao vencer."""
    if vezes == 0:
        print("!!! VOCÊ ESCAPOU !!!")
        return
    else:
        print("✨ * BRILHO * ✨")
        time.sleep(0.5)
        animacao_vitoria(vezes - 1) # Chamada recursiva [14, 15]