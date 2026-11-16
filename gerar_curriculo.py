# -*- coding: utf-8 -*-
"""Gera assets/Bruno_Garcia_Curriculo.pdf a partir do conteúdo definido aqui.

Uso: python gerar_curriculo.py
"""

import os
from itertools import zip_longest

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    CondPageBreak,
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "Bruno_Garcia_Curriculo.pdf")

# ---------------------------------------------------------------- fontes
FONTES_WINDOWS = {
    "Corpo": r"C:\Windows\Fonts\segoeui.ttf",
    "Corpo-Bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "Corpo-Italic": r"C:\Windows\Fonts\segoeuii.ttf",
    "Corpo-BoldItalic": r"C:\Windows\Fonts\segoeuiz.ttf",
}

if all(os.path.exists(p) for p in FONTES_WINDOWS.values()):
    for nome, caminho in FONTES_WINDOWS.items():
        pdfmetrics.registerFont(TTFont(nome, caminho))
    pdfmetrics.registerFontFamily(
        "Corpo", normal="Corpo", bold="Corpo-Bold",
        italic="Corpo-Italic", boldItalic="Corpo-BoldItalic",
    )
    F, FB, FI = "Corpo", "Corpo-Bold", "Corpo-Italic"
else:
    F, FB, FI = "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"

# ---------------------------------------------------------------- cores
ESCURO = colors.HexColor("#1c2733")
DESTAQUE = colors.HexColor("#1f5fa8")
CINZA = colors.HexColor("#5a6572")
LINHA = colors.HexColor("#c9d4de")

# ---------------------------------------------------------------- estilos
nome_st = ParagraphStyle("nome", fontName=FB, fontSize=23, leading=27, textColor=ESCURO)
cargo_st = ParagraphStyle("cargo", fontName=F, fontSize=11.5, leading=15, textColor=DESTAQUE, spaceBefore=2)
contato_st = ParagraphStyle("contato", fontName=F, fontSize=9, leading=13, textColor=CINZA, spaceBefore=4)
secao_st = ParagraphStyle("secao", fontName=FB, fontSize=11, leading=14, textColor=DESTAQUE, spaceBefore=9, keepWithNext=True)
empresa_st = ParagraphStyle("empresa", fontName=FB, fontSize=10.5, leading=13.5, textColor=ESCURO)
funcao_st = ParagraphStyle("funcao", fontName=FB, fontSize=9.5, leading=12.5, textColor=DESTAQUE)
data_st = ParagraphStyle("data", fontName=FI, fontSize=9, leading=12.5, textColor=CINZA, alignment=2)
nota_st = ParagraphStyle("nota", fontName=FI, fontSize=8.5, leading=11, textColor=CINZA)
corpo_st = ParagraphStyle("corpo", fontName=F, fontSize=9.5, leading=12.3, textColor=ESCURO, alignment=TA_JUSTIFY)
bullet_st = ParagraphStyle("bullet", parent=corpo_st, alignment=0)
hab_cat_st = ParagraphStyle("habcat", fontName=FB, fontSize=9.5, leading=12.3, textColor=ESCURO)


def secao(titulo):
    # o título e a linha acompanham o conteúdo seguinte: assim nunca sobra
    # um título de seção sozinho no fim da página
    linha = HRFlowable(width="100%", thickness=0.8, color=LINHA, spaceBefore=2, spaceAfter=6)
    linha.keepWithNext = True
    return [Paragraph(titulo.upper(), secao_st), linha]


def linha_empresa_data(empresa, data):
    t = Table(
        [[Paragraph(empresa, empresa_st), Paragraph(data, data_st)]],
        colWidths=[12.2 * cm, 5.7 * cm],
    )
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def linha_funcao_data(funcao, data):
    t = Table(
        [[Paragraph(funcao, funcao_st), Paragraph(data, data_st)]],
        colWidths=[12.2 * cm, 5.7 * cm],
    )
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def bullets(itens):
    return ListFlowable(
        [ListItem(Paragraph(i, bullet_st), leftIndent=14, value="•") for i in itens],
        bulletType="bullet",
        bulletFontName=F,
        bulletFontSize=9.5,
        bulletColor=DESTAQUE,
        spaceBefore=3,
        spaceAfter=2,
    )


story = []

# ---------------------------------------------------------------- cabeçalho
story.append(Paragraph("Bruno Garcia", nome_st))
story.append(Paragraph("Desenvolvedor RPA | Pleno", cargo_st))
story.append(Paragraph(
    "Curitiba/PR &nbsp;·&nbsp; (41) 99847-6818 &nbsp;·&nbsp; "
    '<a href="mailto:bg5306453@gmail.com" color="#1f5fa8">bg5306453@gmail.com</a>',
    contato_st,
))
story.append(Paragraph(
    '<a href="https://www.linkedin.com/in/bruno-garcia-dev-rpa/" color="#1f5fa8">linkedin.com/in/bruno-garcia-dev-rpa</a> &nbsp;·&nbsp; '
    '<a href="https://github.com/Bruno-Z-Garcia" color="#1f5fa8">github.com/Bruno-Z-Garcia</a> &nbsp;·&nbsp; '
    '<a href="https://bruno-z-garcia.github.io/Curriculo-Bruno-Garcia/" color="#1f5fa8">bruno-z-garcia.github.io/Curriculo-Bruno-Garcia</a>',
    contato_st,
))

# ---------------------------------------------------------------- resumo
story += secao("Resumo Profissional")
story.append(Paragraph(
    "Desenvolvedor RPA com mais de 4 anos de experiência em tecnologia, formado em Gestão da Tecnologia da "
    "Informação (UniCuritiba). Atuo de ponta a ponta e com autonomia: converso com a área de negócio, mapeio o "
    "processo, defino a arquitetura, desenvolvo, implanto e sustento robôs, painéis e integrações em produção. "
    "Especializado em automação de processos com Python, Playwright, Selenium e Flask, com PostgreSQL, Docker "
    "e CI/CD. Experiência em integrações via APIs REST, "
    "automação de documentos, dashboards e IA (APIs OpenAI e Anthropic) em processos logísticos, jurídicos e "
    "de comércio exterior. Conhecimento em cibersegurança e testes de intrusão (pentest), com laboratório "
    "próprio em Kali Linux.",
    corpo_st,
))

# ---------------------------------------------------------------- experiência
story += secao("Experiência Profissional")

story.append(KeepTogether([
    linha_empresa_data("Cargolift Logística — Curitiba/PR", "Set/2026 – Atual"),
    linha_funcao_data("Analista de Desenvolvimento de Sistemas Pleno", ""),
    bullets([
        "No CDI (Centro de Desenvolvimento e Inovação), desenvolvo robôs de automação (RPA) para a operação, o fiscal, a controladoria e o RH, com Python, Playwright e integrações via REST.",
        "Sustentação dos robôs em produção: monitoramento, correções e análise de causa raiz dos casos trazidos pelas áreas.",
        "Orquestrador de automações: projeto e desenvolvo a central própria para cadastrar, agendar, executar e acompanhar os robôs, com logs em tempo real e controle de acesso por perfil.",
        "Painéis web em Flask para as áreas operarem e acompanharem as automações, com dashboards, perfis de acesso e auditoria.",
        "CI/CD, infraestrutura e segurança: build e deploy com Docker, servidores Linux, autenticação em dois fatores e esteira de DevSecOps.",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Plenna Comércio Exterior — Curitiba/PR", "Abr/2026 – Atual"),
    linha_funcao_data("Desenvolvedor RPA | Pleno (autônomo)", ""),
    bullets([
        "Robôs de automação (RPA) com Python, C#, Playwright e Selenium para processos de comércio exterior "
        "e rotinas administrativas, com geração e processamento de documentos.",
        "Sistemas internos, aplicações web e sites, integrações via APIs, deploy e sustentação em produção, "
        "servidores, migração de sistemas e dados e cloud (Microsoft Azure).",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Estalk Advogados — Curitiba/PR", "Jul/2024 – Set/2026"),
    linha_funcao_data("Desenvolvedor RPA | Pleno", "Fev/2026 – Set/2026"),
    bullets([
        "Robôs e aplicações com Python, C#, Power Automate Desktop, Selenium, Playwright e Inteligência "
        "Artificial (API OpenAI), automatizando processos jurídicos e administrativos.",
        "Responsável por todo o ciclo das soluções: requisitos, arquitetura, implantação e manutenção em produção.",
        "Integrações via APIs com sistemas jurídicos (CPJ, XJUS e Preâmbulo) e automação de documentos (PDF e Word).",
        "Aplicações web com Python (Flask), APIs REST e bancos de dados relacionais; dashboards e indicadores (KPIs).",
    ]),
]))
story.append(Spacer(1, 5))
story.append(KeepTogether([
    linha_funcao_data("Desenvolvedor RPA | Júnior", "Jul/2024 – Fev/2026"),
    bullets([
        "Robôs com Python, Selenium e Power Automate: automações web, geração automática de documentos, "
        "tratamento de dados e integração de informações entre plataformas.",
        "Backend com Python (Flask), interfaces web, modelagem de banco de dados MySQL e integrações via APIs.",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Tribunal de Justiça do Estado do Paraná (TJPR) — Curitiba/PR", "Mai/2023 – Jul/2024"),
    linha_funcao_data("Estagiário de TI", ""),
    bullets([
        "Suporte técnico a usuários, manutenção de equipamentos e apoio à infraestrutura (redes, ramais e telefonia).",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("SpaceSet — Curitiba/PR", "Ago/2021 – Set/2022"),
    linha_funcao_data("Analista de TI", ""),
    bullets([
        "Suporte técnico, administração de sistemas corporativos e gerenciamento de infraestrutura de TI.",
    ]),
]))

# ---------------------------------------------------------------- projetos
# o título de projetos não pode ficar sozinho no fim da página:
# se sobrar pouco espaço, a seção inteira começa na página seguinte
story.append(CondPageBreak(3 * cm))
story += secao("Projetos em Destaque")

projetos = [
    ("Orquestrador CDI — Cargolift",
     "Central das automações da empresa em um só lugar: catálogo de robôs, agendamentos, execuções com logs ao "
     "vivo, runners, cofre de credenciais, monitoramento dos servidores e os painéis de cada área, com controle "
     "de acesso por perfil e login Microsoft (Entra ID).",
     "Python · Flask · PostgreSQL · Docker · Microsoft Entra ID"),
    ("Robô e Painel Central de Emissão — Cargolift",
     "Reescrita completa do robô que emite no TMS para operações de e-commerce — gera e valida fretes, rateio, "
     "CT-e, CIOT e MDF-e, sempre pelo manifesto mais atrasado da fila — e do painel da equipe de emissão, com "
     "fila em tempo real, dashboards, perfis de acesso e log de ações.",
     "Python · Playwright · REST · Flask · PostgreSQL · Docker"),
    ("Robô de Extração de Tribunais",
     "Coleta processos nos tribunais brasileiros: baixa os autos, filtra documentos e classifica cada andamento, "
     "gerando JSON para o fluxo jurídico. Arquitetado em pacotes independentes por sistema processual (EPROC, "
     "e-SAJ, PJe e PROJUDI) e integrado à API DataJud do CNJ. Desenvolvido em equipe.",
     "Python · Playwright · API DataJud (CNJ) · RPA"),
    ("Automação de Documentos de Exportação",
     "Robôs para emissão de DU-E, Certificado de Origem e certificação Halal, preenchendo os sistemas a partir "
     "de planilhas de controle e arquivando os documentos emitidos.",
     "Python · Playwright · RPA · Comércio Exterior"),
    ("Gerador Inteligente de Documentos Jurídicos",
     "Sistema que analisa documentos processuais (PDF e DOCX) e gera peças jurídicas automaticamente com IA.",
     "Python · Flask · OpenAI"),
]
for titulo, desc, tech in projetos:
    story.append(KeepTogether([
        Paragraph(titulo, funcao_st),
        Paragraph(desc, bullet_st),
        Paragraph(tech, nota_st),
        Spacer(1, 3),
    ]))

# ---------------------------------------------------------------- habilidades
story += secao("Habilidades Técnicas")

habilidades = [
    ("Automação &amp; RPA", "Playwright, Selenium, Puppeteer, Power Automate Desktop, BotCity, n8n, Web Scraping, orquestração de robôs"),
    ("Linguagens", "Python, C#, SQL, JavaScript, TypeScript, Java, VBA"),
    ("Backend &amp; APIs", "Flask, Django, Node.js, Express, APIs REST, Microsoft Graph, testes com pytest"),
    ("Inteligência Artificial", "Integração com APIs de IA (OpenAI e Anthropic) aplicada a automações e processos corporativos; fundamentos de aprendizado de máquina"),
    ("Bancos de Dados", "PostgreSQL, MySQL, SQL Server, SQLite e MongoDB — modelagem e otimização"),
    ("Dados &amp; Documentos", "Power BI, Excel avançado (VBA), geração de PDF, Word e Excel com Python"),
    ("Desenvolvimento Web", "HTML, CSS, Sass, Bootstrap, React, Angular"),
    ("DevOps &amp; Cloud", "Docker, Linux, Git e GitHub, CI/CD (GitHub Actions e OneDev), deploy de aplicações, Microsoft Azure, AWS (EC2, RDS, S3), NGINX, PM2"),
    ("Cibersegurança", "Pentest com Kali Linux (Nmap, Burp Suite, Metasploit, sqlmap, Hydra, Gobuster, ffuf, Netcat, LinPEAS e Wireshark); DevSecOps e 2FA"),
]
t = Table(
    [[Paragraph(cat, hab_cat_st), Paragraph(desc, bullet_st)] for cat, desc in habilidades],
    colWidths=[4.6 * cm, 13.3 * cm],
)
t.setStyle(TableStyle([
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 1.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
story.append(t)

# ---------------------------------------------------------------- formação
story += secao("Formação Acadêmica")
story.append(KeepTogether([
    linha_empresa_data("Gestão da Tecnologia da Informação — UniCuritiba", "2023 – 2025"),
]))

# ---------------------------------------------------------------- cursos
story += secao("Cursos e Certificações")
cursos_esq = [
    "Git e GitHub Completo — DankiCode (2026)",
    "Banco de Dados — DankiCode (2026)",
    "Automação de Processos (RPA) — DankiCode (2026)",
    "C# — DankiCode (2026)",
    "Node.js — DankiCode (2026)",
    "Inteligência Artificial — DankiCode (2026)",
]
cursos_dir = [
    "DevOps Essential — DankiCode (2026)",
    "Python Completo — DankiCode (2025)",
    "Webmaster Front-End Completo — DankiCode (2025)",
    "React Native — DankiCode (2025)",
    "Microsoft Azure — Microsoft (2022)",
    "Pacote Office 365 — Educavy (2022)",
]
t = Table(
    [[Paragraph(e, bullet_st), Paragraph(d, bullet_st)] for e, d in zip_longest(cursos_esq, cursos_dir, fillvalue="")],
    colWidths=[8.95 * cm, 8.95 * cm],
)
t.setStyle(TableStyle([
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 0.8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 0.8),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
]))
story.append(t)

# ---------------------------------------------------------------- idiomas e voluntariado
story += secao("Idiomas e Atividades Voluntárias")
story.append(Paragraph(
    "<b>Idiomas:</b> Português — nativo &nbsp;·&nbsp; Espanhol — intermediário &nbsp;·&nbsp; "
    "Inglês — intermediário",
    corpo_st,
))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "Escoteiro voluntário há 12 anos — atuação contínua em liderança de equipes, organização de atividades e "
    "formação de jovens; competências aplicadas diretamente na condução de projetos e no trabalho em equipe.",
    corpo_st,
))

# ---------------------------------------------------------------- build
doc = SimpleDocTemplate(
    SAIDA,
    pagesize=A4,
    leftMargin=1.6 * cm,
    rightMargin=1.6 * cm,
    topMargin=1.25 * cm,
    bottomMargin=1.25 * cm,
    title="Currículo — Bruno Garcia",
    author="Bruno Garcia",
    subject="Desenvolvedor RPA",
)
doc.build(story)
print(f"PDF gerado: {SAIDA}")
