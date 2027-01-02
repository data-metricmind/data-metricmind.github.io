#!/usr/bin/env python3
"""Génère les pages du site metricmind.fr à partir des fragments de _src/.
Usage : python3 _src/build.py  (depuis la racine du repo)
Le dossier _src/ est ignoré par GitHub Pages (préfixe _)."""
import os, sys, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
S = lambda n: open(os.path.join(SRC, 'sections', n + '.html'), encoding='utf-8').read()
R = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()

SITE = 'https://metricmind.fr'
TRACKING = R('head_tracking.html')
LOGO = R('nav_logo.html')

JSONLD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "ProfessionalService", "@id": "https://metricmind.fr/#org", "name": "Metricmind", "url": "https://metricmind.fr/", "logo": "https://metricmind.fr/icon-512.png", "email": "contact@metricmind.fr", "image": "https://metricmind.fr/og-image.png", "sameAs": ["https://www.linkedin.com/in/malick-ba-a3a88337/"], "description": "Metricmind aide les entreprises à mesurer correctement leurs conversions : diagnostic offert, audit mesure & conversions, formation analytics et Looker Studio, accompagnement data.", "areaServed": {"@type": "Country", "name": "France"}, "address": {"@type": "PostalAddress", "addressLocality": "Bois-Colombes", "postalCode": "92270", "addressCountry": "FR"}, "founder": {"@id": "https://metricmind.fr/a-propos#malick"}, "knowsAbout": ["Google Analytics 4", "Google Tag Manager", "Tracking server-side", "Addingwell", "Shopify", "Consent Mode v2", "Mesure des conversions", "Looker Studio", "Adobe Analytics", "Piano Analytics", "Piwik PRO", "Matomo", "Commanders Act", "BigQuery", "CRO", "A/B testing", "Automatisation marketing", "Claude"], "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Offres Metricmind", "itemListElement": [{"@type": "Offer", "name": "Diagnostic offert", "price": "0", "priceCurrency": "EUR", "url": "https://metricmind.fr/offres#diagnostic", "itemOffered": {"@type": "Service", "name": "Diagnostic mesure & consentement", "description": "Cartographie des outils de mesure et de publicité d\'un site, avant et après le bandeau cookies, restituée en 30 minutes."}}, {"@type": "Offer", "name": "Audit mesure & conversions", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Audit mesure & conversions", "description": "Vérification de la mesure du clic publicitaire jusqu\'au lead ou à la vente, localisation des conversions perdues et pilotage des corrections."}}, {"@type": "Offer", "name": "Optimisation CRO", "url": "https://metricmind.fr/offres#cro", "itemOffered": {"@type": "Service", "name": "Optimisation CRO", "description": "Analyse du parcours (Clarity, GA4), backlog de tests priorisé et pilotage des itérations et tests A/B."}}, {"@type": "Offer", "name": "Formation & autonomie", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Formation analytics (GA4, Adobe), Looker Studio et GTM", "description": "Formation des équipes marketing sur leurs propres données pour être autonomes sur leurs rapports."}}, {"@type": "Offer", "name": "Accompagnement continu", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Référent data à temps partagé"}}, {"@type": "Offer", "name": "IA & automatisation", "url": "https://metricmind.fr/ia", "itemOffered": {"@type": "Service", "name": "IA et automatisation marketing", "description": "Reporting automatique, assistant connecté à vos outils analytics en lecture seule, automatisations marketing et agents data sur BigQuery, construits sur une mesure fiable."}}]}}\n</script>\n'
import json as _jj
_jl = _jj.loads(JSONLD.split('>',1)[1].rsplit('</script>',1)[0])
_jl["slogan"] = "Ne laissez pas dormir vos données"
_jl["alternateName"] = "Metricmind, cabinet data marketing"
_jl["knowsAbout"] = ["Web analytics", "Google Analytics 4", "Adobe Analytics", "Piano Analytics", "Google Tag Manager", "Tracking server-side", "Consent Mode v2", "Optimisation de la conversion (CRO)", "BigQuery", "Looker Studio", "Agents IA sur données marketing"]
_jl["hasOfferCatalog"] = {"@type":"OfferCatalog","name":"Offres Metricmind","itemListElement":[
 {"@type":"Offer","name":"Diagnostic offert","price":"0","priceCurrency":"EUR","url":"https://metricmind.fr/offres#diagnostic","itemOffered":{"@type":"Service","name":"Diagnostic de la mesure et du consentement"}},
 {"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":1500,"priceCurrency":"EUR","valueAddedTaxIncluded":False},"url":"https://metricmind.fr/offres#fiabiliser","itemOffered":{"@type":"Service","name":"Fiabiliser : audit et correction de la mesure des conversions"}},
 {"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":1500,"priceCurrency":"EUR","valueAddedTaxIncluded":False},"url":"https://metricmind.fr/offres#comprendre","itemOffered":{"@type":"Service","name":"Comprendre : tableaux de bord, analyses récurrentes et formation"}},
 {"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":1500,"priceCurrency":"EUR","valueAddedTaxIncluded":False},"url":"https://metricmind.fr/offres#anticiper","itemOffered":{"@type":"Service","name":"Optimiser : analyse du parcours et tests A/B (CRO)"}},
 {"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":6000,"priceCurrency":"EUR","valueAddedTaxIncluded":False},"url":"https://metricmind.fr/offres#agents","itemOffered":{"@type":"Service","name":"Agents IA sur les données marketing"}},
 {"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","minPrice":2000,"priceCurrency":"EUR","valueAddedTaxIncluded":False,"description":"Par mois, engagement de 3 mois"},"url":"https://metricmind.fr/offres#accompagnement","itemOffered":{"@type":"Service","name":"Référent data"}}]}
JSONLD = '<script type="application/ld+json">\n' + _jj.dumps(_jl, ensure_ascii=False) + '\n</script>\n'
PERSON_LD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "Person", "@id": "https://metricmind.fr/a-propos#malick", "name": "Malick Ba", "image": "https://metricmind.fr/assets/malick-ba.webp", "jobTitle": "Consultant senior Data & Performance", "worksFor": {"@id": "https://metricmind.fr/#org"}, "url": "https://metricmind.fr/a-propos", "sameAs": ["https://www.linkedin.com/in/malick-ba-a3a88337/"], "knowsAbout": ["Google Analytics 4", "Adobe Analytics", "Piano Analytics", "Shopify", "Addingwell", "Google Tag Manager", "Tracking server-side", "BigQuery", "dbt", "Optimizely", "Microsoft Clarity", "Commanders Act"], "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Google Analytics"}, {"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Piano Analytics"}, {"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Commanders Act"}]}\n</script>\n'
FAQ_LD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Comment se déroule le premier rendez-vous ?", "acceptedAnswer": {"@type": "Answer", "text": "C\'est un échange de 30 minutes en visio, offert et sans engagement. Votre site est regardé avant. On fait le point sur vos objectifs, vos outils et vos points de blocage, et vous repartez avec de premières pistes, que vous travailliez ensuite avec Metricmind ou non."}}, {"@type": "Question", "name": "Metricmind réalise-t-il les implémentations ou pilote-t-il des partenaires ?", "acceptedAnswer": {"@type": "Answer", "text": "Les deux. La configuration (gestionnaire de balises, outil analytics, bandeau cookies, server-side, tableaux de bord) est réalisée directement. Les développements sur le site sont faits par votre équipe, votre agence ou des partenaires techniques, avec un pilotage et une recette côté Metricmind."}}, {"@type": "Question", "name": "Est-il possible d\'intervenir ponctuellement, ou uniquement sur plusieurs mois ?", "acceptedAnswer": {"@type": "Answer", "text": "Les deux. Le diagnostic et l\'audit sont des missions ponctuelles, à prix fixe. L\'optimisation du parcours et le référent data s\'inscrivent sur plusieurs mois, au rythme qui vous convient."}}, {"@type": "Question", "name": "Les missions peuvent-elles être réalisées à distance ?", "acceptedAnswer": {"@type": "Answer", "text": "Oui, la plupart des missions se font à distance. Des réunions sur place restent possibles, en particulier en Île-de-France."}}, {"@type": "Question", "name": "Metricmind intervient-il en complément d\'une agence existante ?", "acceptedAnswer": {"@type": "Answer", "text": "Oui, c\'est même le cas le plus fréquent. Metricmind travaille avec votre agence média ou web, en apportant l\'expertise mesure et data, sans prendre sa place."}}, {"@type": "Question", "name": "Faut-il déjà disposer d\'un outil analytics ?", "acceptedAnswer": {"@type": "Answer", "text": "Non. Si rien n\'est en place, la mission commence par là. Si vous avez déjà GA4, Adobe, Piano, Matomo ou un autre outil, on part de l\'existant."}}, {"@type": "Question", "name": "À partir de quelle taille d\'entreprise peut-on faire appel à Metricmind ?", "acceptedAnswer": {"@type": "Answer", "text": "Il n\'y a pas de seuil. Les missions vont de la PME qui investit en acquisition aux grands comptes internationaux. Le bon signal, c\'est un budget marketing qui mérite des chiffres fiables."}}, {"@type": "Question", "name": "Qu\'est-ce qu\'un audit de la mesure des conversions ?", "acceptedAnswer": {"@type": "Answer", "text": "C\'est la vérification, étape par étape, que vos conversions sont correctement mesurées : du clic sur une publicité Google, Meta ou LinkedIn jusqu\'au formulaire, au panier ou au CRM. L\'objectif est de localiser les conversions perdues ou mal attribuées et de montrer ce que cela change pour vos décisions."}}, {"@type": "Question", "name": "Faut-il donner des accès à vos outils ?", "acceptedAnswer": {"@type": "Answer", "text": "Pas pour le diagnostic, qui porte sur ce que votre site envoie publiquement. Pour l\'audit complet, un accès en lecture à votre outil analytics, votre gestionnaire de balises et vos plateformes publicitaires est nécessaire."}}, {"@type": "Question", "name": "Combien coûte une mission ?", "acceptedAnswer": {"@type": "Answer", "text": "Chaque mission est vendue à prix fixe, annoncé par écrit avant de commencer. Les missions démarrent à partir de 1 500 € HT, le pilote d\'un assistant IA à partir de 6 000 € HT et le référent data à partir de 2 000 € HT par mois. Le montant exact dépend du périmètre, de la taille du site et du nombre d\'outils ; le premier échange permet de le cadrer."}}]}\n</script>\n'
FAQ_HTML = '<section id="faq" aria-labelledby="faq-title">\n  <h2 id="faq-title">Questions fréquentes</h2>\n  <div class="faq">\n    <details><summary>Comment se déroule le premier rendez-vous ?</summary><p>C\'est un échange de 30 minutes en visio, offert et sans engagement. Votre site est regardé avant. On fait le point sur vos objectifs, vos outils et vos points de blocage, et vous repartez avec de premières pistes, que vous travailliez ensuite avec Metricmind ou non.</p></details>\n    <details><summary>Metricmind réalise-t-il les implémentations ou pilote-t-il des partenaires ?</summary><p>Les deux. La configuration (gestionnaire de balises, outil analytics, bandeau cookies, server-side, tableaux de bord) est réalisée directement. Les développements sur le site sont faits par votre équipe, votre agence ou des partenaires techniques, avec un pilotage et une recette côté Metricmind.</p></details>\n    <details><summary>Est-il possible d\'intervenir ponctuellement, ou uniquement sur plusieurs mois ?</summary><p>Les deux. Le diagnostic et l\'audit sont des missions ponctuelles, à prix fixe. L\'optimisation du parcours et le référent data s\'inscrivent sur plusieurs mois, au rythme qui vous convient.</p></details>\n    <details><summary>Les missions peuvent-elles être réalisées à distance ?</summary><p>Oui, la plupart des missions se font à distance. Des réunions sur place restent possibles, en particulier en Île-de-France.</p></details>\n    <details><summary>Metricmind intervient-il en complément d\'une agence existante ?</summary><p>Oui, c\'est même le cas le plus fréquent. Metricmind travaille avec votre agence média ou web, en apportant l\'expertise mesure et data, sans prendre sa place.</p></details>\n    <details><summary>Faut-il déjà disposer d\'un outil analytics ?</summary><p>Non. Si rien n\'est en place, la mission commence par là. Si vous avez déjà GA4, Adobe, Piano, Matomo ou un autre outil, on part de l\'existant.</p></details>\n    <details><summary>À partir de quelle taille d\'entreprise peut-on faire appel à Metricmind ?</summary><p>Il n\'y a pas de seuil. Les missions vont de la PME qui investit en acquisition aux grands comptes internationaux. Le bon signal, c\'est un budget marketing qui mérite des chiffres fiables.</p></details>\n    <details><summary>Qu\'est-ce qu\'un audit de la mesure des conversions ?</summary><p>C\'est la vérification, étape par étape, que vos conversions sont correctement mesurées : du clic sur une publicité Google, Meta ou LinkedIn jusqu\'au formulaire, au panier ou au CRM. L\'objectif est de localiser les conversions perdues ou mal attribuées et de montrer ce que cela change pour vos décisions.</p></details>\n    <details><summary>Faut-il donner des accès à vos outils ?</summary><p>Pas pour le diagnostic, qui porte sur ce que votre site envoie publiquement. Pour l\'audit complet, un accès en lecture à votre outil analytics, votre gestionnaire de balises et vos plateformes publicitaires est nécessaire.</p></details>\n    <details><summary>Combien coûte une mission ?</summary><p>Chaque mission est vendue à prix fixe, annoncé par écrit avant de commencer. Les missions démarrent à partir de 1 500 € HT, le pilote d\'un assistant IA à partir de 6 000 € HT et le référent data à partir de 2 000 € HT par mois. Le montant exact dépend du périmètre, de la taille du site et du nombre d\'outils ; le premier échange permet de le cadrer.</p></details>\n  </div>\n</section>\n'

NAV_ITEMS = [('/offres', 'Offres'), ('/ia', 'IA & automatisation'), ('/cas-clients', 'Cas clients'), ('/a-propos', 'À propos')]


import hashlib as _hl
ASSET_V = _hl.md5(open(os.path.join(os.path.dirname(SRC), 'assets', 'site.css'), 'rb').read() + open(os.path.join(os.path.dirname(SRC), 'assets', 'site.js'), 'rb').read()).hexdigest()[:8]

ICON_V = _hl.md5(b''.join(open(os.path.join(os.path.dirname(SRC), f), 'rb').read() for f in ('favicon.ico', 'favicon.svg', 'apple-touch-icon.png'))).hexdigest()[:8]

def head(title, desc, path, extra=''):
    url = SITE + path
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico?v={ICON_V}" sizes="any">
<link rel="icon" href="/favicon.svg?v={ICON_V}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v={ICON_V}">
<meta name="theme-color" content="#FFFFFF">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Metricmind">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:image" content="https://metricmind.fr/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Metricmind : ne laissez pas dormir vos données.">
<meta name="twitter:image" content="https://metricmind.fr/og-image.png">
<style>html.mm-locked body>*:not(#mm-gate){{visibility:hidden}}</style>
<script>try{{if(localStorage.getItem('mm_access')!=='4380859c')document.documentElement.classList.add('mm-locked')}}catch(e){{document.documentElement.classList.add('mm-locked')}}</script>
{extra}{TRACKING}<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
'''


def nav():
    items = '\n'.join(f'    <li><a href="{h}">{t}</a></li>' for h, t in NAV_ITEMS)
    return f'''<nav>
{LOGO}
  <button class="nav-burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <ul class="nav-links" aria-label="Navigation principale">
{items}
    <li><a href="/contact" class="nav-cta">Parlons-en</a></li>
  </ul>
</nav>
'''


def page_head(label, h1, intro):
    return f'''<section class="page-head">
  <h1>{h1}</h1>
  <p>{intro}</p>
</section>
'''


def cta_band(title, text, lead, primary='Parlons de votre situation →'):
    return f'''<section class="cta-band">
  <h2>{title}</h2>
  <p>{text}</p>
  <div class="actions">
    <a href="/contact" class="btn-p" data-lead="{lead}">{primary}</a>
    <a href="/contact?sujet=Diagnostic" class="btn-g" data-lead="{lead}_diagnostic">Demander mon diagnostic offert</a>
  </div>
</section>
'''


def foot(float_cta=True):
    fc = '<a href="/contact" class="float-cta" aria-label="Prendre contact">Parlons-en →</a>\n' if float_cta else ''
    return f'''{fc}{S("footer")}
<script src="/assets/site.js?v={ASSET_V}"></script>
<script src="/cc.js"></script>
</body>
</html>
'''


def page(fname, title, desc, path, body, extra_head='', page_style='', float_cta=True):
    html = head(title, desc, path, extra_head)
    if page_style:
        html += '<style>\n' + page_style + '\n</style>\n'
    html += '</head>\n<body>\n\n' + nav() + '\n' + body + '\n' + foot(float_cta)
    html = re.sub(r'<!--.*?-->\s*', '', html, flags=re.S)
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)
    print('écrit', fname)


# ---------- Sections dérivées ----------
HOME_QUESTIONS = '''<section id="questions" aria-labelledby="q-title">
  <h2 id="q-title">Par quelle question commencer ?</h2>
  <div class="q-grid">
    <p class="q">Quels canaux nous rapportent vraiment des ventes ?</p>
    <p class="q">À quelle étape perdons-nous des clients ?</p>
    <p class="q">Pourquoi nos outils n'affichent-ils pas le même chiffre ?</p>
    <p class="q">Sur quoi concentrer nos efforts le mois prochain ?</p>
  </div>
  <p class="q-note">Si l'une de ces questions revient à chaque réunion, la première chose à vérifier, c'est que vos chiffres permettent vraiment d'y répondre.</p>
</section>
'''

HOME_OFFRES = '''<section id="parcours" aria-labelledby="ho-title">
  <h2 id="ho-title">Trois étapes, toujours dans le même ordre</h2>
  <div class="steps3">
    <div class="st3"><span class="st3-n">1</span><p class="st3-t">Le diagnostic offert</p><p class="st3-d">Un premier regard sur votre site, avant tout accès à vos comptes : les outils présents, le comportement du bandeau cookies, les signes d'une mesure incomplète. 30 minutes de restitution, avec un avis franc sur la suite.</p><div class="st3-offers"><a href="/offres#diagnostic">Diagnostic offert</a></div></div>
    <div class="st3"><span class="st3-n">2</span><p class="st3-t">L'audit et la remise à niveau, si vos données en ont besoin</p><p class="st3-d">Avec vos accès, l'audit vérifie la collecte de bout en bout et localise ce qui fausse vos chiffres. Les corrections suivent : collecte, consentement, server-side. Si tout est en ordre, on passe directement à la suite.</p><div class="st3-offers"><a href="/offres#fiabiliser">01 · Fiabiliser</a></div></div>
    <div class="st3"><span class="st3-n">3</span><p class="st3-t">La création de valeur</p><p class="st3-d">Analyses, optimisations, réponses en langage courant sur vos données : vos chiffres deviennent des actions, suivies avec vous chaque mois.</p><div class="st3-offers"><a href="/offres#comprendre">02 · Comprendre</a><a href="/offres#anticiper">03 · Optimiser</a><a href="/offres#agents">04 · Agents IA</a><a href="/offres#accompagnement">05 · Suivre</a></div></div>
  </div>
  <p class="more" style="display:flex;gap:2rem;flex-wrap:wrap"><a href="/offres">Voir les offres et ce que vous recevez →</a><a href="/cas-clients">Études de cas et témoignages →</a></p>
</section>
'''

HOME_FIABLE = '''<section id="fiabilite" aria-labelledby="fi-title">
  <h2 id="fi-title">Une réponse rapide ne sert à rien si elle est fausse</h2>
  <p class="fi-text">Une IA branchée sur vos données répond toujours, même quand le chiffre est faux. Le travail commence donc par ce qu'il y a dessous : la collecte, les définitions et les contrôles. Vous savez d'où vient chaque chiffre, et quand il ne faut pas s'y fier.</p>
  <p class="more"><a href="/offres#agents">Voir l'offre Agents IA →</a></p>
</section>
'''

cas = S('cas')
# Accueil : seulement la première étude de cas, ouverte
first_case = cas[cas.index('    <div class="cas-card"'):cas.index('    <div class="cas-card"', cas.index('    <div class="cas-card"') + 10)]
HOME_PROOF = f'''<section id="cas" aria-labelledby="proof-title">
  <h2 id="proof-title">Quelques missions, et ce qu’elles ont changé</h2>
  <div class="cas-grid">
{first_case}  </div>
  <p class="more"><a href="/cas-clients">Voir les études de cas et les témoignages →</a></p>
</section>
'''

offres = S('offres')
offres = offres.replace('<div class="offre-ideal">Idéal pour : équipes marketing de 1 à 10 personnes sans profil data.</div>',
                        '<div class="offre-ideal">Idéal pour : équipes marketing de 1 à 10 personnes sans profil data.</div>\n        <a href="/contact?sujet=Formation" class="cas-cta-link" data-lead="offres_formation">En parler →</a>')
offres = offres.replace('<div class="offre-ideal">Idéal pour : entreprises en croissance sans responsable data en interne.</div>',
                        '<div class="offre-ideal">Idéal pour : entreprises en croissance sans responsable data en interne.</div>\n        <a href="/contact?sujet=Accompagnement" class="cas-cta-link" data-lead="offres_accompagnement">En parler →</a>')
offres = offres.replace('\n  <h2 id="offres-title">Trois étapes pour reprendre la main</h2>\n', '<h2 id="offres-title" class="sr-only">Les offres</h2>\n')

OFFRES_NAV = '''<div class="offres-nav" role="navigation" aria-label="Sommaire des offres">
  <a href="#diagnostic">Diagnostic offert</a>
  <a href="#fiabiliser"><span>01</span> Fiabiliser</a>
  <a href="#comprendre"><span>02</span> Comprendre</a>
  <a href="#anticiper"><span>03</span> Optimiser</a>
  <a href="#agents"><span>04</span> Agents IA</a>
  <a href="#accompagnement"><span>05</span> Suivre</a>
</div>
'''

# ---------- Pages ----------
page('index.html',
     'Metricmind, cabinet data marketing : consultant analytics, GA4, server-side, CRO',
     'Cabinet data marketing, une méthode éprouvée du cadrage au suivi : audit GA4, Adobe et Piano, tracking server-side, tableaux de bord, CRO et agents IA. Missions ponctuelles ou accompagnement. Diagnostic offert.',
     '/',
     S('hero') + '\n' + S('references') + '\n' + HOME_QUESTIONS + '\n' + S('pourqui') + '\n' + HOME_OFFRES + '\n' + HOME_FIABLE + '\n' + S('pourquoi') + '\n' +
     cta_band('Quelle question aimeriez-vous <em>trancher ?</em>', 'Dites ce que vous cherchez à savoir. Metricmind vous dit si vos données peuvent y répondre, et par où commencer.', 'home_cta', 'Parler de votre question →'),
     extra_head=JSONLD)

page('offres.html',
     'Offres : diagnostic, fiabiliser, comprendre, optimiser, agents IA, suivre | Metricmind',
     'Trois étapes, cinq offres : le diagnostic offert du site, l\'audit et la remise à niveau si besoin (fiabiliser la mesure), puis la création de valeur : comprendre avec des tableaux de bord, optimiser le parcours (CRO), agents IA, suivre avec un référent data. Avec les livrables de chaque offre.',
     '/offres',
     page_head('', 'Ce que Metricmind fait, et ce que vous recevez',
               "Pour chaque offre : le problème qu'elle règle, ce que vous recevez et, quand il est fixe, son prix de départ.") +
     OFFRES_NAV +
     '\n' + offres + '\n' + S('deroule') + '\n' + S('roles') + '\n' + FAQ_HTML + '\n' +
     cta_band('Vous ne savez pas par où <em>commencer ?</em>', 'Commencez par le diagnostic offert : en 30 minutes, on sait ce qui mérite votre attention.', 'offres_cta'),
     extra_head=FAQ_LD)


# ---------- Études de cas : une page par client ----------
import json as _json, html as _html
sys.path.insert(0, SRC)
from cases import CASES
def _strip(x): return _html.unescape(re.sub('<[^>]+>', '', x))
def _ul(xs): return '<ul class="cas-list">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def _chapter(ch):
    h = f'<article class="cs-ch" id="{ch["id"]}"><p class="cs-brand">{ch["brand"]}</p><h2>{ch["title"]}</h2>'
    h += f'<p class="cas-sec">Contexte</p><p class="cs-p">{ch["contexte"]}</p>'
    if ch.get("besoin"): h += '<p class="cas-sec">Besoin</p>' + _ul(ch["besoin"])
    h += '<p class="cas-sec">Ce qui a été fait</p>' + _ul(ch["actions"])
    h += '<p class="cas-sec">Résultats</p>' + _ul(ch["resultats"])
    h += ch.get("extra", "")
    h += '<div class="cas-tags">' + ''.join(f'<span class="cas-tag">{x}</span>' for x in ch["tags"]) + '</div></article>\n'
    return h
def _kpis(c): return '<div class="cs-kpis">' + ''.join(f'<div class="kpi"><strong>{a}</strong><span>{b}</span></div>' for a, b in c["kpis"]) + '</div>'
for c in CASES:
    body = f'<section class="page-head cs-head"><p class="cs-sector">{c["client"]} · {c["sector"]}</p><h1>{c["h1"]}</h1><p>{c["summary"]}</p>{_kpis(c)}</section>\n'
    if len(c["chapters"]) > 1:
        body += '<div class="cs-toc" role="navigation" aria-label="Missions"><p class="cas-sec">Les missions</p><ol>' + ''.join(f'<li><a href="#{ch["id"]}">{ch["title"]}</a></li>' for ch in c["chapters"]) + '</ol></div>\n'
    body += '<section class="cs-body">' + ''.join(_chapter(ch) for ch in c["chapters"]) + '</section>\n'
    if c["temo"]:
        q, n, r = c["temo"]
        body += f'<section class="cs-temo"><div class="temo"><div class="temo-mark" aria-hidden="true">“</div><p class="temo-q">"{q}"</p><div class="temo-a"><div class="temo-av" aria-hidden="true">{"".join(w[0] for w in n.split()[:2])}</div><div><div class="temo-name">{n}</div><div class="temo-role">{_html.escape(r)}</div></div></div></div></section>\n'
    others = [o for o in CASES if o is not c]
    body += '<section class="cs-more"><p class="cas-sec">Autres études de cas</p><ul class="lp-links">' + ''.join(f'<li><a href="/{o["slug"]}">{o["client"]} : {o["teaser"]} →</a></li>' for o in others) + '<li><a href="/cas-clients">Toutes les études de cas →</a></li></ul></section>\n'
    body += cta_band('Une situation <em>similaire ?</em>', 'Parlons-en. 30 minutes suffisent pour savoir ce qui peut être fait.', c["slug"].replace('-', '_') + '_cta')
    ld = '<script type="application/ld+json">\n' + _json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": c["h1"], "description": c["desc"],
          "author": {"@id": "https://metricmind.fr/a-propos#malick"}, "publisher": {"@id": "https://metricmind.fr/#org"}, "about": {"@type": "Organization", "name": c["client"]},
          "articleSection": "Études de cas", "hasPart": [{"@type": "CreativeWork", "name": _strip(ch["title"]), "description": _strip(ch["contexte"])} for ch in c["chapters"]]}, ensure_ascii=False) + '\n</script>\n'
    page(c["slug"] + '.html', c["title"], c["desc"], '/' + c["slug"], body, extra_head=ld)

_cards = '<section id="cas" aria-labelledby="cas-title"><h2 id="cas-title" class="sr-only">Études de cas</h2><div class="cs-grid">'
for c in CASES:
    _cards += f'<a class="cs-card" href="/{c["slug"]}"><p class="cs-sector">{c["client"]} · {c["brands"]}</p><p class="cs-name">{(lambda x: x[0].upper()+x[1:])(c["h1"].split(" : ", 1)[-1])}</p><p class="cs-sum">{c["summary"]}</p>{_kpis(c)}'
    if len(c["chapters"]) > 1:
        _cards += '<ul class="cs-chs">' + ''.join(f'<li>{_strip(ch["title"]).split(" : ")[0]}</li>' for ch in c["chapters"]) + '</ul>'
    _cards += '<span class="cas-cta-link">Lire l\'étude de cas →</span></a>'
_cards += '</div></section>\n'
CAS_LD = '<script type="application/ld+json">\n' + _json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": "Études de cas Metricmind",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'https://metricmind.fr/{c["slug"]}', "name": c["h1"]} for i, c in enumerate(CASES)]}, ensure_ascii=False) + '\n</script>\n'

page('cas-clients.html',
     'Études de cas et témoignages | Metricmind',
     'Études de cas : groupe Webcare (Treated, Focused), Hoopzi, groupe bancaire international. Tracking, server-side avec Addingwell, tableaux de bord, CRO, migration Adobe sur 40 pays.',
     '/cas-clients',
     page_head('Cas clients', 'Études de cas', 'Une étude par client : le contexte, le besoin, ce qui a été fait et les résultats, mission par mission.') +
     '\n' + _cards + '\n' + S('temoignages') + '\n' +
     cta_band('Une situation <em>similaire ?</em>', 'Parlons-en. 30 minutes suffisent pour savoir ce qui peut être fait.', 'cas_cta'),
     extra_head=CAS_LD)

page('a-propos.html',
     'À propos : Metricmind et son fondateur, Malick Ba | Metricmind',
     "Metricmind, cabinet data marketing fondé par Malick Ba, dans le métier depuis 2009 : fiabiliser, comprendre et exploiter vos données, avec des partenaires techniques.",
     '/a-propos',
     page_head('À propos', 'Metricmind, et la personne derrière',
               'Un cabinet data marketing mené par son fondateur, Malick Ba, avec des partenaires techniques selon les projets.') +
     '\n' + S('about').replace('\n','') + '\n' + re.sub(r'\s*<p class="(?:partner|certifs)">.*?</p>', '', S('references'), flags=re.S) + S('logos') + '\n' + S('outils') + '\n' +
     cta_band('Envie d’en <em>parler ?</em>', 'Un échange de 30 minutes, gratuit et sans engagement.', 'apropos_cta'),
     extra_head=PERSON_LD)

page('contact.html',
     'Contact | Metricmind',
     'Réservez un créneau de 30 minutes ou laissez un message : diagnostic offert, audit mesure & conversions, formation.',
     '/contact',
     re.sub(r'<h2 class="contact-title" id="contact-title">(.*?)</h2>', r'<h1 class="contact-title" id="contact-title">\1</h1>', S('contact'), flags=re.S), float_cta=False)

# ---------- /carte : destination du QR code de la carte de visite (hors menu et sitemap) ----------
page('carte.html',
     'Malick Ba, fondateur de Metricmind',
     'Metricmind, cabinet data marketing. Ne laissez pas dormir vos données.',
     '/carte',
     page_head('', 'Malick Ba', 'Fondateur de Metricmind, cabinet data marketing. Vos données marketing fiabilisées, comprises et utilisées pour décider.').replace('</section>', """  <div class="actions">
    <a href="mailto:contact@metricmind.fr" class="btn-p" data-lead="carte_email">Envoyer un email</a>
    <a href="https://calendly.com/data-metricmind/30min" target="_blank" rel="noopener" class="btn-g" data-lead="carte_rdv">Réserver 30 minutes</a>
  </div>
  <p class="more"><a href="/offres">Voir les offres →</a></p>
</section>"""),
     extra_head='<meta name="robots" content="noindex, follow">\n', float_cta=False,
     page_style='''.page-head .actions{display:flex;gap:.9rem;flex-wrap:wrap;margin-top:2rem;position:relative}
.page-head .btn-p{color:#fff}
.page-head .btn-g{color:#fff;border:1px solid rgba(255,255,255,.35);padding:.85rem 1.3rem;border-radius:8px}
.page-head .more{position:relative}
.page-head .more a{color:#ADA3F5}
.page-head{min-height:calc(100vh - 120px);min-height:calc(100svh - 120px);display:flex;flex-direction:column;justify-content:center}''')

IA_FAQ = [('Faut-il déjà avoir une mesure bien configurée ?', "C'est préférable, puisque l'IA lira ces données. Si la mesure n'est pas fiable, on commence par l'offre Fiabiliser."), ('Mes données sont-elles utilisées pour entraîner les modèles ?', "Avec les offres professionnelles des éditeurs, les données ne servent pas à l'entraînement, selon leurs conditions. On choisit les outils et les accès avec vous, et on évite d'envoyer des données personnelles."), ('Combien ça coûte ?', 'Le pilote d’un assistant branché sur vos données démarre à 6 000 € HT, à prix fixe, annoncé par écrit avant de commencer. Un reporting ou une automatisation se chiffre après le premier échange, selon vos outils. Le suivi dans la durée se fait avec le référent data, à partir de 2 000 € HT par mois. Les abonnements aux outils (IA, automatisation) restent à votre nom et à votre charge.'), ("Proposez-vous des formations à l'IA ?", "Pas de formation généraliste à l'IA. En revanche, votre équipe est formée à utiliser les automatisations et assistants mis en place, sur vos propres données.")]
ia_faq_html = '<section id="faq" aria-labelledby="faq-title">\n\n  <h2 id="faq-title">Avant de se lancer</h2>\n  <div class="faq">\n' + ''.join(f'    <details><summary>{q}</summary><p>{a}</p></details>\n' for q,a in IA_FAQ) + '  </div>\n</section>\n'
IA_LD = '<script type="application/ld+json">\n' + __import__('json').dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in IA_FAQ]}, ensure_ascii=False) + '\n</script>\n'
page('ia.html',
     'IA et automatisation pour votre marketing | Metricmind',
     'Reporting automatique, assistant connecté à GA4, automatisations marketing et agents data : l’IA appliquée à votre marketing, construite sur une mesure fiable.',
     '/ia',
     page_head('IA & automatisation', 'Devenir AI ready, en partant de vos données',
               'Un agent IA ne vaut que par la qualité des données qu’il interroge. La démarche : fiabiliser la mesure et structurer les données, puis automatiser les tâches à faible valeur : reporting, suivi des leads, synthèses.') +
     '\n' + S('ia') + '\n' + ia_faq_html + '\n' +
     cta_band('Un cas d’usage en <em>tête ?</em>', 'Parlons-en 30 minutes : vous saurez s’il est faisable, avec quelles données, et ce qu’il peut vous faire gagner.', 'ia_cta'),
     extra_head=IA_LD)

# ---------- Trackmap : contenu propre, chrome commun ----------
tm = open(os.path.join(SRC, 'trackmap_body.html'), encoding='utf-8').read()
tm_css = open(os.path.join(SRC, 'trackmap.css'), encoding='utf-8').read()
tm_faq = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', tm, flags=re.S)
TM_LD = '<script type="application/ld+json">\n' + __import__('json').dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',r)}} for q,r in tm_faq]}, ensure_ascii=False) + '\n</script>\n'
page('trackmap.html',
     'Trackmap : ce qui tourne vraiment sur votre site | Metricmind',
     'Trackmap cartographie tous les outils de mesure, publicité et marketing qui se déclenchent sur votre site, avant et après le bandeau cookies, et détecte les anomalies RGPD.',
     '/trackmap', tm, page_style=tm_css, extra_head='<meta name="robots" content="noindex, follow">\n' + TM_LD)


# ---------- Pages d'expertise (SEO / GEO) ----------
import html as _h, json as _js, sys as _sys
_sys.path.insert(0, SRC)
from landings import LANDINGS
def _landing(L):
    body = page_head('', L["h1"], L["intro"])
    for title, kind, content in L["sections"]:
        if kind == "ul":
            inner = '<ul class="lp-list">' + ''.join(f'<li>{_h.escape(x, quote=False)}</li>' for x in content) + '</ul>'
        elif kind == "p":
            inner = f'<p class="lp-p">{_h.escape(content, quote=False)}</p>'
        else:
            inner = '<ul class="lp-links">' + ''.join(f'<li><a href="{u}">{_h.escape(x, quote=False)} →</a></li>' for u, x in content) + '</ul>'
        body += f'<section class="lp-sec"><h2>{_h.escape(title, quote=False)}</h2>{inner}</section>\n'
    body += '<section id="faq" class="lp-sec"><h2>Questions fréquentes</h2><div class="faq">' + ''.join(f'<details><summary>{_h.escape(q, quote=False)}</summary><p>{_h.escape(a, quote=False)}</p></details>' for q, a in L["faq"]) + '</div></section>\n'
    body += '<section class="lp-sec lp-more"><p>Voir aussi : <a href="/offres">les offres et leurs livrables</a> · <a href="/cas-clients">les études de cas</a> · ' + ' · '.join(f'<a href="/{o["slug"]}">{_h.escape(o["h1"].split(" :")[0].split(",")[0], quote=False)}</a>' for o in LANDINGS if o is not L) + '</p></section>\n'
    body += cta_band(L["cta"][0], L["cta"][1], L["slug"].replace('-', '_') + '_cta')
    ld = '<script type="application/ld+json">\n' + _js.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": L["h1"], "description": L["desc"], "provider": {"@id": "https://metricmind.fr/#org"}, "areaServed": "FR", "url": f'https://metricmind.fr/{L["slug"]}'},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}]}, ensure_ascii=False) + '\n</script>\n'
    page(L["slug"] + '.html', L["title"], L["desc"], '/' + L["slug"], body, extra_head=ld)
for _L in LANDINGS:
    _landing(_L)

# ---------- Sitemap (date du jour) ----------
import datetime as _dt
_today = _dt.date.today().isoformat()
_urls = ['/', '/offres', '/ia', '/cas-clients', '/a-propos', '/contact'] + ['/' + c['slug'] for c in CASES] + ['/' + L['slug'] for L in LANDINGS]
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://metricmind.fr{u}</loc><lastmod>{_today}</lastmod></url>\n' for u in _urls) + '</urlset>\n')
