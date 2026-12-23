"""Cores, quadros-chave e a bola com gravidade. Só usa a biblioteca padrão do Python."""
import math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "..", "assets")

# ---------- cores ----------
FUNDO, FUNDO2 = "#0D3540", "#08262F"   # petróleo
SUPER   = "#154652"                    # superfície
SUPER2  = "#205D6B"                    # superfície clara
LINHA   = "#4C8C99"                    # linhas e apoio
SUAVE   = "#A9C8CD"                    # texto secundário
CLARO   = "#F2F7F6"                    # texto principal
AMBAR   = "#FFB020"                    # só a bola e o que ela acende

G = 1900.0                             # gravidade única para todas as peças (unid/s²)

def n(v, c=2):
    s = f"{v:.{c}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s

# ---------- quadros-chave ----------
SAI   = "cubic-bezier(.22,.8,.3,1)"       # desacelera
ENTRA = "cubic-bezier(.55,0,.8,.3)"       # acelera
VAIVEM = "cubic-bezier(.6,0,.3,1)"        # acelera e freia
SOBE  = "cubic-bezier(.333,.667,.667,1)"  # parábola exata, subida
DESCE = "cubic-bezier(.333,0,.667,.333)"  # parábola exata, queda
MOLA  = "cubic-bezier(.3,1.7,.5,1)"       # passa do ponto e volta

class Peca:
    def __init__(self, w, h, T, rotulo, fundo=True, raio=16, margem=0, fase=0):
        self.w, self.h, self.T, self.rotulo, self.margem, self.fase = w, h, T, rotulo, margem, fase
        self.css, self.defs, self.corpo = [], [], []
        self.fundo, self.raio, self._k = fundo, raio, 0
    def add(self, *s): self.corpo.extend(s); return self
    def anima(self, pontos, T=None, extra="", nome=None):
        """pontos = [(t, 'prop:valor;...', curva|None)] em segundos. Devolve o nome da classe."""
        T = T or self.T; self._k += 1; c = nome or f"a{self._k}"
        pontos = sorted(pontos, key=lambda p: p[0])
        assert pontos[-1][0] <= T + .002, f"quadro em {pontos[-1][0]:.2f}s passa do ciclo de {T:.2f}s"
        pontos = [(min(q[0], T), *q[1:]) for q in pontos]
        if pontos[0][0] > 0: pontos.insert(0, (0, pontos[0][1], None))
        if pontos[-1][0] < T: pontos.append((T, pontos[-1][1], None))
        q = []
        for t, prop, *cv in pontos:
            cv = cv[0] if cv else None
            q.append(f"{n(100 * t / T, 3)}%{{{prop}{';animation-timing-function:' + cv if cv else ''}}}")
        self.css.append(f"@keyframes {c}{{{''.join(q)}}}.{c}{{animation:{c} {n(T, 3)}s linear {n(-self.fase, 3) + 's ' if self.fase else ''}infinite{extra}}}")
        return c
    def salvar(self, caminho):
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        bg = ""
        defs = "".join(self.defs)
        if self.fundo:
            defs += (f'<linearGradient id="bg" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{FUNDO}"/>'
                     f'<stop offset="1" stop-color="{FUNDO2}"/></linearGradient>'
                     f'<clipPath id="q"><rect width="{self.w}" height="{self.h}" rx="{self.raio}"/></clipPath>')
            bg = f'<rect width="{self.w}" height="{self.h}" fill="url(#bg)"/>'
        corpo = "".join(self.corpo); m = self.margem
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m} {-m} {self.w + 2 * m} {self.h + 2 * m}" width="{self.w + 2 * m}" height="{self.h + 2 * m}" '
             f'role="img" aria-label="{self.rotulo}"><title>{self.rotulo}</title><style>{css}</style><defs>{defs}</defs>'
             + (f'<g clip-path="url(#q)">{bg}{corpo}</g>' if self.fundo else corpo) + "</svg>")
        open(caminho, "w", encoding="utf-8").write(s)
        return len(s)

# ---------- a bola ----------
class Bola:
    """Percurso com gravidade constante. x anda linear; y sobe e desce em parábola exata."""
    def __init__(self, peca, R, x, y, t=0.0, g=G):
        self.p, self.R, self.g = peca, R, g
        self.t, self.x, self.y = t, x, y
        self.kx, self.ky, self.ke = [(t, x)], [(t, y, None)], [(t, 1, 1)]
        self.toques = []; self.arcos = []
    def espera(self, dt):
        self.t += dt; self.kx.append((self.t, self.x)); self.ky.append((self.t, self.y, None)); self.ke.append((self.t, 1, 1))
    def salta(self, x1, y1, folga=70, contato=.09, afunda=4, marca=True):
        ya = min(self.y, y1) - folga
        ts, td = math.sqrt(2 * (self.y - ya) / self.g), math.sqrt(2 * (y1 - ya) / self.g)
        t0, x0, y0 = self.t, self.x, self.y
        self.arcos.append((x0, y0, x1, y1, ya, ts, td))
        self.ky[-1] = (self.ky[-1][0], self.ky[-1][1], SOBE)
        self.ky.append((t0 + ts, ya, DESCE))
        t1 = t0 + ts + td
        self.ke += [(t0 + .04, .975, 1.05), (t0 + min(.16, ts * .6), 1, 1), (t1 - min(.16, td * .6), 1, 1), (t1 - .02, .97, 1.055)]
        self.kx.append((t1, x1))
        self.t, self.x, self.y = t1, x1, y1
        if contato:
            self.toques.append(t1)
            self.ky += [(t1, y1, SAI), (t1 + contato * .5, y1 + afunda, ENTRA), (t1 + contato, y1, None)]
            self.ke += [(t1 + contato * .5, 1.13, .82), (t1 + contato, 1, 1)]
            self.kx.append((t1 + contato, x1)); self.t = t1 + contato
        else:
            self.ky.append((t1, y1, None)); self.ke.append((t1, 1, 1))
        return t1
    def desliza(self, x1, dt, y1=None):
        self.t += dt; self.x = x1; self.y = self.y if y1 is None else y1
        self.kx.append((self.t, x1)); self.ky.append((self.t, self.y, None)); self.ke.append((self.t, 1, 1))
    def pula_borda(self, x_novo, y_novo=None):
        """Sai por uma borda e reaparece na outra no mesmo instante."""
        self.t += .001; self.x = x_novo; self.kx.append((self.t, x_novo))
        if y_novo is not None: self.y = y_novo; self.ky.append((self.t, y_novo, None))
    def svg(self, repouso=None, cor=AMBAR):
        p, T = self.p, self.p.T
        cx = p.anima([(t, f"transform:translateX({n(x)}px)", None) for t, x in self.kx])
        cy = p.anima([(t, f"transform:translateY({n(y)}px)", c) for t, y, c in self.ky])
        vis = {}
        for t, a, b in self.ke: vis[round(t, 4)] = (a, b)
        ce = p.anima([(t, f"transform:scale({n(a, 3)},{n(b, 3)})", None) for t, (a, b) in sorted(vis.items())])
        rx, ry = repouso or (self.kx[0][1], self.ky[0][1])
        return (f'<g class="{cx}" style="transform:translateX({n(rx)}px)"><g class="{cy}" style="transform:translateY({n(ry)}px)">'
                f'<circle class="{ce}" style="transform-origin:0 {n(self.R)}px" r="{n(self.R)}" fill="{cor}"/></g></g>')
