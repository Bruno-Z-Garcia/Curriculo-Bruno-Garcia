"""Os três PDFs do currículo (português, inglês e espanhol), a partir do curriculo.yaml.

    .venv\\Scripts\\python gerar_pdf.py

Grava em assets/, com os mesmos nomes de sempre: Bruno_Garcia_Curriculo.pdf, Bruno_Garcia_Resume_EN.pdf e
Bruno_Garcia_Curriculum_ES.pdf. O texto sai como texto (e não como imagem), para os sistemas de recrutamento lerem.
"""

import re
from pathlib import Path
from xml.sax.saxutils import escape

import yaml
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, KeepTogether, ListFlowable, ListItem, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

RAIZ = Path(__file__).resolve().parent
IDIOMAS = ("pt", "en", "es")
ARQUIVOS = {"pt": "Bruno_Garcia_Curriculo.pdf", "en": "Bruno_Garcia_Resume_EN.pdf", "es": "Bruno_Garcia_Curriculum_ES.pdf"}
PAGINA = {"pt": "zarcia.com.br/curriculo-bruno-garcia", "en": "zarcia.com.br/en/curriculo-bruno-garcia", "es": "zarcia.com.br/es/curriculo-bruno-garcia"}
MESES = {
    "pt": ("Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"),
    "en": ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
    "es": ("Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"),
}
TITULOS = {
    "documento": {"pt": "Currículo", "en": "Resume", "es": "Currículum"},
    "resumo": {"pt": "Resumo profissional", "en": "Professional summary", "es": "Resumen profesional"},
    "experiencia": {"pt": "Experiência profissional", "en": "Professional experience", "es": "Experiencia profesional"},
    "projetos": {"pt": "Projetos em destaque", "en": "Selected projects", "es": "Proyectos destacados"},
    "habilidades": {"pt": "Habilidades técnicas", "en": "Technical skills", "es": "Habilidades técnicas"},
    "formacao": {"pt": "Formação acadêmica", "en": "Education", "es": "Formación académica"},
    "cursos": {"pt": "Cursos e certificados", "en": "Courses and certificates", "es": "Cursos y certificados"},
    "idiomas": {"pt": "Idiomas e voluntariado", "en": "Languages and volunteering", "es": "Idiomas y voluntariado"},
    "outros": {"pt": "Outros", "en": "Other", "es": "Otros"},
    "atual": {"pt": "Atual", "en": "Present", "es": "Actual"},
}

ESCURO = colors.HexColor("#17201b")
DESTAQUE = colors.HexColor("#0f7040")  # o verde da ZARCIA, fechado para o papel
CINZA = colors.HexColor("#56615b")
LINHA = colors.HexColor("#c8d6cd")
LARGURA = 17.8 * cm - 12  # a folha menos as margens e o respiro que o reportlab deixa dos dois lados


def _fontes():
    """A Segoe UI do Windows; em outro sistema, a Helvetica."""
    pasta = Path(r"C:\Windows\Fonts")
    arquivos = {"Corpo": "segoeui.ttf", "Corpo-Bold": "segoeuib.ttf", "Corpo-Italic": "segoeuii.ttf", "Corpo-BoldItalic": "segoeuiz.ttf"}
    if not all((pasta / a).is_file() for a in arquivos.values()):
        return "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"
    for nome, arquivo in arquivos.items():
        pdfmetrics.registerFont(TTFont(nome, str(pasta / arquivo)))
    pdfmetrics.registerFontFamily("Corpo", normal="Corpo", bold="Corpo-Bold", italic="Corpo-Italic", boldItalic="Corpo-BoldItalic")
    return "Corpo", "Corpo-Bold", "Corpo-Italic"


F, FB, FI = _fontes()
_st = ParagraphStyle
NOME = _st("nome", fontName=FB, fontSize=23, leading=27, textColor=ESCURO)
CARGO = _st("cargo", fontName=F, fontSize=11.5, leading=15, textColor=DESTAQUE, spaceBefore=2)
CONTATO = _st("contato", fontName=F, fontSize=9, leading=13, textColor=CINZA, spaceBefore=3)
SECAO = _st("secao", fontName=FB, fontSize=11, leading=14, textColor=DESTAQUE, spaceBefore=8, keepWithNext=True)
EMPRESA = _st("empresa", fontName=FB, fontSize=10.5, leading=13.5, textColor=ESCURO)
FUNCAO = _st("funcao", fontName=FB, fontSize=9.5, leading=12.5, textColor=DESTAQUE)
DATA = _st("data", fontName=FI, fontSize=9, leading=12.5, textColor=CINZA, alignment=TA_RIGHT)
CORPO = _st("corpo", fontName=F, fontSize=9.2, leading=11.7, textColor=ESCURO, alignment=TA_JUSTIFY)
ITEM = _st("item", parent=CORPO, alignment=0)
CATEGORIA = _st("categoria", fontName=FB, fontSize=9.2, leading=11.7, textColor=ESCURO)


def carregar():
    return yaml.safe_load((RAIZ / "curriculo.yaml").read_text(encoding="utf-8"))


def no_idioma(valor, idioma):
    """O texto no idioma: um mapa {pt, en, es} vira o texto dele; o que não muda com o idioma vai direto."""
    if isinstance(valor, dict) and set(valor) <= set(IDIOMAS):
        valor = valor.get(idioma) or valor.get("pt") or ""
    return str(valor)


def mes(data, idioma):
    ano, numero = data.split("-")
    nome = MESES[idioma][int(numero) - 1]
    return f"{nome}/{ano}" if idioma == "pt" else f"{nome} {ano}"


def periodo(cargo, idioma):
    return f"{mes(cargo['inicio'], idioma)} – {mes(cargo['fim'], idioma) if cargo.get('fim') else TITULOS['atual'][idioma]}"


def _tabela(linhas, larguras, acima=0.0, abaixo=0.0, direita=0):
    t = Table(linhas, colWidths=larguras)
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), direita),
        ("TOPPADDING", (0, 0), (-1, -1), acima), ("BOTTOMPADDING", (0, 0), (-1, -1), abaixo),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def _link(endereco, texto):
    return f'<a href="{escape(endereco)}" color="#0f7040">{escape(texto)}</a>'


def montar(cv, idioma):
    """A lista de blocos do PDF num idioma."""
    def t(valor):
        return escape(no_idioma(valor, idioma))

    def secao(chave):
        linha = HRFlowable(width="100%", thickness=0.8, color=LINHA, spaceBefore=2, spaceAfter=5)
        linha.keepWithNext = True  # um título nunca sobra sozinho no fim da página
        return [Paragraph(TITULOS[chave][idioma].upper(), SECAO), linha]

    def duas(esquerda, direita, estilo):
        return _tabela([[Paragraph(esquerda, estilo), Paragraph(direita, DATA)]], [12.2 * cm, LARGURA - 12.2 * cm], acima=0.5)

    def pontos(itens):
        return ListFlowable(
            [ListItem(Paragraph(t(i), ITEM), leftIndent=13, value="•") for i in itens],
            bulletType="bullet", bulletFontName=F, bulletFontSize=9.2, bulletColor=DESTAQUE, spaceBefore=2, spaceAfter=1,
        )

    sep = " &nbsp;·&nbsp; "
    blocos = [
        Paragraph(t(cv["nome"]), NOME),
        Paragraph(f"{t(cv['cargo'])} | {t(cv['areas'])}", CARGO),
        Paragraph(sep.join([t(cv["local"]), t(cv["whatsapp_exibido"]), _link("mailto:" + cv["email"], cv["email"])]), CONTATO),
        Paragraph(sep.join([
            _link(cv["linkedin"], cv["linkedin"].removeprefix("https://www.").rstrip("/")),
            _link(cv["github"], cv["github"].removeprefix("https://")),
            _link("https://" + PAGINA[idioma], PAGINA[idioma]),
        ]), CONTATO),
        *secao("resumo"),
        Paragraph(t(cv["resumo"]), CORPO),
        *secao("experiencia"),
    ]
    for i, exp in enumerate(cv["experiencias"]):
        if i:
            blocos.append(Spacer(1, 6))
        cargos = exp["cargos"]
        nome = f"{t(exp['empresa'])}, {t(exp['local'])}"
        for j, cargo in enumerate(cargos):
            grupo = []
            if j == 0:
                # com um cargo só, a data fica ao lado da empresa; com mais de um, a empresa mostra o período inteiro
                todo = {"inicio": cargos[-1]["inicio"], "fim": cargos[0].get("fim")}
                grupo.append(duas(nome, periodo(todo, idioma), EMPRESA))
            else:
                blocos.append(Spacer(1, 3))
            grupo.append(duas(t(cargo["nome"]), periodo(cargo, idioma) if len(cargos) > 1 else "", FUNCAO))
            grupo.append(pontos(cargo["pontos"]))
            blocos.append(KeepTogether(grupo))

    blocos += [PageBreak(), *secao("projetos")]  # a segunda página começa nos projetos, nos três idiomas
    for area in cv["projetos"]:
        for projeto in area["itens"]:
            if not projeto.get("pdf"):
                continue
            nome = t(projeto["nome"])
            if projeto.get("site"):
                nome += f' <font name="{F}" size="8.5">({_link(projeto["site"], projeto["site"].removeprefix("https://").removeprefix("www."))})</font>'
            elif area["chave"] in ("logistica", "comex"):
                nome += f' <font name="{F}" size="8.5" color="#56615b">({"Cargolift" if area["chave"] == "logistica" else "Plenna"})</font>'
            feito_com = ", ".join(t(x) for x in projeto["tecnologias"])
            nome += f' &nbsp;<font name="{FI}" size="8.3" color="#56615b">{feito_com}</font>'
            blocos.append(KeepTogether([Paragraph(nome, FUNCAO), Paragraph(t(projeto["texto"]), ITEM), Spacer(1, 3)]))

    blocos += secao("habilidades")
    linhas = [[Paragraph(t(h["nome"]), CATEGORIA), Paragraph(", ".join(t(i) for i in h["itens"]), ITEM)] for h in cv["habilidades"]]
    blocos.append(_tabela(linhas, [4.4 * cm, LARGURA - 4.4 * cm], 1.2, 1.2, 4))

    blocos += secao("formacao")
    blocos += [duas(f"{t(f['nome'])}, {t(f['escola'])}", t(f["periodo"]), EMPRESA) for f in cv["formacao"]]

    # os cursos da mesma escola numa linha só, sem repetir a palavra "curso": o currículo fica em duas páginas
    escola = cv["certificados"][0]["escola"]
    da_escola = [f"{re.sub(r'^Curso (de )?| Course$', '', t(c['nome']))} ({c['data'][:4]})" for c in cv["certificados"]]
    outros = [f"{t(c['nome'])}, {t(c['escola'])} ({c['ano']})" for c in cv["outros_cursos"]]
    linhas = [[Paragraph(titulo, CATEGORIA), Paragraph(", ".join(nomes), ITEM)] for titulo, nomes in ((t(escola), da_escola), (TITULOS["outros"][idioma], outros))]
    blocos.append(KeepTogether([*secao("cursos"), _tabela(linhas, [4.4 * cm, LARGURA - 4.4 * cm], 1.2, 1.2, 4)]))

    falados = sep.join(f"{t(i['nome'])} ({t(i['nivel'])})" for i in cv["idiomas"])
    blocos.append(KeepTogether([*secao("idiomas"), Paragraph(falados, ITEM), Spacer(1, 2), Paragraph(t(cv["voluntariado"]), ITEM)]))
    return blocos


def gerar(cv=None):
    cv = cv or carregar()
    feitos = []
    for idioma, nome in ARQUIVOS.items():
        destino = RAIZ / "assets" / nome
        SimpleDocTemplate(
            str(destino), pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.1 * cm, bottomMargin=1 * cm,
            title=f"{TITULOS['documento'][idioma]}: {cv['nome']}", author=cv["nome"], subject=no_idioma(cv["areas"], idioma),
            lang={"pt": "pt-BR", "en": "en-US", "es": "es"}[idioma],
        ).build(montar(cv, idioma))
        feitos.append(destino)
    return feitos


if __name__ == "__main__":
    for arquivo in gerar():
        print(f"PDF: {arquivo.relative_to(RAIZ)}")
