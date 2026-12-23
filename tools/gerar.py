"""Gera o site e o currículo (português e inglês) a partir dos textos abaixo.

    python3 tools/gerar.py          páginas
    python3 tools/gerar.py --pdf    páginas e PDFs (precisa de: pip install playwright && playwright install chromium)

Para mudar qualquer texto, edite este arquivo e rode de novo. Não edite os .html à mão.
"""
import sys
from html import escape as e
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONE, MAIL = "(11) 95131-3187", "hugokaua832@gmail.com"
WA, LI, GH = "https://wa.me/5511951313187", "https://www.linkedin.com/in/hugokalves/", "https://github.com/HugoKaua"
DEMO, CLIMA = "https://hugokaua.github.io/NetMonitor/", "https://hugokaua.github.io/weather-app/"

PT = dict(
    lang="pt-BR", outro=("English", "/en/"), casa="/", cv="/curriculo/", pdf="/curriculo/Hugo-Kaua-Alves-Curriculo.pdf",
    titulo="Hugo Kauã Alves | Analista de Suporte N2",
    descricao="Analista de Suporte N2 em Guarulhos, SP. Active Directory, redes e automação com Python e PowerShell. Procuro vaga remota.",
    menu=[("Experiência", "experiencia"), ("Projetos", "projetos"), ("Formação", "formacao"), ("Contato", "contato")],
    cargo="Analista de Suporte N2", resumo="Atendo chamados de segundo nível, cuido de acessos e rede e escrevo scripts em Python e PowerShell para o que se repete. Hoje trabalho na operação do Mercado Livre.",
    busca="Procuro vaga remota em suporte N2 ou sustentação de sistemas. Guarulhos, SP.",
    baixar="Baixar currículo em PDF", whats="Chamar no WhatsApp", foto="Foto de Hugo Kauã Alves",
    painel="Onde uso cada ferramenta", painel_txt="Separado pelo que já fiz no trabalho, pelo que está nos meus projetos e pelo que ainda estou aprendendo.",
    regua=[("usa", "No trabalho", ["Active Directory", "Políticas de grupo (GPO)", "VPN", "Redes LAN/WAN", "Jira", "GLPI", "Grafana", "MDM", "Python", "PowerShell", "SNMP", "Java"]),
           ("fez", "Nos projetos", ["FastAPI", "React", "TypeScript", "SQLite", "Docker", "GitHub Actions", "JUnit"]),
           ("vem", "Estudando", ["SQL: SELECT hoje, JOIN em seguida", "Azure (AZ-900)", "Redes Cisco (CCNA)", "AWS"])],
    exp="Experiência",
    empregos=[("2025 – atual", "Suporte Técnico de TI", "Mercado Livre, contratado pela Randstad", ["Atendimento presencial e remoto, com diagnóstico de hardware e software", "Script em Python com SNMP que monitora as impressoras da rede", "Script em PowerShell que clona pen drives de instalação em massa", "Configuração de VPN corporativa e monitoramento de rede", "Chamados no Jira e ativos no GLPI/CMDB"]),
              ("01/2025 – 07/2025", "Analista de Suporte Técnico de TI", "VirtualTEC", ["Atendimento técnico N2, com chamados no Jira e no GLPI", "Active Directory: usuários, grupos e políticas de segurança", "Monitoramento com Grafana e gestão de dispositivos móveis (MDM)", "Configuração de VPN, impressoras e redes LAN/WAN"]),
              ("06/2023 – 01/2024", "Estágio em TI e desenvolvimento Java", "MegaLabel", ["Programação em Java e manutenção do sistema principal da empresa", "Implantação do GLPI para controlar chamados e ativos", "Gestão de permissões de acesso dos usuários"])],
    proj="Projetos",
    net=("NetMonitor", "Mostra em tempo real quais equipamentos da rede estão no ar. Testa roteadores, switches, servidores e impressoras por ping, TCP e SNMP, registra cada queda e avisa por webhook.", "Python, FastAPI, React, TypeScript, WebSocket e Docker", "Abrir demonstração", "Painel do NetMonitor com o estado de cada equipamento"),
    codigo="Ver código",
    outros=[("NetSweep", "Varre uma faixa de IPs, acha os equipamentos ligados, testa portas e gera um relatório em CSV ou HTML.", "Python, sockets e SNMP", "NetSweep", None),
            ("InvenTrack", "Controla o inventário de equipamentos de TI pelo terminal, com busca, resumo e exportação.", "Java, Maven e JUnit", "Inventrack", None),
            ("Clima Agora", "Previsão do tempo por cidade, consumindo uma API pública. O fundo muda com o clima.", "JavaScript e API REST", "weather-app", CLIMA)],
    form="Formação e idiomas", grad=("Análise e Desenvolvimento de Sistemas", "Centro Universitário ENIAC, 2023 – 2026. Concluído."),
    idiomas_t="Idiomas", idiomas=[("Português", "nativo"), ("Inglês", "intermediário, cursando na Wizard"), ("Espanhol", "básico")],
    cursos_t="Cursos", cursos=[("Preparatório CCNA 200-301", "Udemy"), ("Preparatório AZ-900 Azure Fundamentals", "Microsoft"), ("AWS na Prática", "Amazon Web Services"), ("DevOps Fundamentals", "DIO"), ("Python 3, do básico ao avançado", "Udemy"), ("Java, do zero ao avançado", "Udemy"), ("Front-end: HTML, CSS, JavaScript e React", "Udemy")],
    fim="Vamos conversar", fim_txt="Respondo por WhatsApp ou e-mail.",
    cv_nome="Currículo", voltar="Voltar ao site", local="Guarulhos, SP",
    cv_resumo="Analista de suporte N2 com experiência em Active Directory, redes, VPN e gestão de chamados em Jira e GLPI. Automatizo rotinas de infraestrutura com Python e PowerShell. Formado em Análise e Desenvolvimento de Sistemas. Procuro vaga remota em suporte N2 ou sustentação de sistemas.",
    conhec="Conhecimentos", grupos=[("Suporte e infraestrutura", "Active Directory, GPO, VPN, redes LAN/WAN, SNMP, MDM, impressoras, hardware"), ("Chamados e monitoramento", "Jira, GLPI/CMDB, Grafana"), ("Automação e programação", "Python, PowerShell, Java"), ("Banco de dados", "SQL básico (SELECT), estudando JOIN")],
)
EN = dict(
    lang="en", outro=("Português", "/"), casa="/en/", cv="/en/resume/", pdf="/en/resume/Hugo-Kaua-Alves-Resume.pdf",
    titulo="Hugo Kauã Alves | Tier 2 Support Analyst",
    descricao="Tier 2 Support Analyst in Guarulhos, Brazil. Active Directory, networking and automation with Python and PowerShell. Looking for a remote role.",
    menu=[("Experience", "experiencia"), ("Projects", "projetos"), ("Education", "formacao"), ("Contact", "contato")],
    cargo="Tier 2 Support Analyst", resumo="I handle second-level tickets, manage access and networks, and write Python and PowerShell scripts for the tasks that keep coming back. I currently support Mercado Livre's operation.",
    busca="Looking for a remote role in tier 2 or application support. Based in Guarulhos, Brazil.",
    baixar="Download résumé (PDF)", whats="Message me on WhatsApp", foto="Photo of Hugo Kauã Alves",
    painel="Where I use each tool", painel_txt="Split by what I have done at work, what is in my projects and what I am still learning.",
    regua=[("usa", "At work", ["Active Directory", "Group Policy (GPO)", "VPN", "LAN/WAN networks", "Jira", "GLPI", "Grafana", "MDM", "Python", "PowerShell", "SNMP", "Java"]),
           ("fez", "In projects", ["FastAPI", "React", "TypeScript", "SQLite", "Docker", "GitHub Actions", "JUnit"]),
           ("vem", "Learning", ["SQL: SELECT today, JOIN next", "Azure (AZ-900)", "Cisco networking (CCNA)", "AWS"])],
    exp="Experience",
    empregos=[("2025 – present", "IT Technical Support", "Mercado Livre, contracted through Randstad", ["On-site and remote support, diagnosing hardware and software", "Python script that monitors network printers over SNMP", "PowerShell script that clones bootable USB drives in bulk", "Corporate VPN setup and network monitoring", "Tickets in Jira and assets in GLPI/CMDB"]),
              ("01/2025 – 07/2025", "IT Technical Support Analyst", "VirtualTEC", ["Tier 2 support, with tickets in Jira and GLPI", "Active Directory: users, groups and security policies", "Monitoring with Grafana and mobile device management (MDM)", "Setup of VPN, printers and LAN/WAN networks"]),
              ("06/2023 – 01/2024", "IT and Java Development Intern", "MegaLabel", ["Java programming and maintenance of the company's main system", "Rolled out GLPI to track tickets and assets", "Managed user access permissions"])],
    proj="Projects",
    net=("NetMonitor", "Shows in real time which network devices are up. It checks routers, switches, servers and printers over ping, TCP and SNMP, records every outage and sends webhook alerts.", "Python, FastAPI, React, TypeScript, WebSocket and Docker", "Open live demo", "NetMonitor dashboard showing the state of each device"),
    codigo="View code",
    outros=[("NetSweep", "Scans an IP range, finds live devices, tests ports and writes a CSV or HTML report.", "Python, sockets and SNMP", "NetSweep", None),
            ("InvenTrack", "Tracks IT equipment from the terminal, with search, summary and export.", "Java, Maven and JUnit", "Inventrack", None),
            ("Clima Agora", "Weather forecast by city, using a public API. The background follows the weather.", "JavaScript and REST API", "weather-app", CLIMA)],
    form="Education and languages", grad=("Systems Analysis and Development (technology degree)", "Centro Universitário ENIAC, 2023 – 2026. Completed."),
    idiomas_t="Languages", idiomas=[("Portuguese", "native"), ("English", "intermediate, currently studying at Wizard"), ("Spanish", "basic")],
    cursos_t="Courses", cursos=[("CCNA 200-301 preparation", "Udemy"), ("AZ-900 Azure Fundamentals preparation", "Microsoft"), ("AWS in Practice", "Amazon Web Services"), ("DevOps Fundamentals", "DIO"), ("Python 3, beginner to advanced", "Udemy"), ("Java, beginner to advanced", "Udemy"), ("Front-end: HTML, CSS, JavaScript and React", "Udemy")],
    fim="Get in touch", fim_txt="I reply on WhatsApp or by email.",
    cv_nome="Résumé", voltar="Back to the site", local="Guarulhos, São Paulo, Brazil",
    cv_resumo="Tier 2 support analyst experienced with Active Directory, networking, VPN and ticket management in Jira and GLPI. I automate infrastructure routines with Python and PowerShell. Degree in Systems Analysis and Development. Looking for a remote role in tier 2 or application support.",
    conhec="Skills", grupos=[("Support and infrastructure", "Active Directory, GPO, VPN, LAN/WAN networks, SNMP, MDM, printers, hardware"), ("Tickets and monitoring", "Jira, GLPI/CMDB, Grafana"), ("Automation and programming", "Python, PowerShell, Java"), ("Databases", "Basic SQL (SELECT), studying JOIN")],
)
li = lambda itens: "".join(f"<li>{e(i)}</li>" for i in itens)


def cabeca(t, titulo, css, url):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(t['descricao'])}">
<meta property="og:title" content="{e(t['titulo'])}">
<meta property="og:description" content="{e(t['descricao'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://hugokaua.github.io{url}">
<meta property="og:image" content="https://hugokaua.github.io/media/hugo.jpg">
<link rel="icon" href="/media/icone.svg" type="image/svg+xml">
<link rel="stylesheet" href="/{css}">
</head>
"""


def site(t):
    n = t["net"]
    reguas = "\n".join(f'<div class="regua"><h3>{e(nome)}</h3><ul class="portas {c}">{li(itens)}</ul></div>' for c, nome, itens in t["regua"])
    empregos = "\n".join(f'<article class="emprego"><div class="quando">{e(q)}</div><div><h3>{e(c)}</h3><p class="onde">{e(o)}</p><ul class="feitos">{li(f)}</ul></div></article>' for q, c, o, f in t["empregos"])
    outros = "\n".join(f'<article><h3>{e(a)}</h3><p>{e(b)}</p><p class="com">{e(c)}</p><div class="elos">' + (f'<a href="{demo}">{e(n[3])}</a>' if demo else "") + f'<a href="{GH}/{repo}">{e(t["codigo"])}</a></div></article>' for a, b, c, repo, demo in t["outros"])
    pares = lambda ls: "".join(f"<li>{e(a)} <span>({e(b)})</span></li>" for a, b in ls)
    menu = "".join(f'<a href="#{i}">{e(m)}</a>' for m, i in t["menu"])
    return cabeca(t, t["titulo"], "estilo.css", t["casa"]) + f"""<body>
<header class="faixa topo"><b>Hugo Kauã Alves</b>{menu}<a href="{t['outro'][1]}" lang="{'en' if t is PT else 'pt-BR'}">{t['outro'][0]}</a></header>
<main class="faixa">
<div class="abre">
<div>
<h1>Hugo Kauã Alves</h1>
<p class="cargo">{e(t['cargo'])}</p>
<p>{e(t['resumo'])}</p>
<p class="busca">{e(t['busca'])}</p>
<div class="botoes"><a class="botao forte" href="{t['pdf']}">{e(t['baixar'])}</a><a class="botao" href="{WA}">{e(t['whats'])}</a><a class="botao" href="{LI}">LinkedIn</a></div>
</div>
<img src="/media/hugo.jpg" width="232" height="232" alt="{e(t['foto'])}">
</div>
<div class="painel"><h2>{e(t['painel'])}</h2><p>{e(t['painel_txt'])}</p>
{reguas}
</div>
<section id="experiencia"><h2>{e(t['exp'])}</h2>
{empregos}
</section>
<section id="projetos"><h2>{e(t['proj'])}</h2>
<article class="destaque"><img src="/media/netmonitor.jpg" width="1280" height="824" alt="{e(n[4])}"><div><h3>{n[0]}</h3><p>{e(n[1])}</p><p class="com">{e(n[2])}</p><div class="elos"><a href="{DEMO}">{e(n[3])}</a><a href="{GH}/NetMonitor">{e(t['codigo'])}</a></div></div></article>
<div class="par">
{outros}
</div>
</section>
<section id="formacao"><h2>{e(t['form'])}</h2>
<div class="estudo"><div><h3>{e(t['grad'][0])}</h3><p>{e(t['grad'][1])}</p><h3 style="margin-top:28px">{e(t['idiomas_t'])}</h3><ul>{pares(t['idiomas'])}</ul></div><div><h3>{e(t['cursos_t'])}</h3><ul>{pares(t['cursos'])}</ul></div></div>
</section>
</main>
<footer class="fim" id="contato"><div class="faixa"><h2>{e(t['fim'])}</h2><p>{e(t['fim_txt'])}</p><div class="contatos"><a href="{WA}">{FONE}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="{t['cv']}">{e(t['cv_nome'])}</a></div></div></footer>
</body>
</html>
"""


def curriculo(t):
    empregos = "\n".join(f"<h3>{e(c)}, {e(o)} <span>{e(q)}</span></h3><ul>{li(f)}</ul>" for q, c, o, f in t["empregos"])
    n, ns = t["net"], t["outros"]
    return cabeca(t, f"Hugo Kauã Alves Cunha | {t['cv_nome']}", "curriculo.css", t["cv"]) + f"""<body>
<nav><a href="{t['casa']}">{e(t['voltar'])}</a><a href="{t['pdf']}">{e(t['baixar'])}</a></nav>
<main>
<h1>Hugo Kauã Alves Cunha</h1>
<p>{e(t['cargo'])}</p>
<p>{e(t['local'])} | {FONE} | <a href="mailto:{MAIL}">{MAIL}</a><br><a href="{LI}">linkedin.com/in/hugokalves</a> | <a href="{GH}">github.com/HugoKaua</a> | <a href="https://hugokaua.github.io{t['casa']}">hugokaua.github.io</a></p>
<p style="margin-top:7pt">{e(t['cv_resumo'])}</p>
<h2>{e(t['conhec'])}</h2>
{"".join(f"<p><b>{e(a)}:</b> {e(b)}</p>" for a, b in t['grupos'])}
<h2>{e(t['exp'])}</h2>
{empregos}
<h2>{e(t['proj'])}</h2>
<p><b><a href="{DEMO}">{n[0]}</a>:</b> {e(n[1])} {e(n[2])}.</p>
<p><b><a href="{GH}/NetSweep">NetSweep</a>:</b> {e(ns[0][1])} {e(ns[0][2])}.</p>
<h2>{e(t['form'])}</h2>
<p><b>{e(t['grad'][0])}</b>, {e(t['grad'][1])}</p>
<p><b>{e(t['cursos_t'])}:</b> {e("; ".join(a for a, _ in t['cursos'][:5]))}.</p>
<p><b>{e(t['idiomas_t'])}:</b> {e("; ".join(f"{a} ({b})" for a, b in t['idiomas']))}.</p>
</main>
</body>
</html>
"""


for t in (PT, EN):
    for pasta, html in ((t["casa"], site(t)), (t["cv"], curriculo(t))):
        d = RAIZ / pasta.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(html, encoding="utf-8")

if "--pdf" in sys.argv:
    import functools, http.server, threading
    from playwright.sync_api import sync_playwright

    class Quieto(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quieto, directory=str(RAIZ)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        g = p.chromium.launch().new_page()
        for t in (PT, EN):
            g.goto(f"http://127.0.0.1:{srv.server_port}{t['cv']}", wait_until="networkidle")
            g.pdf(path=str(RAIZ / t["pdf"].strip("/")), prefer_css_page_size=True, print_background=True)
    srv.shutdown()
