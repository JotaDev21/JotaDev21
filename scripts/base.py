"""Movimento + texto em contorno (precisa de fonttools, brotli e uharfbuzz)."""
import io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from movimento import *

_t = TTFont(os.path.join(AQUI, "fontes", "MonaSans.woff2")); _t.flavor = None
_b = io.BytesIO(); _t.save(_b)
_face = hb.Face(_b.getvalue()); UPM = _face.upem

def _moldar(txt, wght, wdth):
    f = hb.Font(_face); f.set_variations({"wght": wght, "wdth": wdth})
    b = hb.Buffer(); b.add_str(txt); b.guess_segment_properties()
    hb.shape(f, b, {"kern": True, "liga": True})
    return f, b

def largura(txt, tam, wght=450, wdth=100, track=0):
    f, b = _moldar(txt, wght, wdth)
    return sum(p.x_advance for p in b.glyph_positions) * tam / UPM + track * tam * max(len(txt) - 1, 0)

def contorno(txt, x, y, tam, wght=450, wdth=100, track=0, casas=2):
    """Devolve o 'd' de um path com o texto já desenhado (não depende de fonte instalada)."""
    f, b = _moldar(txt, wght, wdth); s = tam / UPM; d = []
    px = x
    df = hb.DrawFuncs(); st = {"ox": 0, "oy": 0}
    P = lambda X, Y: f"{n(st['ox'] + X * s, casas)} {n(st['oy'] - Y * s, casas)}"
    df.set_move_to_func(lambda X, Y, _: d.append("M" + P(X, Y)))
    df.set_line_to_func(lambda X, Y, _: d.append("L" + P(X, Y)))
    df.set_quadratic_to_func(lambda a, b_, X, Y, _: d.append("Q" + P(a, b_) + " " + P(X, Y)))
    df.set_cubic_to_func(lambda a, b_, c, e, X, Y, _: d.append("C" + P(a, b_) + " " + P(c, e) + " " + P(X, Y)))
    df.set_close_path_func(lambda _: d.append("Z"))
    for info, pos in zip(b.glyph_infos, b.glyph_positions):
        st["ox"], st["oy"] = px + pos.x_offset * s, y - pos.y_offset * s
        f.draw_glyph(info.codepoint, df, None)
        px += pos.x_advance * s + track * tam
    return "".join(d)

def texto(txt, x, y, tam, wght=450, wdth=100, cor=CLARO, anc="i", track=0, classe="", casas=2):
    if anc != "i":
        w = largura(txt, tam, wght, wdth, track); x = x - (w if anc == "f" else w / 2)
    c = f' class="{classe}"' if classe else ""
    return f'<path{c} fill="{cor}" d="{contorno(txt, x, y, tam, wght, wdth, track, casas)}"/>'

