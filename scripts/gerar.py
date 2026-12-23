"""Refaz todas as peças animadas do perfil.

  pip install fonttools brotli uharfbuzz
  python3 scripts/gerar.py

Cores e gravidade ficam em movimento.py; textos dos cartões, em cartoes.py; ferramentas, em ferramentas.py.
O gráfico de atividade é refeito sozinho todo dia por .github/workflows/atividade.yml.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(AQUI, "..", "assets"), exist_ok=True)
for f in ("cabecalho", "botoes", "cartoes", "ferramentas", "glifos"): subprocess.run([sys.executable, os.path.join(AQUI, f + ".py")], check=True)
