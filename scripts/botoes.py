"""Botões de link. No principal, a bola chama com dois pulos."""
from base import *

def montar(rotulo, destino, bola):
    H, R, tam = 46, 6, 18; w = largura(rotulo, tam, 640, 106); x = 22 + (R * 2 + 11 if bola else 0); W = math.ceil(x + w + 22); y = 29.4
    p = Peca(W, H, 3.2, rotulo, raio=10)
    p.add(f'<rect width="{W}" height="{H}" fill="{SUPER}"/>', texto(rotulo, x, y, tam, 640, 106))
    if bola:
        b = Bola(p, R, 22 + R, y - R + .4); b.espera(.9); b.salta(b.x, b.y, 11, afunda=1); b.salta(b.x, b.y, 5.5, afunda=.6); b.espera(3.2 - b.t); p.add(b.svg())
    return p.salvar(destino), W

if __name__ == "__main__":
    print(montar("Portfólio", os.path.join(SAIDA, "botao-portfolio.svg"), True), montar("LinkedIn", os.path.join(SAIDA, "botao-linkedin.svg"), False))
