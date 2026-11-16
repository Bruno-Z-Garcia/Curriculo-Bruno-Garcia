# -*- coding: utf-8 -*-
"""Gera assets/Bruno_Garcia_Resume_EN.pdf (versão em inglês do currículo).

Uso: python gerar_curriculo_en.py
Versão em português: gerar_curriculo.py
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

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "Bruno_Garcia_Resume_EN.pdf")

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
story.append(Paragraph("RPA Developer | Mid-level", cargo_st))
story.append(Paragraph(
    "Curitiba, Brazil &nbsp;·&nbsp; +55 (41) 99847-6818 &nbsp;·&nbsp; "
    '<a href="mailto:bg5306453@gmail.com" color="#1f5fa8">bg5306453@gmail.com</a>',
    contato_st,
))
story.append(Paragraph(
    '<a href="https://www.linkedin.com/in/bruno-garcia-dev-rpa/" color="#1f5fa8">linkedin.com/in/bruno-garcia-dev-rpa</a> &nbsp;·&nbsp; '
    '<a href="https://github.com/Bruno-Z-Garcia" color="#1f5fa8">github.com/Bruno-Z-Garcia</a> &nbsp;·&nbsp; '
    '<a href="https://bruno-z-garcia.github.io/Curriculo-Bruno-Garcia/index-en.html" color="#1f5fa8">bruno-z-garcia.github.io/Curriculo-Bruno-Garcia</a>',
    contato_st,
))

# ---------------------------------------------------------------- resumo
story += secao("Professional Summary")
story.append(Paragraph(
    "RPA Developer with over 4 years of experience in technology and a degree in Information Technology "
    "Management (UniCuritiba). I work end to end and with autonomy: I talk to the business area, map the "
    "process, define the architecture, build, deploy and support bots, web panels and integrations in "
    "production. Specialized in process automation with Python, Playwright, Selenium and Flask, with "
    "PostgreSQL, Docker and CI/CD. Experienced in REST API integrations, "
    "document automation, dashboards and AI (OpenAI and Anthropic APIs) for logistics, legal and foreign "
    "trade processes. Knowledge of cybersecurity and penetration testing, with my own Kali Linux lab.",
    corpo_st,
))

# ---------------------------------------------------------------- experiência
story += secao("Professional Experience")

story.append(KeepTogether([
    linha_empresa_data("Cargolift Logística — Curitiba, Brazil", "Sep/2026 – Present"),
    linha_funcao_data("Systems Development Analyst | Mid-level", ""),
    bullets([
        "At the CDI (Development and Innovation Center), I build automation bots (RPA) for operations, tax, controllership and HR, with Python, Playwright and REST integrations.",
        "Production support of the bots: monitoring, fixes and root cause analysis of the cases raised by the departments.",
        "Automation orchestrator: I design and build the in-house hub to register, schedule, run and monitor the bots, with real-time logs and role-based access control.",
        "Web panels in Flask for the departments to operate and track the automations, with dashboards, access profiles and auditing.",
        "CI/CD, infrastructure and security: build and deployment with Docker, Linux servers, two-factor authentication and a DevSecOps pipeline.",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Plenna Comércio Exterior — Curitiba, Brazil", "Apr/2026 – Present"),
    linha_funcao_data("RPA Developer | Mid-level (freelance)", ""),
    bullets([
        "Automation bots (RPA) with Python, C#, Playwright and Selenium for foreign trade processes and "
        "administrative routines, with document generation and processing.",
        "Internal systems, web applications and websites, API integrations, deployment and production support, "
        "servers, system and data migration and cloud (Microsoft Azure).",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Estalk Advogados (law firm) — Curitiba, Brazil", "Jul/2024 – Sep/2026"),
    linha_funcao_data("RPA Developer | Mid-level", "Feb/2026 – Sep/2026"),
    bullets([
        "Bots and applications with Python, C#, Power Automate Desktop, Selenium, Playwright and Artificial "
        "Intelligence (OpenAI API), automating legal and administrative processes.",
        "Responsible for the entire solution lifecycle: requirements, architecture, deployment and maintenance.",
        "API integrations with legal systems (CPJ, XJUS and Preâmbulo) and document automation (PDF and Word).",
        "Web applications with Python (Flask), REST APIs and relational databases; dashboards and indicators (KPIs).",
    ]),
]))
story.append(Spacer(1, 5))
story.append(KeepTogether([
    linha_funcao_data("RPA Developer | Junior", "Jul/2024 – Feb/2026"),
    bullets([
        "Bots with Python, Selenium and Power Automate: web automations, automatic document generation, "
        "data processing and information integration across platforms.",
        "Backend with Python (Flask), web interfaces, MySQL database modeling and API integrations.",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("Court of Justice of the State of Paraná (TJPR) — Curitiba, Brazil", "May/2023 – Jul/2024"),
    linha_funcao_data("IT Intern", ""),
    bullets([
        "Technical support for users, equipment maintenance and infrastructure support (networks and telephony).",
    ]),
]))
story.append(Spacer(1, 8))

story.append(KeepTogether([
    linha_empresa_data("SpaceSet — Curitiba, Brazil", "Aug/2021 – Sep/2022"),
    linha_funcao_data("IT Analyst", ""),
    bullets([
        "Technical support, administration of corporate systems and IT infrastructure management.",
    ]),
]))

# ---------------------------------------------------------------- projetos
# o título de projetos não pode ficar sozinho no fim da página:
# se sobrar pouco espaço, a seção inteira começa na página seguinte
story.append(CondPageBreak(3 * cm))
story += secao("Featured Projects")

projetos = [
    ("CDI Orchestrator — Cargolift",
     "The company's automation hub in one place: bot catalog, schedules, runs with live logs, runners, "
     "credential vault, server monitoring and each department's panels, with role-based access control and "
     "Microsoft sign-in (Entra ID).",
     "Python · Flask · PostgreSQL · Docker · Microsoft Entra ID"),
    ("Issuance Bot and Central Issuance Panel — Cargolift",
     "Full rewrite of the bot that issues documents in the TMS for e-commerce operations — it generates and "
     "validates freight, apportionment, CT-e, CIOT and MDF-e, always from the most overdue manifest in the "
     "queue — and of the issuance team's panel, with a real-time queue, dashboards, access profiles and action log.",
     "Python · Playwright · REST · Flask · PostgreSQL · Docker"),
    ("Court Data Extraction Bot",
     "Collects case files across Brazilian courts: downloads the records, filters documents and classifies every "
     "procedural update, producing structured JSON for the legal workflow. Architected as independent packages "
     "per court system (EPROC, e-SAJ, PJe and PROJUDI) and integrated with the CNJ DataJud API. Built as a team.",
     "Python · Playwright · DataJud API (CNJ) · RPA"),
    ("Export Documentation Automation",
     "Bots for issuing DU-E (Brazilian Single Export Declaration), Certificates of Origin and Halal "
     "certification, filling the systems from tracking spreadsheets and filing the issued documents.",
     "Python · Playwright · RPA · Foreign Trade"),
    ("Smart Legal Document Generator",
     "System that analyzes case files (PDF and DOCX) and automatically drafts legal documents with AI.",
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
story += secao("Technical Skills")

habilidades = [
    ("Automation &amp; RPA", "Playwright, Selenium, Puppeteer, Power Automate Desktop, BotCity, n8n, Web Scraping, bot orchestration"),
    ("Languages", "Python, C#, SQL, JavaScript, TypeScript, Java, VBA"),
    ("Backend &amp; APIs", "Flask, Django, Node.js, Express, REST APIs, Microsoft Graph, testing with pytest"),
    ("Artificial Intelligence", "Integration with AI APIs (OpenAI and Anthropic) applied to automations and business processes; machine learning fundamentals"),
    ("Databases", "PostgreSQL, MySQL, SQL Server, SQLite and MongoDB — modeling and optimization"),
    ("Data &amp; Documents", "Power BI, advanced Excel (VBA), PDF, Word and Excel generation with Python"),
    ("Web Development", "HTML, CSS, Sass, Bootstrap, React, Angular"),
    ("DevOps &amp; Cloud", "Docker, Linux, Git and GitHub, CI/CD (GitHub Actions and OneDev), application deployment, Microsoft Azure, AWS (EC2, RDS, S3), NGINX, PM2"),
    ("Cybersecurity", "Pentesting with Kali Linux (Nmap, Burp Suite, Metasploit, sqlmap, Hydra, Gobuster, ffuf, Netcat, LinPEAS and Wireshark); DevSecOps and 2FA"),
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
story += secao("Education")
story.append(KeepTogether([
    linha_empresa_data("Information Technology Management — UniCuritiba", "2023 – 2025"),
]))

# ---------------------------------------------------------------- cursos
story += secao("Courses & Certifications")
cursos_esq = [
    "Complete Git and GitHub — DankiCode (2026)",
    "Databases — DankiCode (2026)",
    "Robotic Process Automation (RPA) — DankiCode (2026)",
    "C# — DankiCode (2026)",
    "Node.js — DankiCode (2026)",
    "Artificial Intelligence — DankiCode (2026)",
]
cursos_dir = [
    "DevOps Essential — DankiCode (2026)",
    "Complete Python — DankiCode (2025)",
    "Complete Front-End Webmaster — DankiCode (2025)",
    "React Native — DankiCode (2025)",
    "Microsoft Azure — Microsoft (2022)",
    "Office 365 Suite — Educavy (2022)",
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
story += secao("Languages & Volunteer Work")
story.append(Paragraph(
    "<b>Languages:</b> Portuguese — native &nbsp;·&nbsp; Spanish — intermediate &nbsp;·&nbsp; "
    "English — intermediate",
    corpo_st,
))
story.append(Spacer(1, 3))
story.append(Paragraph(
    "Volunteer scout for 12 years — ongoing work in team leadership, activity organization and youth "
    "development; skills applied directly to project management and teamwork.",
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
    title="Resume — Bruno Garcia",
    author="Bruno Garcia",
    subject="RPA Developer",
)
doc.build(story)
print(f"PDF gerado: {SAIDA}")
