# Pages d'expertise (SEO / GEO). Contenu factuel, voix neutre.
LANDINGS = [
 {
  "slug": "consultant-analytics",
  "title": "Consultant web analytics GA4, Adobe, Piano : missions | Metricmind",
  "desc": "Consultant web analytics senior depuis 2008 : audit GA4, Adobe Analytics, Piano, tracking server-side, Consent Mode, dashboards. En mission ponctuelle ou en accompagnement.",
  "h1": "Consultant web analytics, en mission ou dans la durée",
  "intro": "Metricmind intervient comme un consultant analytics senior : un expert qui cadre, audite et corrige votre mesure, avec la méthode et les partenaires d'un cabinet.",
  "sections": [
   ("Les missions analytics les plus fréquentes", "ul", [
     "Audit d'une configuration GA4, Adobe Analytics ou Piano Analytics",
     "Plan de marquage et implémentation dans Google Tag Manager",
     "Migration d'outil : Universal Analytics vers GA4, passage à Adobe ou Piano",
     "Tracking server-side et reverse proxy, avec Addingwell",
     "Bandeau cookies et Consent Mode v2 conformes",
     "Conversions Google Ads et Meta qui ne remontent pas",
     "Tableaux de bord Looker Studio et données consolidées dans BigQuery",
     "Programme de tests A/B et optimisation de la conversion"]),
   ("Les outils couverts", "p", "GA4, Adobe Analytics, Piano Analytics, Piwik PRO, Matomo, Commanders Act (TagCommander), Google Tag Manager, BigQuery, Looker Studio, Optimizely, Microsoft Clarity. La recommandation part de votre besoin, pas d'un outil à vendre."),
   ("Consultant freelance ou cabinet ?", "p", "Metricmind travaille comme un consultant analytics freelance : un interlocuteur senior unique, en mission courte ou longue, à distance ou sur place. Avec ce qu'apporte un cabinet : une méthode éprouvée, des partenaires techniques pour absorber la charge, et une documentation transmise en fin de mission."),
   ("Quelques missions réalisées", "links", [
     ("/cas-webcare#tracking", "Enquête tracking : trouver pourquoi GA4 perdait des commandes"),
     ("/cas-groupe-bancaire", "Migration du tracking vers Adobe Analytics sur 40 pays"),
     ("/cas-webcare#server-side", "Reverse proxy server-side avec Addingwell sur un site santé")]),
  ],
  "faq": [
   ("Combien de temps dure une mission analytics ?", "Le diagnostic prend 30 minutes. Un audit va de quelques jours à quelques semaines selon le nombre de sites, d'outils et de marchés. Un accompagnement continu se compte en jours par mois."),
   ("Metricmind intervient-il pour des agences ?", "Oui. Metricmind renforce régulièrement des agences média et web sur l'audit, le cadrage des projets de mesure et les réponses aux appels d'offres."),
   ("Les missions se font-elles à distance ?", "La plupart, oui. Des réunions sur place restent possibles, en particulier en Île-de-France."),
  ],
  "cta": ("Une mission analytics à <em>cadrer ?</em>", "30 minutes pour en parler, avec une réponse franche sur ce qui peut être fait."),
 },
 {
  "slug": "audit-ga4",
  "title": "Audit GA4 et tracking : retrouver les conversions perdues | Metricmind",
  "desc": "Audit GA4, Google Tag Manager et Consent Mode v2 : conversions perdues ou mal attribuées, écarts avec le back-office, Google Ads et Meta. Rapport, plan de corrections et recette.",
  "h1": "Audit GA4 et tracking : vos chiffres sont-ils justes ?",
  "intro": "Un audit compare ce que mesurent vos outils à ce qui se passe vraiment, du clic publicitaire jusqu'à la vente, puis corrige ce qui fuit.",
  "sections": [
   ("Les signes qu'un audit est nécessaire", "ul", [
     "GA4 ne retrouve pas toutes les commandes de votre back-office",
     "Google Ads ou Meta annoncent des conversions qui ne collent pas à vos ventes",
     "Le bandeau cookies a été changé et les chiffres ont bougé",
     "Personne ne sait vraiment ce que contient le conteneur Google Tag Manager",
     "Les équipes marketing ne font plus confiance aux tableaux de bord"]),
   ("Ce qui est vérifié", "ul", [
     "La configuration GA4 : flux, événements, conversions, filtres, export BigQuery",
     "Le conteneur Google Tag Manager : balises, déclencheurs, variables, dataLayer",
     "Le consentement : bandeau cookies, Consent Mode v2, ce qui part avant le choix",
     "Les conversions publicitaires : Google Ads, Meta, LinkedIn",
     "Le parcours e-commerce ou de génération de leads, étape par étape",
     "La collecte server-side, quand elle existe"]),
   ("Ce que vous recevez", "ul", [
     "Un rapport d'audit : les pertes localisées et leur coût estimé",
     "Un plan de corrections priorisé, avec qui fait quoi",
     "Les corrections, faites directement ou pilotées avec votre agence",
     "Une recette complète de la collecte"]),
   ("Exemple", "links", [("/cas-webcare#tracking", "Enquête tracking : trouver pourquoi GA4 perdait des commandes")]),
  ],
  "faq": [
   ("Faut-il donner des accès pour un audit GA4 ?", "Pour le diagnostic offert, non : il porte sur ce que votre site envoie publiquement. Pour l'audit complet, un accès en lecture à votre outil analytics, votre gestionnaire de balises et vos plateformes publicitaires est nécessaire."),
   ("L'audit couvre-t-il Adobe Analytics ou Piano ?", "Oui. La même méthode s'applique à Adobe Analytics, Piano Analytics, Piwik PRO et Matomo."),
   ("Qui fait les corrections ?", "La configuration est corrigée directement. Les développements sur le site sont faits par votre équipe ou votre agence, avec un pilotage et une recette côté Metricmind."),
  ],
  "cta": ("Vos chiffres sont-ils <em>justes ?</em>", "Commencez par le diagnostic offert : en 30 minutes, vous savez ce qui fuit."),
 },
 {
  "slug": "server-side-tracking",
  "title": "Tracking server-side, GTM server et Addingwell | Metricmind",
  "desc": "Mise en place du tracking server-side : Google Tag Manager server, reverse proxy, Meta CAPI, Safari ITP. Partenaire Addingwell, consentement respecté.",
  "h1": "Tracking server-side : une collecte fiable et conforme",
  "intro": "Le server-side fait passer la collecte par votre propre domaine. Les données sont plus complètes, mieux maîtrisées, et le consentement reste respecté.",
  "sections": [
   ("Pourquoi passer au server-side", "ul", [
     "Safari limite à 7 jours les cookies posés par un serveur dont l'IP ne correspond pas à celle du site : un visiteur qui revient passe pour un nouveau",
     "Les bloqueurs de publicité coupent une partie des balises côté navigateur",
     "Meta et Google Ads optimisent mieux avec des données de conversion complètes",
     "Moins de scripts tiers dans le navigateur, et un contrôle sur ce qui est envoyé"]),
   ("Ce qui est mis en place", "ul", [
     "Un conteneur Google Tag Manager server, hébergé chez Addingwell, partenaire de Metricmind",
     "Un reverse proxy pour servir la collecte depuis le domaine du site",
     "Meta Conversions API et conversions Google Ads côté serveur",
     "Un consentement inchangé : même bandeau, même Consent Mode, rien avant le choix",
     "Une bascule contrôlée : volumes suivis chaque jour, version de retour arrière prête"]),
   ("Exemples", "links", [("/cas-webcare#server-side", "Reverse proxy server-side avec Addingwell : cookies de 400 jours au lieu de 7"), ("/cas-webcare#data", "Architecture server-side (Google Tag Gateway et sGTM) sur 10 pays")]),
  ],
  "faq": [
   ("Le server-side contourne-t-il le consentement ?", "Non. Le consentement s'applique de la même façon : rien n'est collecté avant le choix du visiteur, et un refus est respecté côté serveur comme côté navigateur."),
   ("Pourquoi Addingwell ?", "Addingwell héberge et surveille les conteneurs server-side en production, avec un suivi qui alerte en cas de problème. Metricmind en est partenaire."),
   ("Combien de temps prend la mise en place ?", "Cela dépend de l'hébergement du site et du nombre de balises. La bascule elle-même se prépare et se teste avant d'être activée."),
  ],
  "cta": ("Prêt à passer au <em>server-side ?</em>", "30 minutes pour voir si c'est utile pour vous, et par où commencer."),
 },
 {
  "slug": "consultant-cro",
  "title": "Consultant CRO : programme de tests A/B et optimisation | Metricmind",
  "desc": "Consultant CRO : analyse du parcours, backlog de tests priorisé, tests A/B sur Optimizely, audit des résultats, revue automatisée par IA. Convertir plus avec le même trafic.",
  "h1": "Consultant CRO : des tests qui servent à décider",
  "intro": "L'optimisation de la conversion commence par une mesure fiable. Ensuite, un programme de tests régulier montre ce qui marche vraiment, et pourquoi.",
  "sections": [
   ("Ce qui est fait", "ul", [
     "Analyse du parcours avec GA4 et Microsoft Clarity : où les visiteurs décrochent",
     "Un backlog de tests priorisé par impact et par effort",
     "Des tests A/B quand le trafic le permet, des itérations mesurées sinon",
     "Un audit de chaque test avant de lire les résultats : répartition du trafic, redirections, attribution",
     "Une revue hebdomadaire des tests en cours, automatisée avec l'IA",
     "Des variantes simples produites plus vite avec l'IA, validées par vos développeurs"]),
   ("Ce que vous recevez", "ul", [
     "Un rythme de tests régulier, sans trou entre deux tests",
     "Un bilan clair à chaque test : gagnant, perdant, neutre ou non concluant",
     "Des apprentissages réutilisés d'un test à l'autre"]),
   ("Exemple", "links", [("/cas-webcare#experimentation", "Programme d'expérimentation : 3 à 4 tests par mois, lancement en 1 semaine environ sur les variantes simples")]),
  ],
  "faq": [
   ("Faut-il beaucoup de trafic pour faire du CRO ?", "Pour des tests A/B statistiquement solides, oui. Avec moins de trafic, on travaille par itérations mesurées et tests utilisateurs."),
   ("Avec quels outils de test ?", "Optimizely, mais aussi l'outil déjà en place chez vous. Les idées et les résultats restent documentés, quel que soit l'outil."),
  ],
  "cta": ("Convertir plus avec le <em>même trafic ?</em>", "30 minutes pour regarder votre parcours et les premières pistes de tests."),
 },
]
