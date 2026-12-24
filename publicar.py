"""Gera os PDFs e leva o currículo para o site da ZARCIA.

    .venv\\Scripts\\python publicar.py                 (o portal na pasta ao lado, ..\\ZARCIA)
    .venv\\Scripts\\python publicar.py <pasta do portal>

O que faz: os três PDFs (gerar_pdf.py), a foto sem o fundo, as logos, as telas dos projetos, as imagens de cada
certificado (a da lista e a que abre no clique) e a cópia do curriculo.yaml. No portal, tudo cai em nucleo/curriculo.yaml e static/curriculo/. Depois é conferir no portal e subir
a versão dele: aqui nada vai ao ar.
"""

import shutil
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFilter

import gerar_pdf

RAIZ = Path(__file__).resolve().parent
ASSETS = RAIZ / "assets"


def foto(destino):
    """A foto com o fundo branco transparente, para ficar sobre o céu da página. O fundo é o que encosta nas bordas e
    é quase branco: o branco de dentro (os olhos, os dentes) não sai."""
    imagem = Image.open(ASSETS / "Foto_perfil.jpg").convert("RGB")
    largura, altura = imagem.size
    marca = (255, 0, 255)
    pintada = imagem.copy()
    for ponto in [(0, 0), (largura - 1, 0), (0, altura // 3), (largura - 1, altura // 3), (largura // 2, 0)]:
        if min(pintada.getpixel(ponto)) > 225:
            ImageDraw.floodfill(pintada, ponto, marca, thresh=26)
    # a máscara: 0 onde a tinta entrou, 255 no resto
    pontos = pintada.tobytes()
    mascara = Image.frombytes("L", imagem.size, bytes(0 if pontos[i : i + 3] == bytes(marca) else 255 for i in range(0, len(pontos), 3)))
    mascara = mascara.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
    imagem.putalpha(mascara)
    imagem.save(destino, "WEBP", quality=90, method=6)


def certificado(origem, destino, largura=640):
    """A primeira página do certificado como imagem, desenhada no dobro do tamanho e reduzida, para as letras saírem lisas."""
    with pymupdf.open(origem) as documento:
        pagina = documento[0]
        escala = 2 * largura / pagina.rect.width
        pontos = pagina.get_pixmap(matrix=pymupdf.Matrix(escala, escala))
    imagem = Image.frombytes("RGB", (pontos.width, pontos.height), pontos.samples)
    imagem.resize((largura, round(largura * imagem.height / imagem.width)), Image.LANCZOS).save(destino, "WEBP", quality=82, method=6)


def publicar(portal):
    if not (portal / "app.py").is_file() or not (portal / "nucleo").is_dir():
        raise SystemExit(f"Não achei o portal em {portal}. Passe a pasta dele: python publicar.py <pasta>")
    cv = gerar_pdf.carregar()
    pdfs = gerar_pdf.gerar(cv)
    pasta = portal / "static" / "curriculo"
    (pasta / "certificados").mkdir(parents=True, exist_ok=True)
    for pdf in pdfs:
        shutil.copyfile(pdf, pasta / pdf.name)
    foto(pasta / "foto.webp")
    logos = {c["logo"] for c in cv["clientes"] if c.get("logo")} | {e["logo"] for e in cv["experiencias"] if e.get("logo")}
    for logo in sorted(logos):
        shutil.copyfile(ASSETS / "Clientes" / logo, pasta / logo)
    (pasta / "telas").mkdir(exist_ok=True)
    for tela in (t["arquivo"] for area in cv["projetos"] for t in area.get("telas", [])):
        shutil.copyfile(ASSETS / "Telas" / tela, pasta / "telas" / tela)
    for curso in cv["certificados"]:
        origem = ASSETS / "Certificados" / curso["arquivo"]
        shutil.copyfile(origem, pasta / "certificados" / curso["arquivo"])
        certificado(origem, pasta / "certificados" / (origem.stem + ".webp"))
        certificado(origem, pasta / "certificados" / (origem.stem + "-grande.webp"), 1600)
    shutil.copyfile(RAIZ / "curriculo.yaml", portal / "nucleo" / "curriculo.yaml")
    print(f"{len(pdfs)} PDFs, {len(cv['certificados'])} certificados e o conteúdo em {portal}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    publicar(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ.parent / "ZARCIA")
