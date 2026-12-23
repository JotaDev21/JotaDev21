"""Gera glifos.json: os textos do gráfico já em contorno, para a tarefa diária não precisar de fonte nem de pacote."""
import json
from base import *

def g(s, tam, wght=450, wdth=100): return {"d": contorno(s, 0, 0, tam, wght, wdth), "w": round(largura(s, tam, wght, wdth), 2)}
if __name__ == "__main__":
    D = {"num": {c: g(c, 74, 760, 118) for c in "0123456789."}, "dig": {c: g(c, 16.5) for c in "0123456789/"},
         "txt": {"contrib": g("contribuições nos últimos 12 meses", 20.5, 640, 106), "contrib_a": g("contribuições nos", 20.5, 640, 106), "contrib_b": g("últimos 12 meses", 20.5, 640, 106),
                 "atual": g("atualizado em", 16.5), "cap1": g("Cada bloco é um dia com contribuição.", 16.5), "cap2": g("Quanto mais claro, mais contribuições.", 16.5)},
         "mes": {str(i + 1): g(m, 15.6) for i, m in enumerate("jan fev mar abr mai jun jul ago set out nov dez".split())}}
    json.dump(D, open(os.path.join(AQUI, "glifos.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(os.path.getsize(os.path.join(AQUI, "glifos.json")))
