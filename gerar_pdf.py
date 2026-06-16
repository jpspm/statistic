"""
Converte apresentacao.md para apresentacao.pdf.
Imagens são embutidas como base64 para funcionar offline.
"""

import base64
import re
from pathlib import Path
import markdown
from xhtml2pdf import pisa

BASE_DIR = Path(__file__).parent

def imagem_para_base64(caminho: Path) -> str:
    with open(caminho, 'rb') as f:
        dados = base64.b64encode(f.read()).decode('utf-8')
    return f'data:image/png;base64,{dados}'

def substituir_imagens(html: str, base_dir: Path) -> str:
    def substituir(match):
        src = match.group(1)
        arquivo = base_dir / src
        if arquivo.exists():
            return f'src="{imagem_para_base64(arquivo)}"'
        return match.group(0)
    return re.sub(r'src="([^"]+\.png)"', substituir, html)

md_texto = (BASE_DIR / 'apresentacao.md').read_text(encoding='utf-8')

html_corpo = markdown.markdown(
    md_texto,
    extensions=['tables', 'fenced_code', 'nl2br']
)

html_corpo = substituir_imagens(html_corpo, BASE_DIR)

html_completo = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @page {{
    size: A4;
    margin: 2cm 2.5cm;
  }}
  body {{
    font-family: Arial, sans-serif;
    font-size: 11pt;
    color: #1a1a1a;
    line-height: 1.6;
  }}
  h1 {{
    font-size: 20pt;
    color: #1a3a5c;
    border-bottom: 2px solid #1a3a5c;
    padding-bottom: 6px;
    margin-top: 0;
  }}
  h2 {{
    font-size: 15pt;
    color: #1a3a5c;
    border-bottom: 1px solid #ccc;
    padding-bottom: 4px;
    margin-top: 24px;
    page-break-before: always;
  }}
  h2:first-of-type {{
    page-break-before: avoid;
  }}
  h3 {{
    font-size: 12pt;
    color: #2c5f8a;
    margin-top: 16px;
  }}
  p {{
    margin: 8px 0;
    text-align: justify;
  }}
  img {{
    max-width: 100%;
    margin: 12px 0;
    display: block;
  }}
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 12px 0;
    font-size: 10pt;
  }}
  th {{
    background-color: #1a3a5c;
    color: white;
    padding: 6px 10px;
    text-align: left;
  }}
  td {{
    padding: 5px 10px;
    border-bottom: 1px solid #ddd;
  }}
  tr:nth-child(even) td {{
    background-color: #f2f6fa;
  }}
  blockquote {{
    border-left: 4px solid #2c5f8a;
    margin: 12px 0;
    padding: 6px 12px;
    background: #f0f5fb;
    color: #444;
    font-style: italic;
  }}
  code {{
    background: #f4f4f4;
    padding: 1px 4px;
    font-family: Courier, monospace;
    font-size: 10pt;
  }}
  hr {{
    border: none;
    border-top: 1px solid #ccc;
    margin: 16px 0;
  }}
</style>
</head>
<body>
{html_corpo}
</body>
</html>"""

saida = BASE_DIR / 'apresentacao.pdf'
with open(saida, 'wb') as f:
    resultado = pisa.CreatePDF(html_completo, dest=f, encoding='utf-8')

if resultado.err:
    print(f'Erro ao gerar PDF: {resultado.err}')
else:
    print(f'PDF gerado com sucesso: {saida}')
