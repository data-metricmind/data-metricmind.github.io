#!/usr/bin/env python3
"""Génère les pages du site metricmind.fr à partir des fragments de _src/.
Usage : python3 _src/build.py  (depuis la racine du repo)
Le dossier _src/ est ignoré par GitHub Pages (préfixe _)."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
S = lambda n: open(os.path.join(SRC, 'sections', n + '.html'), encoding='utf-8').read()
R = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()

SITE = 'https://metricmind.fr'
TRACKING = R('head_tracking.html')
LOGO = R('nav_logo.html')

JSONLD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "ProfessionalService", "@id": "https://metricmind.fr/#org", "name": "Metricmind", "url": "https://metricmind.fr/", "logo": "https://metricmind.fr/icon-512.png", "email": "contact@metricmind.fr", "image": "https://metricmind.fr/og-image.png", "sameAs": ["https://www.linkedin.com/in/malick-ba-a3a88337/"], "description": "Metricmind aide les entreprises à mesurer correctement leurs conversions : diagnostic offert, audit mesure & conversions, formation GA4 et Looker Studio, accompagnement data.", "areaServed": {"@type": "Country", "name": "France"}, "address": {"@type": "PostalAddress", "addressLocality": "Bois-Colombes", "postalCode": "92270", "addressCountry": "FR"}, "founder": {"@id": "https://metricmind.fr/a-propos#malick"}, "knowsAbout": ["Google Analytics 4", "Google Tag Manager", "Tracking server-side", "Addingwell", "Shopify", "Consent Mode v2", "Mesure des conversions", "Looker Studio", "Adobe Analytics", "Piano Analytics", "Piwik PRO", "Matomo", "Commanders Act", "BigQuery", "CRO", "A/B testing", "Automatisation marketing", "Claude"], "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Offres Metricmind", "itemListElement": [{"@type": "Offer", "name": "Diagnostic offert", "price": "0", "priceCurrency": "EUR", "url": "https://metricmind.fr/offres#diagnostic", "itemOffered": {"@type": "Service", "name": "Diagnostic mesure & consentement", "description": "Cartographie des outils de mesure et de publicité d\'un site, avant et après le bandeau cookies, restituée en 30 minutes."}}, {"@type": "Offer", "name": "Audit mesure & conversions", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Audit mesure & conversions", "description": "Vérification de la mesure du clic publicitaire jusqu\'au lead ou à la vente, localisation des conversions perdues et pilotage des corrections."}}, {"@type": "Offer", "name": "Optimisation CRO", "url": "https://metricmind.fr/offres#cro", "itemOffered": {"@type": "Service", "name": "Optimisation CRO", "description": "Analyse du parcours (Clarity, GA4), backlog de tests priorisé et pilotage des itérations et tests A/B."}}, {"@type": "Offer", "name": "Formation & autonomie", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Formation GA4, Looker Studio et GTM", "description": "Formation des équipes marketing sur leurs propres données pour être autonomes sur leurs rapports."}}, {"@type": "Offer", "name": "Accompagnement continu", "url": "https://metricmind.fr/offres", "itemOffered": {"@type": "Service", "name": "Référent data à temps partagé"}}, {"@type": "Offer", "name": "IA & automatisation", "url": "https://metricmind.fr/ia", "itemOffered": {"@type": "Service", "name": "IA et automatisation marketing", "description": "Reporting automatique, assistant connecté à GA4 en lecture seule, automatisations marketing et agents data sur BigQuery, construits sur une mesure fiable."}}]}}\n</script>\n'
PERSON_LD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "Person", "@id": "https://metricmind.fr/a-propos#malick", "name": "Malick Ba", "jobTitle": "Consultant senior Data & Performance", "worksFor": {"@id": "https://metricmind.fr/#org"}, "url": "https://metricmind.fr/a-propos", "sameAs": ["https://www.linkedin.com/in/malick-ba-a3a88337/"], "knowsAbout": ["Google Analytics 4", "Adobe Analytics", "Piano Analytics", "Shopify", "Addingwell", "Google Tag Manager", "Tracking server-side", "BigQuery", "dbt", "Optimizely", "Microsoft Clarity", "Commanders Act"], "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Google Analytics"}, {"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Piano Analytics"}, {"@type": "EducationalOccupationalCredential", "credentialCategory": "certification", "name": "Certification Commanders Act"}]}\n</script>\n'
FAQ_LD = '<script type="application/ld+json">\n{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "Qu\'est-ce qu\'un audit de la mesure des conversions ?", "acceptedAnswer": {"@type": "Answer", "text": "C\'est la vérification, étape par étape, que vos conversions sont correctement mesurées : du clic sur une publicité Google, Meta ou LinkedIn jusqu\'au formulaire, au panier ou au CRM. L\'objectif est de localiser les conversions perdues ou mal attribuées et de dire ce qu\'elles vous coûtent."}}, {"@type": "Question", "name": "Comment savoir si mon site perd des conversions dans la mesure ?", "acceptedAnswer": {"@type": "Answer", "text": "Les signes habituels : des écarts entre GA4, vos plateformes publicitaires et votre CRM, une baisse des données depuis l\'installation du bandeau cookies, ou des campagnes dont personne ne sait dire lesquelles rapportent. Le diagnostic offert permet de le vérifier rapidement."}}, {"@type": "Question", "name": "Faut-il me donner des accès à mes outils ?", "acceptedAnswer": {"@type": "Answer", "text": "Pas pour le diagnostic, qui porte sur ce que votre site envoie publiquement. Pour l\'audit complet, un accès en lecture à GA4, Google Tag Manager et vos plateformes publicitaires est nécessaire."}}, {"@type": "Question", "name": "Travaillez-vous avec notre agence ou notre intégrateur ?", "acceptedAnswer": {"@type": "Answer", "text": "Oui. Vous recevez un plan de corrections priorisé, avec qui fait quoi ; les corrections sont pilotées avec votre agence, votre intégrateur ou votre équipe interne, puis tout est vérifié."}}, {"@type": "Question", "name": "Sur quels outils portent les formations ?", "acceptedAnswer": {"@type": "Answer", "text": "Principalement Google Analytics 4, Looker Studio et Google Tag Manager, sur vos propres comptes et vos propres données. Adobe Analytics, Piano Analytics, Piwik PRO et Matomo sont aussi couverts."}}, {"@type": "Question", "name": "Combien coûte l\'audit ?", "acceptedAnswer": {"@type": "Answer", "text": "L\'audit est vendu à prix fixe, annoncé avant de commencer. Il dépend de la taille du site et du nombre d\'outils ; le diagnostic offert permet d\'en cadrer le périmètre."}}]}\n</script>\n'
FAQ_HTML = '<section id="faq" aria-labelledby="faq-title">\n\n  <h2 id="faq-title">Avant de se lancer</h2>\n  <div class="faq">\n    <details><summary>Qu\'est-ce qu\'un audit de la mesure des conversions ?</summary><p>C\'est la vérification, étape par étape, que vos conversions sont correctement mesurées : du clic sur une publicité Google, Meta ou LinkedIn jusqu\'au formulaire, au panier ou au CRM. L\'objectif est de localiser les conversions perdues ou mal attribuées et de dire ce qu\'elles vous coûtent.</p></details>\n    <details><summary>Comment savoir si mon site perd des conversions dans la mesure ?</summary><p>Les signes habituels : des écarts entre GA4, vos plateformes publicitaires et votre CRM, une baisse des données depuis l\'installation du bandeau cookies, ou des campagnes dont personne ne sait dire lesquelles rapportent. Le diagnostic offert permet de le vérifier rapidement.</p></details>\n    <details><summary>Faut-il me donner des accès à mes outils ?</summary><p>Pas pour le diagnostic, qui porte sur ce que votre site envoie publiquement. Pour l\'audit complet, un accès en lecture à GA4, Google Tag Manager et vos plateformes publicitaires est nécessaire.</p></details>\n    <details><summary>Travaillez-vous avec notre agence ou notre intégrateur ?</summary><p>Oui. Vous recevez un plan de corrections priorisé, avec qui fait quoi ; les corrections sont pilotées avec votre agence, votre intégrateur ou votre équipe interne, puis tout est vérifié.</p></details>\n    <details><summary>Sur quels outils portent les formations ?</summary><p>Principalement Google Analytics 4, Looker Studio et Google Tag Manager, sur vos propres comptes et vos propres données. Adobe Analytics, Piano Analytics, Piwik PRO et Matomo sont aussi couverts.</p></details>\n    <details><summary>Combien coûte l\'audit ?</summary><p>L\'audit est vendu à prix fixe, annoncé avant de commencer. Il dépend de la taille du site et du nombre d\'outils ; le diagnostic offert permet d\'en cadrer le périmètre.</p></details>\n  </div>\n</section>\n'

NAV_ITEMS = [('/offres', 'Offres'), ('/ia', 'IA & automatisation'), ('/cas-clients', 'Cas clients'), ('/a-propos', 'À propos')]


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
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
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
<meta property="og:image:alt" content="Metricmind : votre site perd des conversions, voici où.">
<meta name="twitter:image" content="https://metricmind.fr/og-image.png">
<style>html.mm-locked body>*:not(#mm-gate){{visibility:hidden}}</style>
<script>try{{if(localStorage.getItem('mm_access')!=='4380859c')document.documentElement.classList.add('mm-locked')}}catch(e){{document.documentElement.classList.add('mm-locked')}}</script>
{extra}{TRACKING}<link rel="stylesheet" href="/assets/site.css">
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


def cta_band(title, text, lead):
    return f'''<section class="cta-band">
  <h2>{title}</h2>
  <p>{text}</p>
  <div class="actions">
    <a href="/contact" class="btn-p" data-lead="{lead}">Parlons de votre situation →</a>
    <a href="/contact?sujet=Diagnostic" class="btn-g" data-lead="{lead}_diagnostic">Demander mon diagnostic offert</a>
  </div>
</section>
'''


def foot(float_cta=True):
    fc = '<a href="/contact" class="float-cta" aria-label="Prendre contact">Parlons-en →</a>\n' if float_cta else ''
    return f'''{fc}{S("footer")}
<script src="/assets/site.js"></script>
<script src="/cc.js"></script>
</body>
</html>
'''


def page(fname, title, desc, path, body, extra_head='', page_style='', float_cta=True):
    html = head(title, desc, path, extra_head)
    if page_style:
        html += '<style>\n' + page_style + '\n</style>\n'
    html += '</head>\n<body>\n\n' + nav() + '\n' + body + '\n' + foot(float_cta)
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)
    print('écrit', fname)


# ---------- Sections dérivées ----------
HOME_OFFRES = '''<section id="offres-home" aria-labelledby="ho-title">
  <h2 id="ho-title">Faire grandir ce que vous avez déjà</h2>
  <div class="home-offres home-4">
    <a href="/offres#diagnostic" class="ho"><span class="ho-n">01 · Diagnostic offert</span><span class="ho-t">Faire le point en 30 minutes</span><span class="ho-d">Les outils présents sur votre site, ce qui fuit, ce qui ne respecte pas le consentement, et 3 priorités.</span><span class="ho-go">Voir l'offre →</span></a>
    <a href="/offres#audit" class="ho main"><span class="ho-n">02 · Audit mesure & conversions</span><span class="ho-t">Retrouver les ventes que vos outils ne voient pas</span><span class="ho-d">De la publicité jusqu'au CRM, chaque lead et chaque vente vérifiés. Les fuites localisées, puis corrigées avec votre équipe.</span><span class="ho-go">Voir l'offre →</span></a>
    <a href="/offres#cro" class="ho"><span class="ho-n">03 · Optimisation CRO</span><span class="ho-t">Convertir plus avec le même trafic</span><span class="ho-d">On repère où vos visiteurs décrochent, on teste, on garde ce qui marche.</span><span class="ho-go">Voir l'offre →</span></a>
    <a href="/ia" class="ho"><span class="ho-n">IA & automatisation</span><span class="ho-t">Devenir AI ready</span><span class="ho-d">Des données fiables, puis des automatisations qui font gagner du temps : reporting qui s'écrit seul, leads envoyés au CRM, alertes.</span><span class="ho-go">Voir la page →</span></a>
  </div>
  <p class="more" style="display:flex;gap:2rem;flex-wrap:wrap"><a href="/offres">Toutes les offres, dont la formation et l'accompagnement →</a><a href="/cas-clients">Études de cas et témoignages →</a></p>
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
  <span class="on-group">Diagnostiquer</span>
  <a href="#diagnostic"><span>01</span> Diagnostic offert</a>
  <a href="#audit"><span>02</span> Audit mesure & conversions</a>
  <span class="on-group">Améliorer</span>
  <a href="#cro"><span>03</span> Optimisation CRO</a>
  <a href="/ia"><span>+</span> IA & automatisation</a>
  <span class="on-group">Rendre autonome</span>
  <a href="#formation"><span>04</span> Formation & autonomie</a>
  <a href="#accompagnement"><span>05</span> Accompagnement continu</a>
</div>
'''

# ---------- Pages ----------
page('index.html',
     'Mesure des conversions, CRO et IA | Metricmind',
     'Metricmind aide les entreprises à trouver leurs réservoirs de croissance : ventes que les outils ne voient pas, parcours qui décrochent, tâches à automatiser. Diagnostic offert, audit, CRO, IA.',
     '/',
     S('hero') + '\n' + S('references') + '\n' + S('pourqui') + '\n' + HOME_OFFRES + '\n' +
     cta_band('Où sont vos <em>réservoirs de croissance ?</em>', '30 minutes pour les repérer ensemble, sans engagement. Avec une réponse franche sur ce qui peut être fait.', 'home_cta'),
     extra_head=JSONLD)

page('offres.html',
     'Offres : diagnostic, audit des conversions, formation | Metricmind',
     'Diagnostic offert, audit mesure & conversions à prix fixe, formation GA4 et Looker Studio, accompagnement continu : les offres Metricmind.',
     '/offres',
     page_head('', 'Trouver vos réservoirs de croissance, puis les exploiter',
               "Diagnostiquer, améliorer, puis rendre votre équipe autonome. Pour commencer : le diagnostic offert.") +
     OFFRES_NAV +
     '\n' + offres + '\n' + S('roles') + '\n' + FAQ_HTML + '\n' +
     cta_band('Vous ne savez pas par où <em>commencer ?</em>', 'Commencez par le diagnostic offert : en 30 minutes, on sait ce qui mérite votre attention.', 'offres_cta'),
     extra_head=FAQ_LD)


# ---------- Données structurées des cas clients ----------
import json as _json, html as _html
_cas_src = open(os.path.join(SRC, 'sections', 'cas.html'), encoding='utf-8').read()
_items = []
for _blk in _cas_src.split('<div class="cas-card"')[1:]:
    _sec = re.search(r'cas-sector">(.*?)<', _blk, re.S); _nm = re.search(r'cas-name">(.*?)<', _blk, re.S); _bd = re.search(r'<p>(.*?)</p>', _blk, re.S)
    if not (_sec and _nm and _bd): continue
    _items.append({"@type": "CreativeWork", "name": _html.unescape(_nm.group(1).strip()), "about": _html.unescape(_sec.group(1).strip()),
                   "description": _html.unescape(re.sub('<[^>]+>', '', _bd.group(1)).strip()), "author": {"@id": "https://metricmind.fr/#org"}})
CAS_LD = '<script type="application/ld+json">\n' + _json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": "Études de cas Metricmind",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": it} for i, it in enumerate(_items)]}, ensure_ascii=False) + '\n</script>\n'

page('cas-clients.html',
     'Études de cas et témoignages | Metricmind',
     'Treated, Focused (groupe Webcare), banque internationale, iProspect (Dentsu) : server-side, reverse proxy Addingwell, dashboards, CRO, migration Adobe sur 40 pays.',
     '/cas-clients',
     page_head('Cas clients', 'Quelques missions, et ce qu’elles ont changé', 'Des missions concrètes, du diagnostic au pilotage, et ce qu’en disent les clients.') +
     '\n' + cas.replace('\n  <h2 id="cas-title">Ce que mes missions ont changé</h2>\n', '<h2 id="cas-title" class="sr-only">Études de cas</h2>\n') +
     '\n' + S('temoignages') + '\n' +
     cta_band('Une situation <em>similaire ?</em>', 'Parlons-en. 30 minutes suffisent pour savoir ce qui peut être fait.', 'cas_cta'),
     extra_head=CAS_LD)

page('a-propos.html',
     'À propos de Malick, consultant Data & Performance | Metricmind',
     "Consultant data senior depuis 2008, côté agence et annonceur. Tracking, server-side, GA4, Adobe, BigQuery : la technique au service des décisions.",
     '/a-propos',
     page_head('À propos', 'Quinze ans à faire parler les données, côté agence et côté annonceur',
               'Je suis Malick, consultant senior Data & Performance. Avec Metricmind, j’aide les entreprises à mesurer correctement ce qui compte, et à s’en servir pour décider.') +
     '\n' + S('about').replace('\n','') + '\n' + S('references') + S('logos') + '\n' + S('outils') + '\n' +
     cta_band('Envie d’en <em>parler ?</em>', 'Un échange de 30 minutes, gratuit et sans engagement.', 'apropos_cta'),
     extra_head=PERSON_LD)

page('contact.html',
     'Contact | Metricmind',
     'Réservez un créneau de 30 minutes ou laissez un message : diagnostic offert, audit mesure & conversions, formation.',
     '/contact',
     re.sub(r'<h2 class="contact-title" id="contact-title">(.*?)</h2>', r'<h1 class="contact-title" id="contact-title">\1</h1>', S('contact'), flags=re.S), float_cta=False)

IA_FAQ = [('Faut-il déjà avoir un GA4 bien configuré ?', "C'est préférable, puisque l'IA lira ces données. Si la mesure n'est pas fiable, on commence par l'audit mesure & conversions."), ('Mes données sont-elles utilisées pour entraîner les modèles ?', "Avec les offres professionnelles des éditeurs, les données ne servent pas à l'entraînement, selon leurs conditions. On choisit les outils et les accès avec vous, et on évite d'envoyer des données personnelles."), ('Combien ça coûte ?', 'Le cadrage et le prototype sont au forfait, annoncé avant de commencer. Les abonnements aux outils (IA, automatisation) restent à votre nom et à votre charge.'), ("Proposez-vous des formations à l'IA ?", "Pas de formation généraliste à l'IA. En revanche, votre équipe est formée à utiliser les automatisations et assistants mis en place, sur vos propres données.")]
ia_faq_html = '<section id="faq" aria-labelledby="faq-title">\n\n  <h2 id="faq-title">Avant de se lancer</h2>\n  <div class="faq">\n' + ''.join(f'    <details><summary>{q}</summary><p>{a}</p></details>\n' for q,a in IA_FAQ) + '  </div>\n</section>\n'
IA_LD = '<script type="application/ld+json">\n' + __import__('json').dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in IA_FAQ]}, ensure_ascii=False) + '\n</script>\n'
page('ia.html',
     'IA et automatisation pour votre marketing | Metricmind',
     'Reporting automatique, assistant connecté à GA4, automatisations marketing et agents data : l’IA appliquée à votre marketing, construite sur une mesure fiable.',
     '/ia',
     page_head('IA & automatisation', 'Devenir AI ready, en partant de vos données',
               'Une IA branchée sur des données fausses donne des réponses fausses. L’idée : poser une base fiable, puis automatiser ce qui vous fait perdre du temps : reporting, suivi des leads, alertes.') +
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

# ---------- Sitemap (date du jour) ----------
import datetime as _dt
_today = _dt.date.today().isoformat()
_urls = ['/', '/offres', '/ia', '/cas-clients', '/a-propos', '/contact']
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>https://metricmind.fr{u}</loc><lastmod>{_today}</lastmod></url>\n' for u in _urls) + '</urlset>\n')
