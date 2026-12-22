#!/usr/bin/env python3
"""Gera o site da Rosangela Gomes.

Uso:  python3 fonte/build.py
Saída: site/index.html (para a hospedagem) e fonte/artefato.html (versão da prévia no Claude).

Para atualizar dados, mude só as constantes abaixo e rode de novo.
Para trocar uma foto, substitua o arquivo em fonte/fotos/ mantendo o nome.
"""
import base64, html, json, pathlib, re, shutil, urllib.parse

# ===================== DADOS DA PROFISSIONAL =====================
NOME = "Rosangela Gomes"
PRIMEIRO_NOME = "Rosangela"
PROFISSAO = "Hipnoterapeuta e Terapeuta Integrativa"
WHATSAPP = "5516996099100"                       # DDI + DDD + número, só dígitos
TELEFONE_EXIBIDO = "+55 16 99609-9100"
INSTAGRAM = "https://www.instagram.com/rosangelagomesterapias/"
GOOGLE_NEGOCIO = ("https://www.google.com/maps/place/Rosangela+Gomes+%7C+Hipnoterapeuta/@-12.2196832,-51.9451944,7.45z/"
                  "data=!4m14!1m7!3m6!1s0xa60a5922f3150b97:0xe423eb833946cffd!2sRosangela+Gomes+%7C+Hipnoterapeuta"
                  "!8m2!3d-14.4095262!4d-51.3168626!16s%2Fg%2F11_0_0b27d!3m5!1s0xa60a5922f3150b97:0xe423eb833946cffd"
                  "!8m2!3d-14.4095262!4d-51.3168626!16s%2Fg%2F11_0_0b27d")
CIDADE = "Araraquara/SP"
CIDADE_NOME, UF = "Araraquara", "SP"
# Endereço: deixe vazio enquanto não estiver definido. Exemplo:
# RUA = "Av. Exemplo, 2236, Centro"   CEP = "14800-000"
RUA = ""
CEP = ""
ENDERECO = f"{RUA}, {CIDADE}, CEP {CEP}" if RUA else ""
# Endereço final do site (troque depois do primeiro deploy na Vercel ou ao ligar o domínio)
DOMINIO = "https://rosangela-gomes.vercel.app"
OG_V = 1                                           # aumente a cada troca da imagem de compartilhamento
DESCRICAO = ("Rosangela Gomes, hipnoterapeuta e terapeuta integrativa em Araraquara/SP. Hipnose clínica "
             "para ansiedade, vínculos afetivos, insegurança e autoconhecimento. Presencial e online.")
# ================================================================

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = RAIZ / "fonte"
FOTOS = FONTE / "fotos"
SITE = RAIZ / "site"

def foto(nome):
    return "data:image/jpeg;base64," + base64.b64encode((FOTOS / nome).read_bytes()).decode()

def ic(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

I = {
    "hipnose": '<path d="M3 11c3 4 6 5.5 9 5.5s6-1.5 9-5.5"/><path d="M6.5 14.6 5 17M12 16.5V19.5M17.5 14.6 19 17"/>',
    "padroes": '<path d="M2.5 12c1.6-3.6 4.4-3.6 6 0s4.4 3.6 6 0 4.4-3.6 6 0"/><circle cx="5.5" cy="12" r=".6" fill="currentColor"/><circle cx="11.5" cy="12" r=".6" fill="currentColor"/><circle cx="17.5" cy="12" r=".6" fill="currentColor"/>',
    "alinhamento": '<path d="M12 3v18"/><circle cx="12" cy="6.5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="17.5" r="2"/>',
    "apometria": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
    "frequencia": '<path d="M2 12c2-5 4-5 5.5 0s3.5 5 5 0 3.5-5 5 0 2.5 3.5 4.5 1.5"/>',
    "corpo": '<path d="M12 20.5s-7-4.3-7-9.6A4 4 0 0 1 12 8.3a4 4 0 0 1 7 2.6c0 5.3-7 9.6-7 9.6Z"/>',
    "lupa": '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5.5 5.5"/><path d="M8 10.5c.8-1.6 4.2-1.6 5 0"/>',
    "respiro": '<path d="M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7"/>',
    "bussola": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "elos": '<circle cx="9" cy="12" r="5"/><circle cx="15" cy="12" r="5"/>',
}

PILARES = [
    ("hipnose", "Foco e consciência", "Hipnose clínica",
     "Num estado de foco e relaxamento, você continua consciente e no comando. Assim, fica mais fácil acessar memórias e emoções que a conversa sozinha não alcança."),
    ("padroes", "O mapa das repetições", "Padrões emocionais",
     "Observamos as reações que voltam no trabalho, na família e no amor. Reconhecer cada uma ajuda a escolher outra resposta."),
    ("alinhamento", "Pausa para o corpo", "Alinhamento energético",
     "Uma prática integrativa de relaxamento e atenção ao corpo. Muitas pessoas relatam mais leveza e calma depois do encontro."),
    ("apometria", "A pessoa por inteiro", "Apometria",
     "Uma prática integrativa que, segundo a tradição da prática, considera emoções, história e energia juntas. Entra como complemento, nunca como tratamento de saúde."),
    ("frequencia", "Ritmo entre consultas", "Frequenciamento energético",
     "Momentos de relaxamento guiado, com foco na sua intenção para o processo. Na visão da prática, ajudam a sustentar o que foi trabalhado entre as consultas."),
    ("corpo", "Corpo e crenças", "Metafísica da saúde",
     "Um convite a perceber como crenças e emoções aparecem no seu dia a dia e no jeito de cuidar de si. É autoconhecimento, sem relação com diagnóstico de doenças."),
]
OBJETIVOS = [
    ("lupa", "Reconhecer os padrões que se repetem nas suas relações"),
    ("respiro", "Diminuir o peso da ansiedade e da cobrança interna"),
    ("bussola", "Fortalecer a confiança nas suas próprias escolhas"),
    ("elos", "Construir vínculos mais leves, a começar pelo vínculo com você"),
]
TEMAS = [
    ("Ansiedade", "Pensamento sem pausa",
     "Os problemas chegam antes da hora e, à noite, o corpo continua tenso sem motivo aparente."),
    ("Vínculos afetivos", "Amar sem se perder de si",
     "O medo de perder alguém fala mais alto, e você cede até não se reconhecer na relação."),
    ("Insegurança", "Viver pedindo permissão",
     "A comparação não dá trégua, e a opinião dos outros acaba pesando mais que a sua."),
    ("Autoconhecimento", "Olhar para dentro",
     "Vontade de entender as próprias emoções e descobrir o que de fato faz sentido para você."),
]
FAQ = [
    ("Na hipnose eu perco o controle?",
     ["Não. Na hipnose clínica você fica consciente, ouve tudo e pode interromper quando quiser. É um estado natural de foco e relaxamento, bem diferente da hipnose de palco que aparece na TV. Nada é feito sem a sua concordância."]),
    ("O que são as práticas integrativas que você usa?",
     ["São recursos que complementam a hipnose: alinhamento energético, apometria, frequenciamento energético e metafísica da saúde. Na consulta, aparecem como momentos de relaxamento guiado, atenção ao corpo e reflexão.",
      "São práticas de tradição integrativa, sem comprovação científica, e não tratam doenças. Uso cada uma só quando faz sentido para você e com o seu consentimento."]),
    ("A hipnose é reconhecida?",
     ["Os conselhos federais de Medicina, Psicologia e Odontologia aceitam a hipnose como recurso auxiliar, cada um para os profissionais da sua área. Desde 2018, a hipnoterapia também faz parte das Práticas Integrativas e Complementares do SUS (Portaria 702/2018).",
      "Eu sou hipnoterapeuta e terapeuta integrativa. Não sou psicóloga nem médica, não faço diagnósticos e trabalho de forma complementar a esses profissionais."]),
    ("Posso fazer todo o processo online?",
     ["Pode. As consultas online seguem o mesmo cuidado das presenciais. Você só precisa de um lugar tranquilo, internet estável e fones de ouvido."]),
    ("E se o meu caso não estiver entre os temas do site?",
     ["Escreva contando um pouco do que está vivendo. Se eu puder ajudar, combinamos a avaliação. Se outro caminho fizer mais sentido para você, eu indico."]),
    ("Quantas consultas vou precisar?",
     ["Não existe um número fixo. Na avaliação, conversamos sobre o seu momento, e o plano é revisto ao longo do processo.",
      "A hipnoterapia é complementar e não substitui acompanhamento médico, psiquiátrico ou psicológico. Se você usa medicação, não interrompa nem mude a dose sem orientação de quem a receitou."]),
]

e = html.escape

def pilares():
    out = []
    for i, (k, nome, tec, txt) in enumerate(PILARES):
        out.append(f'<article class="cartao rv" data-rv style="--d:{(i % 3) * .07:.2f}s;--r:{35 + i * 50}deg">'
                   f'<span class="anel">{ic(I[k])}</span><h3>{e(nome)}</h3><span class="etiqueta">{e(tec)}</span><p>{e(txt)}</p></article>')
    return "\n      ".join(out)

def objetivos():
    return "\n      ".join(f'<div class="obj rv" data-rv style="--d:{i * .07:.2f}s;--r:{40 + i * 70}deg"><span class="anel">{ic(I[k])}</span><p>{e(t)}</p></div>'
                           for i, (k, t) in enumerate(OBJETIVOS))

def temas():
    return "\n      ".join(f'<article class="cartao rv" data-rv style="--d:{i * .07:.2f}s"><span class="etiqueta">{e(tag)}</span><h3>{e(t)}</h3><p>{e(txt)}</p></article>'
                           for i, (tag, t, txt) in enumerate(TEMAS))

def faq():
    return "\n        ".join(f'<details class="rv" data-rv><summary>{e(q)}<span class="mais" aria-hidden="true"></span></summary><div class="resp">{"".join(f"<p>{e(p)}</p>" for p in r)}</div></details>'
                             for q, r in FAQ)

def endereco_html():
    if RUA:
        mapa = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{RUA}, {CIDADE}, {CEP}")
        return (f'<p>{e(RUA)}<br>{e(CIDADE)}, CEP&nbsp;{e(CEP)}</p>'
                f'<a class="mapa" href="{mapa}" target="_blank" rel="noopener">Ver no mapa<svg width="20" height="20" aria-hidden="true"><use href="#i-seta"/></svg></a>')
    return f'<p>{e(CIDADE)}<br>Endereço informado no agendamento.</p>'

def jsonld():
    d = {
        "@context": "https://schema.org", "@type": "ProfessionalService",
        "name": f"{NOME} | {PROFISSAO}", "description": DESCRICAO,
        "url": DOMINIO + "/", "image": f"{DOMINIO}/og-image.jpg?v={OG_V}",
        "telephone": "+" + WHATSAPP, "sameAs": [INSTAGRAM, GOOGLE_NEGOCIO],
        "address": {"@type": "PostalAddress", "addressLocality": CIDADE_NOME, "addressRegion": UF, "addressCountry": "BR"},
        "areaServed": [CIDADE_NOME, "Brasil (online)"],
        "founder": {"@type": "Person", "name": NOME, "jobTitle": PROFISSAO},
    }
    if RUA:
        d["address"]["streetAddress"] = RUA
        d["address"]["postalCode"] = CEP
    return json.dumps(d, ensure_ascii=False)

def main():
    t = (FONTE / "template.html").read_text(encoding="utf-8")
    wa = f"https://wa.me/{WHATSAPP}?text=" + urllib.parse.quote(f"Olá, {PRIMEIRO_NOME}! Vim pelo site e gostaria de agendar uma consulta de avaliação.")
    wa_d = f"https://wa.me/{WHATSAPP}?text=" + urllib.parse.quote(f"Olá, {PRIMEIRO_NOME}! Vim pelo site e tenho uma dúvida antes de agendar.")
    trocas = {
        "PILARES": pilares(), "OBJETIVOS": objetivos(), "TEMAS": temas(), "FAQ": faq(),
        "ENDERECO_HTML": endereco_html(),
        "ENDERECO_RODAPE": e(f"{RUA}, {CIDADE}, CEP {CEP}." if RUA else f"{CIDADE}."),
        "JSONLD": jsonld(),
        "FOTO_HERO": foto("hero.jpg"), "FOTO_SOBRE": foto("sobre.jpg"),
        "FOTO_SALA": foto("sala.jpg"), "FOTO_RECEPCAO": foto("recepcao.jpg"),
        "WA_LINK": e(wa), "WA_DUVIDA_LINK": e(wa_d),
        "NOME": e(NOME), "PRIMEIRO_NOME": e(PRIMEIRO_NOME), "PROFISSAO": e(PROFISSAO),
        "WHATSAPP": WHATSAPP, "INSTAGRAM": e(INSTAGRAM), "GOOGLE_NEGOCIO": e(GOOGLE_NEGOCIO),
        "CIDADE": e(CIDADE), "DOMINIO": DOMINIO, "OG_V": str(OG_V), "DESCRICAO": e(DESCRICAO),
    }
    for k, v in trocas.items():
        t = t.replace("{{" + k + "}}", v)
    busca = ('<meta name="claude:search" content="Site de uma página de uma hipnoterapeuta e terapeuta integrativa, '
             'com seções sobre o método, temas atendidos, consultório, biografia e perguntas frequentes. '
             'Topo em vinho com foto e um fio pontilhado dourado, botões para agendar pelo WhatsApp. '
             'Parece um site institucional de terapeuta ou landing page de consultório.">')
    artefato = t.replace("{{CLAUDE_SEARCH}}", busca)
    site = t.replace("{{CLAUDE_SEARCH}}\n", "").replace("{{CLAUDE_SEARCH}}", "")
    resto = re.findall(r"\{\{[A-Z_]+\}\}", site)
    assert not resto, f"Marcadores sem valor: {resto}"
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(site, encoding="utf-8")
    (FONTE / "artefato.html").write_text(artefato, encoding="utf-8")
    for f in ("og-image.jpg", "favicon-32.png", "apple-touch-icon.png"):
        if (FONTE / "gerados" / f).exists():
            shutil.copy(FONTE / "gerados" / f, SITE / f)
    print("ok:", SITE / "index.html", round(len(site.encode()) / 1024), "KB")

if __name__ == "__main__":
    main()
