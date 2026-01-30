"""
Módulo para desenhar um quadrado com turtle graphics.
Turtle é um módulo gráfico que permite desenhar figuras geométricas
através de comandos simples.
"""

import turtle


def desenhar_quadrado(tartaruga, tamanho):
    """
    Desenha um quadrado.
    
    Args:
        tartaruga: objeto Turtle para desenhar
        tamanho: comprimento dos lados do quadrado em pixels
    """
    for _ in range(4):
        tartaruga.forward(tamanho)
        tartaruga.left(90)


# Configuração e execução
if __name__ == "__main__":
    fusca = turtle.Turtle()
    desenhar_quadrado(fusca, 100)
    turtle.exitonclick()    