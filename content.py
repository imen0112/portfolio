# -*- coding: utf-8 -*-
"""All the words and media of the portfolio. Each text is a (fr, en) pair."""

HERO = dict(
    place=("Lausanne, Suisse · permis L", "Lausanne, Switzerland · L permit"),
    hello=("Bonjour, moi c'est Imen.", "Hi, I'm Imen."),
    title=("Je fais grandir des marques, <em>de l'idée jusqu'à la vente.</em>",
           "I grow brands, <em>from the first idea to the sale.</em>"),
    lede=("Marketing, contenu et développement commercial. J'ai co-fondé Petit Savoir, je développe le réseau de partenaires de Beauty-Pass, et je crée sites, identités et vidéos pour des entreprises en Suisse et en Tunisie.",
          "Marketing, content and business development. I co-founded Petit Savoir, I grow Beauty-Pass's partner network, and I create websites, identities and videos for companies in Switzerland and Tunisia."),
)

FIGURES = [
    ("4,9/6", ("moyenne du MSc HES-SO, mémoire 5,4", "HES-SO MSc average, thesis 5.4"), "hs"),
    ("3", ("langues de travail : français, anglais, arabe", "working languages: French, English, Arabic"), "bp"),
]

# The four families of the journey (filters, tags and ribbon groups)
CATS = [
    ("pro", ("Professionnel", "Professional")),
    ("edu", ("Éducation", "Education")),
    ("rech", ("Recherche", "Research")),
    ("asso", ("Associatif", "Volunteering")),
]
CAT = dict(CATS)

SHORT = {
    "beauty-pass": "Beauty-Pass", "petit-savoir": "Petit Savoir", "le-raccordement": "Le Raccordement",
    "alpen-health": "Alpen Health", "kiarsy": "Kiarsy", "the-bakers": "The Bakers", "brandsroom": "BrandsRoom",
    "bovine": "Bovine Grill", "ha": ("Stage HA", "HA internship"), "hes-so": "MSc HES-SO", "almeria": ("Échange Almería", "Almería exchange"),
    "ihec": "Bachelor IHEC", "recherche": ("Mémoire", "Thesis"), "enactus": "Enactus", "smart": "SMART Class",
    "leo": "Leo Club", "acts": "ACTS",
}

# Ribbon: groups of rows of bars (target, name, start, end, colour) in decimal years.
# A bar shorter than a year shows its name beside it, never cut.
RIBBON_START, RIBBON_END = 2017, 2027
RIBBON = [
    ("asso", [
        [("acts", "ACTS", 2017.0, 2018.0, "ar"), ("leo", "Leo Club", 2018.0, 2020.75, "ar"), ("enactus", "Enactus", 2020.8, 2022.7, "ar")],
    ]),
    ("edu", [
        [("ihec", "Bachelor IHEC", 2020.7, 2023.05, "hs"), ("hes-so", "MSc HES-SO", 2023.7, 2026.7, "hs")],
        [("almeria", ("Échange · Almería", "Exchange · Almería"), 2023.09, 2023.5, "hs"), ("recherche", ("Mémoire de Master", "Master's thesis"), 2026.0, 2026.62, "re")],
    ]),
    ("pro", [
        [("beauty-pass", "Beauty-Pass", 2024.7, 2027, "bp")],
        [("petit-savoir", "Petit Savoir", 2023.6, 2027, "ps")],
        [("le-raccordement", ("LR · stage", "LR · internship"), 2022.45, 2022.7, "lr"), ("le-raccordement", "Le Raccordement", 2025.0, 2025.95, "lr")],
        [("the-bakers", "The Bakers", 2021.83, 2022.32, "ar"), ("kiarsy", "Kiarsy", 2026.0, 2026.92, "ki")],
        [("alpen-health", "Alpen Health", 2026.0, 2026.6, "al")],
    ]),
]

# ---------------------------------------------------------------------------
# Timeline. cat: pro / edu / rech / asso. A "panel" key opens a detail panel.
# ---------------------------------------------------------------------------
YEARS = [
    (2026, ("L'année du diplôme", "Graduation year"), [
        dict(cat="rech", id="recherche", panel=True, color="re", icon="scen:s1", contain=True,
             title=("Mémoire de Master", "Master's thesis"),
             org="HES-SO", when=("Août 2026 · note 5,4/6", "Aug 2026 · grade 5.4/6"),
             text=("Pourquoi les PME suisses de l'e-commerce peinent à adopter l'IA générative, et quatre futurs possibles pour 2040.",
                   "Why Swiss e-commerce SMEs struggle to adopt generative AI, and four possible futures for 2040."),
             cover="scen"),
        dict(cat="edu", id="hes-so", panel=True, color="hs", icon="hesso-logo", contain=True,
             title=("MSc en Business Administration", "MSc in Business Administration"),
             org=("HES-SO · orientation Prospective", "HES-SO · Strategic Foresight"), when=("Sept. 2023 – sept. 2026", "Sep 2023 – Sep 2026"),
             text=("Moyenne 4,9/6. À l'intérieur : la marque Moka Matcha créée en binôme, deux certifications Dataiku, et le mémoire.",
                   "Average 4.9/6. Inside: the Moka Matcha brand built in a pair, two Dataiku certifications, and the thesis."),
             certs=[("HES-SO_Diplome_Master_2026", ("Diplôme de Master", "Master's diploma")),
                    ("HES-SO_Bulletin_de_notes_2026", ("Bulletin de notes", "Transcript of grades")),
                    ("HES-SO_Supplement_au_diplome_2026", ("Supplément au diplôme", "Diploma supplement"))],
             cover="hesso"),
        dict(cat="pro", id="kiarsy", panel=True, color="ki", icon="video:kiarsy-s26",
             title=("Kiarsy · création de contenu", "Kiarsy · content creation"),
             org="Kiarsy", when=("2026 · mission", "2026 · freelance"),
             text=("Le film de campagne Season 26 et des reels pour les programmes Flat6Labs et The Dot : idée, montage, motion et son.",
                   "The Season 26 campaign film and reels for the Flat6Labs and The Dot programmes: idea, edit, motion and sound."),
             cover="video:kiarsy-s26"),
    ]),
    (2025, ("Des sites pour d'autres marques", "Websites for other brands"), [
        dict(cat="pro", id="le-raccordement", panel=True, color="lr", icon="shot-lr",
             title=("Le Raccordement", "Le Raccordement"),
             org=("Fabricant de raccords · Sfax", "Fittings manufacturer · Sfax"), when=("Stage en 2022, puis mission en 2025", "Internship in 2022, then freelance in 2025"),
             text=("J'ai créé son site avec demande de devis, la plateforme qui gère et génère les devis, et le contenu de ses réseaux.",
                   "I built its website with quote requests, the platform that manages and generates the quotes, and its social media content."),
             cover="img:shot-lr"),
        dict(cat="pro", id="alpen-health", panel=True, color="al", icon="shot-alpen",
             title=("Alpen Health", "Alpen Health"),
             org=("Conseil santé / pharma", "Health / pharma consulting"), when=("2026 · mission", "2026 · freelance"),
             text=("J'ai créé son site, en anglais et en français : textes, design et formulaire de partenariat.",
                   "I built its website, in English and French: copy, design and a partnership form."),
             cover="img:shot-alpen"),
    ]),
    (2024, ("Rejoindre Beauty-Pass", "Joining Beauty-Pass"), [
        dict(cat="pro", id="beauty-pass", panel=True, color="bp", big=True, now=True, icon="bp-post-1-couverture", since=("Rejoint en sept. 2024", "Joined Sep 2024"),
             title=("Beauty-Pass", "Beauty-Pass"),
             org=("Marketing & développement commercial · Lausanne", "Marketing & business development · Lausanne"),
             when=("Depuis sept. 2024 · temps partiel", "Since Sep 2024 · part-time"),
             text=("Je fais grandir le réseau d'instituts partenaires, de la prospection jusqu'à la fiche en ligne, avec un process que j'ai automatisé, et je crée le contenu de la marque.",
                   "I grow the partner network, from prospecting to the live listing, with a process I automated, and I create the brand's content."),
             cover="imgs:bp-post-1-couverture,bp-qoqa-visual,bp-car12"),
    ]),
    (2023, ("Créer ma propre marque", "Starting my own brand"), [
        dict(cat="pro", id="petit-savoir", panel=True, color="ps", big=True, now=True, icon="psp-gmo-ouvert", since=("Co-fondée en août 2023", "Co-founded Aug 2023"),
             title=("Petit Savoir", "Petit Savoir"),
             org=("Co-fondatrice · marque de jeux éducatifs", "Co-founder · educational games brand"),
             when=("Depuis août 2023", "Since Aug 2023"),
             text=("Des coffrets puzzle illustrés qui racontent aux enfants les monuments de la Tunisie. Je porte la marque, le contenu, les ventes B2B et les outils de gestion.",
                   "Illustrated puzzle boxes that tell children the story of Tunisia's monuments. I run the brand, the content, B2B sales and the management tools."),
             cover="imgs:psp-gmo-ouvert,psp-eljem-ferme,psp-dougga-contenu"),
        dict(cat="edu", id="almeria", color="hs", glyph="ES",
             title=("Semestre d'échange", "Exchange semester"),
             org=("Université d'Almería · Espagne", "University of Almería · Spain"), when=("Févr. – juin 2023", "Feb – Jun 2023"),
             text=("Six mois d'échange à la fin du bachelor : création d'entreprise et gestion de projet.",
                   "Six months abroad at the end of my bachelor's: business creation and project management.")),
    ]),
    (2022, ("Premiers postes en marketing", "First marketing roles"), [
        dict(cat="pro", id="bovine", color="ar", glyph="BG", icon="logo-bovine",
             title=("Community Manager", "Community Manager"),
             org=("Restaurant Bovine Grill · Portugal, à distance", "Bovine Grill restaurant · Portugal, remote"),
             when=("Sept. 2022 – avr. 2023", "Sep 2022 – Apr 2023"),
             text=("J'ai lancé seule les réseaux sociaux du restaurant, avec un calendrier éditorial mensuel ajusté chaque mois selon les chiffres d'engagement.",
                   "I launched the restaurant's social media on my own, with a monthly content calendar adjusted every month from engagement figures.")),
        dict(cat="pro", id="ha", color="ar", glyph="HA", icon="logo-ha", contain=True,
             title=("Stage marketing", "Marketing internship"),
             org=("HA · Tunisie", "HA · Tunisia"), when=("Juil. – août 2022", "Jul – Aug 2022"),
             text=("Analyse du merchandising en magasin. J'en ai tiré mon rapport de stage, mon projet de fin d'études (PFE) de bachelor sur les pratiques de merchandising de l'enseigne, avec des recommandations. Je l'ai rédigé sous l'encadrement d'une enseignante de l'IHEC Sfax et déposé en février 2023.",
                   "In-store merchandising analysis. It became my internship report, my bachelor's final-year project on the chain's merchandising practices, with recommendations. I wrote it under the supervision of an IHEC Sfax lecturer and submitted it in February 2023.")),
        dict(cat="pro", id="brandsroom", color="ar", icon="br-logo",
             title=("BrandsRoom · logo et réseaux sociaux", "BrandsRoom · logo and social media"),
             org=("Importateur alimentaire · Tunisie", "Food importer · Tunisia"), when=("2022", "2022"),
             text=("J'ai dessiné le logo de la marque et créé le contenu de son compte Instagram.",
                   "I designed the brand's logo and created the content for its Instagram account."),
             imgs=["br-logo", "br-feed", "br-packs"], link=("https://www.instagram.com/brandsroom.tn/", "instagram.com/brandsroom.tn")),
    ]),
    (2021, ("Lancer une marque sur les réseaux", "Launching a brand on social media"), [
        dict(cat="pro", id="the-bakers", panel=True, color="ar", icon="bk-c1",
             title=("The Bakers", "The Bakers"),
             org=("AEA Distribution · Tunisie", "AEA Distribution · Tunisia"),
             when=("Nov. 2021 – avr. 2022", "Nov 2021 – Apr 2022"),
             text=("Customer Relationship & Social Media Manager : j'ai lancé sur les réseaux une marque européenne de biscuits, avec shootings, reels et supports de vente.",
                   "Customer Relationship & Social Media Manager: I launched a European biscuit brand on social media, with shoots, reels and sales materials."),
             cover="imgs:bk-c1,bk-s1,bk-c4"),
    ]),
    (2020, ("Études et engagement", "Studies and volunteering"), [
        dict(cat="edu", id="ihec", color="hs", glyph="IHEC",
             title=("Bachelor en sciences de gestion, Marketing", "Bachelor in Management, Marketing"),
             org="IHEC Sfax · Tunisie", when=("Sept. 2020 – janv. 2023", "Sep 2020 – Jan 2023"),
             text=("Marketing, études de marché, comportement du consommateur, communication. En parallèle, une formation certifiante en UX/UI Design à l'Orange Digital Center (févr. 2022).",
                   "Marketing, market research, consumer behaviour, communication. Alongside it, a certified UX/UI Design course at Orange Digital Center (Feb 2022)."),
             certs=[("Diplome_Licence_Marketing_IHEC_Sfax_2023", ("Diplôme de licence · mention assez bien", "Bachelor's diploma · with merit")),
                    ("Orange_Digital_Center_UX_UI_2022", ("UX/UI Design · Orange Digital Center", "UX/UI Design · Orange Digital Center"))]),
        dict(cat="asso", id="enactus", color="ar", glyph="E",
             title=("Enactus · Gestion de projet", "Enactus · Project management"),
             org="Enactus IHEC Sfax", when=("Oct. 2020 – sept. 2022", "Oct 2020 – Sep 2022"),
             text=("Membre du département gestion de projet, dans l'équipe de la compétition nationale. Notre projet d'entrepreneuriat social contre le manque de fourrage pour les éleveurs est allé jusqu'en <b>demi-finale nationale</b>. Pour <a href=\"https://youtu.be/UpwSQQ7ouL8\" target=\"_blank\" rel=\"noopener\">la vidéo avec laquelle nous avons participé à la compétition</a>, j'ai eu l'idée, je l'ai créée et j'ai fait la majeure partie du montage. Prix <b>Member of the Year</b>.",
                   "Member of the project management department and of the national competition team. Our social business project tackling fodder shortages for livestock farmers reached the <b>national semi-final</b>. For <a href=\"https://youtu.be/UpwSQQ7ouL8\" target=\"_blank\" rel=\"noopener\">the video we entered the competition with</a>, I came up with the idea, created it and did most of the editing. <b>Member of the Year</b> award."),
             certs=[("Enactus_Tunisia_Attestation_2023", ("Attestation Enactus Tunisia", "Enactus Tunisia certificate")),
                    ("Enactus_IHEC_Sfax_Attestation_activite", ("Attestation d'activité", "Activity certificate"))],
             link=("https://www.facebook.com/photo.php?fbid=1936977246461854&amp;set=pb.100063840961016.-2207520000&amp;type=3", ("Voir la publication", "See the post")),
             link2=("https://youtu.be/UpwSQQ7ouL8", ("Voir la vidéo de la compétition", "Watch our competition video"))),
        dict(cat="asso", id="smart", color="ar", glyph="S",
             title=("Leo Club · Head of Action « SMART Class »", "Leo Club · Head of Action “SMART Class”"),
             org="Leo Club Sfax Méditerranée", when=("Sept. 2020", "Sep 2020"),
             text=("J'ai mené le lancement de la première « SMART Class » en Tunisie, une salle de classe équipée pour une école, en partenariat avec Novartis. Prix <b>Action of the Year</b> à la Leos Convention.",
                   "I led the launch of Tunisia's first “SMART Class”, an equipped classroom for a school, in partnership with Novartis. <b>Action of the Year</b> award at the Leos Convention."),
             certs=[("Leo_Mediterranee_Alpha_Remerciement", ("Certificat de remerciement", "Certificate of appreciation"))],
             link=("https://www.facebook.com/media/set/?set=a.1179291902261828&amp;type=3", ("Voir l'album", "See the album"))),
    ]),
    (2018, ("Les premiers projets associatifs", "First volunteer projects"), [
        dict(cat="asso", id="leo", color="ar", glyph="Leo",
             title=("Membre du Leo Club", "Leo Club member"),
             org=("Leo Club Sfax Méditerranée · Lions Clubs International", "Leo Club Sfax Méditerranée · Lions Clubs International"),
             when=("2018 – 2020", "2018 – 2020"),
             text=("C'est là que j'ai organisé mes premiers événements et cherché mes premiers soutiens.",
                   "This is where I organised my first events and looked for my first sponsors."),
             certs=[("Leo_Club_Sfax_Mediterranee_Affiliation_2018", ("Affiliation 2018", "Membership 2018")),
                    ("Leo_Club_Sfax_Mediterranee_Alpha_Affiliation_2019", ("Affiliation 2019", "Membership 2019"))]),
    ]),
    (2017, ("Là où tout commence", "Where it all starts"), [
        dict(cat="asso", id="acts", color="ar", glyph="ACTS",
             title=("ACTS · don de matériel nautique", "ACTS · sailing equipment donation"),
             org=("Association des Compétences Tunisiennes en Suisse", "Association of Tunisian Professionals in Switzerland"),
             when="2017",
             text=("Après l'incendie du Club des Sports Nautiques de Kélibia, j'ai fait partie de l'équipe qui a mobilisé des clubs suisses pour lui donner du matériel, jusqu'à la livraison. Projet mené en partenariat avec l'ACTS.",
                   "After a fire at the Kélibia Sailing Club, I was part of the team that rallied Swiss clubs to donate equipment, all the way to delivery. Run in partnership with ACTS."),
             certs=[("ACTS_Lettre_de_remerciement_2017", ("Lettre de remerciement", "Letter of thanks"))]),
    ]),
]

# ---------------------------------------------------------------------------
# Project panels
# ---------------------------------------------------------------------------
PANELS = {
"petit-savoir": dict(
    color="ps", logo="img:ps-wordmark",
    title="Petit Savoir", role=("Co-fondatrice", "Co-founder"), when=("Depuis août 2023", "Since August 2023"),
    site=("https://www.petitsavoir.com", "petitsavoir.com"),
    intro=("Petit Savoir vend des coffrets puzzle illustrés qui font découvrir aux enfants les monuments de la Tunisie : El Jem, Dougga, la Grande Mosquée de Kairouan. Chaque coffret raconte une petite histoire, avec deux personnages qui voyagent d'un monument à l'autre. Nous sommes deux à porter la marque ; je m'occupe de tout ce qui la fait connaître et vendre.",
           "Petit Savoir sells illustrated puzzle boxes that introduce children to Tunisia's monuments: El Jem, Dougga, the Great Mosque of Kairouan. Each box tells a short story, with two characters travelling from one monument to the next. There are two of us behind the brand; I handle everything that gets it known and sold."),
    facts=[("+35 %", ("de portée et d'engagement mensuels après la campagne d'influence", "monthly reach and engagement after the influencer campaign")),
           ("4", ("produits lancés : trois coffrets et un calendrier", "products launched: three boxes and a calendar")),
           ("B2B", ("écoles, librairies, boutiques et duty-free", "schools, bookshops, shops and duty-free"))],
    blocks=[
        (("L'identité de marque", "The brand identity"),
         ("J'ai dessiné le logo, un arbre tracé d'un seul trait, choisi la palette douce et les typographies, et construit les motifs qui habillent l'intérieur des coffrets. Je briefe les illustrateurs et je valide chaque personnage et chaque planche.",
          "I drew the logo, a tree in a single line, chose the soft palette and the typefaces, and built the patterns that line the inside of the boxes. I brief the illustrators and sign off every character and every artwork."),
         "brand"),
        (("Le packaging", "The packaging"),
         ("Trois coffrets, un par monument : El Jem, la Grande Mosquée de Kairouan et Dougga. Chacun reprend son monument sur les côtés et s'ouvre sur le puzzle, un sac en coton et une carte de l'histoire. Le calendrier « Petits gestes, grandes valeurs » propose un geste par jour pendant le Ramadan.",
          "Three boxes, one per monument: El Jem, the Great Mosque of Kairouan and Dougga. Each carries its monument around the sides and opens onto the puzzle, a cotton bag and a story card. The “Small gestures, big values” calendar suggests one gesture a day during Ramadan."),
         "prod:psp-eljem-ferme,psp-gmo-ouvert,psp-dougga-contenu|prod2:psp-cal-ouvert,psp-cal-face"),
        (("Le site web", "The website"),
         ("J'ai créé le site petitsavoir.com, en français et en anglais : la présentation des coffrets, l'histoire de la marque, et pour chaque visiteur le bon endroit où acheter : Fait Mains en Tunisie, Asllema à l'international, ou l'une de nos boutiques partenaires.",
          "I built petitsavoir.com, in French and English: the boxes, the brand's story, and for every visitor the right place to buy: Fait Mains in Tunisia, Asllema abroad, or one of our partner shops."),
         "img-wide:ps-site-home|img-wide:ps-site-partenaires"),
        (("Le contenu et la campagne d'influence", "Content and the influencer campaign"),
         ("Je photographie et filme nos produits, je monte les vidéos dans Premiere Pro et j'anime nos personnages avec l'IA. J'ai mené une campagne Instagram de l'idée au bilan : choix des créatrices selon leur audience, envoi des coffrets, puis suivi de la portée et de l'engagement.",
          "I photograph and film our products, edit the videos in Premiere Pro and animate our characters with AI. I ran an Instagram campaign from idea to results: choosing creators by audience, sending the boxes, then tracking reach and engagement."),
         "videos:ps-story,ps-closerie,ps-bts,ps-ou"),
        (("Les campagnes et les événements", "Campaigns and events"),
         ("Des visuels pour chaque temps fort : la promotion avec notre revendeur Fait Mains, la Journée de l'enfance, notre rencontre à la librairie El Kitab, le marché de Noël, où j'ai tenu le stand et lancé un nouveau produit, et notre arrivée sur la marketplace Asllema, qui livre à l'international.",
          "Visuals for every key moment: the promotion with our retailer Fait Mains, Children's Day, our meet-up at El Kitab bookshop, the Christmas market, where I ran the stand and launched a new product, and our launch on Asllema, a marketplace that ships worldwide."),
         "imgs-s:ps-promo-2,ps-enfance,ps-kitab,ps-noel|videos:ps-asllema,ps-clients"),
        (("Les ventes et la gestion", "Sales and operations"),
         ("Je présente nos coffrets aux écoles, librairies, boutiques et au duty-free, avec fiches produits et présentations, et je fixe les prix de chaque canal à partir de nos coûts. Pour suivre tout cela, j'ai conçu de A à Z, avec des outils d'IA, notre outil de gestion : clients, bons de livraison, factures, stock, marges et KPI, que je suis chaque mois dans Power BI.",
          "I pitch our boxes to schools, bookshops, shops and duty-free with product sheets and presentations, and set prices for each channel from our costs. To keep track of it all, I designed our management tool from A to Z with AI tools: clients, delivery notes, invoices, stock, margins and KPIs, which I review every month in Power BI."),
         "video-wide:ps-crm-demo"),
    ],
    tools=["Illustrator", "Photoshop", "Premiere Pro", "Canva", "Power BI", "Excel", "Gemini", "Kling", "Claude"],
),
"beauty-pass": dict(
    color="bp", logo="svg:beautypass",
    title="Beauty-Pass", role=("Marketing & développement commercial", "Marketing & business development"),
    when=("Depuis sept. 2024 · Lausanne", "Since Sep 2024 · Lausanne"),
    site=("https://www.beautypass.ch", "beautypass.ch"),
    intro=("Je fais grandir le réseau d'instituts partenaires de Beauty-Pass, le passeport beauté de Suisse romande, et je crée le contenu qui donne envie aux clientes d'utiliser leur carte.",
           "I grow the partner network of Beauty-Pass, French-speaking Switzerland's beauty pass, and I create the content that makes customers want to use their card."),
    facts=[],
    blocks=[
        (("Mon process : du premier contact à la fiche en ligne", "My process: from first contact to the live listing"),
         ("J'ai construit ce process de bout en bout. Les tâches répétitives sont confiées à des agents IA que j'ai mis en place : un nouveau partenaire passe du contrat signé à sa fiche, son carrousel et son dossier en une seule étape, et je garde la main sur chaque validation.",
          "I built this process end to end. Repetitive tasks are handled by AI agents I set up: a new partner goes from signed contract to listing, carousel and file in a single step, and I keep control of every sign-off."),
         "flow:bp", "feature"),
        (("Des fiches qui se trouvent sur Google", "Listings people find on Google"),
         ("Chaque fiche partenaire est optimisée dans Rank Math : mots-clés, méta-descriptions, textes ALT et liens internes. J'écris aussi les articles du blog à partir du plan éditorial.",
          "Every partner listing is optimised in Rank Math: keywords, meta descriptions, ALT text and internal links. I also write the blog articles from the editorial plan."),
         None),
        (("Les réseaux sociaux", "Social media"),
         ("Je crée les publications et les carrousels, du visuel à la légende : un carrousel « Nouveau partenaire » pour chaque institut qui rejoint le réseau, et des posts tirés des articles du blog.",
          "I create the posts and carousels, from visual to caption: a “New partner” carousel for every salon joining the network, and posts drawn from the blog articles."),
         "imgs-s:bp-post-1-couverture,bp-car12,bp-partner6,bp-post-2-dream,bp-post-6-carte"),
        (("Vidéo et vente flash QoQa", "Video and the QoQa flash sale"),
         ("Pour la vente flash sur QoQa, j'ai créé les visuels et le reel. Je monte aussi des reels autour de nos guides beauté par ville.",
          "For the QoQa flash sale I created the visuals and the reel. I also edit reels around our city beauty guides."),
         "videos:bp-qoqa,bp-geneve|img:bp-qoqa-visual"),
    ],
    tools=["WordPress", "Rank Math", "Canva", "Premiere Pro", "Excel", "Google Drive", "Claude"],
),
"le-raccordement": dict(
    color="lr", logo="img:lr-logo", logo_wide=True, hero="lr-drone",
    title="Le Raccordement", role=("Site web, plateforme de devis & contenu", "Website, quote platform & content"),
    when=("Stage en 2022, puis mission en 2025", "Internship in 2022, then freelance in 2025"),
    site=("https://www.leraccordement.com", "leraccordement.com"),
    intro=("Pour ce fabricant de raccords à souder installé à Sfax, j'ai créé le site, la plateforme qui gère les devis, et le contenu de ses réseaux sociaux.",
           "For this butt-weld fittings manufacturer based in Sfax, I built the website, the platform that manages its quotes, and its social media content."),
    facts=[],
    blocks=[
        (("Le site", "The website"),
         ("Un site bilingue construit autour du catalogue : chaque pièce a sa fiche technique, l'acheteur filtre, choisit ses pièces et ses quantités, puis envoie sa demande de devis. Il s'adapte au téléphone comme à l'ordinateur.",
          "A bilingual website built around the catalogue: every part has its data sheet, and buyers filter, pick parts and quantities, then send their quote request. It works on phone and desktop alike."),
         "img-wide:shot-lr|videos:lr-site"),
        (("La plateforme de gestion des devis", "The quote management platform"),
         ("J'ai aussi créé la plateforme interne qui relie le site aux devis. Dès qu'un client envoie sa demande, elle apparaît sur la plateforme ; les prix sont déjà calculés et le devis est généré automatiquement. L'équipe suit ensuite chaque demande jusqu'à la commande.",
          "I also built the internal platform that links the website to the quotes. As soon as a customer sends a request, it pops up on the platform; prices are already calculated and the quote is generated automatically. The team then follows each request through to the order."),
         "flow:lr", "feature"),
        (("Être trouvé", "Getting found"),
         ("Référencement dans Google Search Console, inscription dans les annuaires industriels, et page LinkedIn de l'entreprise réécrite : secteur, description, spécialités.",
          "Indexing in Google Search Console, listings in industrial directories, and a rewritten company LinkedIn page: sector, description, specialities."),
         None),
        (("Le contenu", "The content"),
         ("Un calendrier éditorial sur un an, des carrousels techniques pour Facebook et LinkedIn, et des vidéos tournées à l'atelier.",
          "A year-long content calendar, technical carousels for Facebook and LinkedIn, and videos shot in the workshop."),
         "videos:lr-devis|imgs-s:lrs-16,lrs-14,lrs-15,lrs-17"),
    ],
    tools=["Search Console", "LinkedIn", "Premiere Pro", "Canva", "Illustrator"],
),
"alpen-health": dict(
    color="al", logo="svg:alpen",
    title="Alpen Health", role=("Site web", "Website"),
    when=("2026 · mission", "2026 · freelance"),
    site=("https://www.alpen-health.com", "alpen-health.com"),
    intro=("J'ai créé le site d'Alpen Health, un cabinet qui accompagne les laboratoires pharmaceutiques au Maghreb.",
           "I built the website of Alpen Health, a firm helping pharmaceutical labs in North Africa."),
    facts=[],
    blocks=[
        (("Le site", "The website"),
         ("Un site en anglais et en français : rédaction des textes, design des pages et formulaire de partenariat pour les laboratoires.",
          "A website in English and French: copywriting, page design and a partnership form for labs."),
         "img-wide:shot-alpen"),
    ],
    tools=[],
),
"kiarsy": dict(
    color="ki", logo="img:kiarsy-logo",
    title="Kiarsy", role=("Création de contenu", "Content creation"), when=("2026 · mission", "2026 · freelance"), site=None,
    intro=("Avec l'équipe Kiarsy, j'ai réalisé le film de campagne de la saison 26 et des reels pour les programmes d'accélération Flat6Labs et The Dot.",
           "With the Kiarsy team, I made the Season 26 campaign film and reels for the Flat6Labs and The Dot accelerator programmes."),
    facts=[],
    blocks=[
        (("De l'idée au mixage", "From idea to final mix"),
         ("Pour chaque vidéo, un angle et un récit écrits avec l'équipe, puis la sélection des rushs, le rythme et les ralentis sur les produits, les textes animés et l'étalonnage, enfin la voix off, la musique et le mixage adaptés à chaque plateforme.",
          "For each video: an angle and a story written with the team, then picking the footage, pacing and product slow-motion, animated type and grading, and finally voice-over, music and a mix suited to each platform."),
         "videos:kiarsy-s26,kiarsy-dot,kiarsy-f6"),
    ],
    tools=["Premiere Pro", "After Effects", "ElevenLabs"],
),
"the-bakers": dict(
    color="ar", logo="img:bakers-logo",
    title="The Bakers", role=("Customer Relationship & Social Media Manager", "Customer Relationship & Social Media Manager"),
    when=("Nov. 2021 – avr. 2022 · AEA Distribution, Tunisie", "Nov 2021 – Apr 2022 · AEA Distribution, Tunisia"), site=None,
    intro=("J'ai lancé sur les réseaux sociaux les biscuits The Bakers (Huligan, Krambals), distribués en Tunisie par AEA, et aidé les magasins à les vendre.",
           "I launched The Bakers biscuits (Huligan, Krambals), distributed in Tunisia by AEA, on social media, and helped stores sell them."),
    facts=[],
    blocks=[
        (("Contenu et shootings", "Content and shoots"),
         ("J'ai organisé et photographié les shootings culinaires, dont une séquence en stop motion où les biscuits sortent du paquet un par un, puis créé les visuels, les reels, les fiches produits et la PLV pour les magasins. Je suivais les retours des partenaires dans le CRM et dans Power BI.",
          "I organised and shot the food photography, including a stop-motion sequence where the crackers leave the pack one by one, then created the visuals, reels, product sheets and point-of-sale material for stores. I tracked partner feedback in the CRM and in Power BI."),
         "videos:bk-stop|imgs-s:bk-c1,bk-c2,bk-c3,bk-c4,bk-s1,bk-s4,bk-s6,bk-s8"),
    ],
    links=[("https://www.facebook.com/reel/1727260074276058", "Reel 1"), ("https://www.facebook.com/reel/300479065132788", "Reel 2"),
           ("https://www.facebook.com/reel/3112597702349115", "Reel 3"), ("https://www.facebook.com/reel/311556353754653", "Reel 4")],
    tools=["Photoshop", "Illustrator", "Premiere Pro", "Power BI", "Excel"],
),
"hes-so": dict(
    color="hs", logo="img:hesso-logo", logo_wide=True,
    title=("MSc HES-SO", "MSc HES-SO"), role=("Business Administration, orientation Prospective", "Business Administration, Strategic Foresight"),
    when=("Sept. 2023 – sept. 2026", "Sep 2023 – Sep 2026"), site=None,
    intro=("Un master en prospective : anticiper les changements d'un marché et bâtir une stratégie sur plusieurs futurs possibles. J'y ai suivi l'E-Business et la Business Intelligence, obtenu deux certifications Dataiku, créé une marque en binôme et terminé par un mémoire sur l'IA générative.",
           "A master's in strategic foresight: anticipating market shifts and building strategy on several possible futures. I took E-Business and Business Intelligence, earned two Dataiku certifications, built a brand in a pair and finished with a thesis on generative AI."),
    facts=[("4,9/6", ("moyenne générale · 90 ECTS", "overall average · 90 ECTS")),
           ("5,5", ("en E-Business", "in E-Business")),
           ("5,4", ("note du mémoire", "thesis grade"))],
    blocks=[
        (("Moka Matcha · une marque créée de zéro", "Moka Matcha · a brand built from scratch"),
         ("Projet de master mené en binôme en 2025 : positionnement, récit de marque, logo, univers visuel, concepts de packaging et prototype de site pour une marque de café de spécialité et de matcha.",
          "A master's project run in a pair in 2025: positioning, brand story, logo, visual world, packaging concepts and a website prototype for a specialty coffee and matcha brand."),
         "imgs-s:mm-logo,mm-coffee,mm-matcha"),
        (("Certifications Dataiku", "Dataiku certifications"),
         ("Deux certifications obtenues en novembre 2023, en préparation des données et en machine learning : ML Practitioner et Core Designer.",
          "Two certifications earned in November 2023, in data preparation and machine learning: ML Practitioner and Core Designer."),
         "certs:dataiku"),
        (("Le mémoire de master", "The master's thesis"),
         ("Pourquoi les PME suisses de l'e-commerce peinent à adopter l'IA générative, et quatre futurs possibles pour 2040. Note : 5,4/6.",
          "Why Swiss e-commerce SMEs struggle to adopt generative AI, and four possible futures for 2040. Grade: 5.4/6."),
         "goto:recherche"),
    ],
    tools=["Dataiku", "Excel", "ATLAS.ti"],
),
"recherche": dict(
    color="re", logo="img:hesso-logo", logo_wide=True,
    title=("Mémoire de Master", "Master's thesis"), role=("HES-SO · orientation Prospective", "HES-SO · Strategic Foresight"),
    when=("Août 2026 · note 5,4/6", "August 2026 · grade 5.4/6"), site=None,
    intro=("<i>Generative AI Adoption in Swiss E-Commerce SMEs: Drivers, Barriers, and Foresight Scenarios Toward 2040.</i> Beaucoup de PME suisses de l'e-commerce s'intéressent à l'IA générative sans réussir à l'intégrer. J'ai cherché pourquoi, et vers quels futurs cela peut mener. Sous la direction du Dr Kazem Haki.",
           "<i>Generative AI Adoption in Swiss E-Commerce SMEs: Drivers, Barriers, and Foresight Scenarios Toward 2040.</i> Many Swiss e-commerce SMEs are interested in generative AI but fail to integrate it. I looked at why, and at the futures this could lead to. Supervised by Dr Kazem Haki."),
    facts=[("12", ("entretiens avec des PME, prestataires et experts", "interviews with SMEs, providers and experts")),
           ("43", ("signaux faibles analysés", "weak signals analysed")),
           ("4", ("scénarios pour 2040", "scenarios for 2040")),
           ("7", ("recommandations testées sur chaque scénario", "recommendations tested against each scenario"))],
    blocks=[
        (("La méthode", "The method"),
         ("Des entretiens semi-directifs codés dans ATLAS.ti, croisés avec 43 signaux faibles, lus à travers le cadre TOE, puis la méthode des scénarios de Van der Heijden : deux incertitudes clés, l'intégration de l'IA dans les processus et l'environnement réglementaire, donnent quatre futurs.",
          "Semi-structured interviews coded in ATLAS.ti, cross-checked with 43 weak signals, read through the TOE framework, then Van der Heijden's scenario method: two key uncertainties, AI integration in processes and the regulatory environment, give four futures."),
         "scen"),
    ],
    links=[("assets/cv/Imen_Ketata_Master_Thesis_2026.pdf", ("Lire le mémoire (PDF)", "Read the thesis (PDF)")),
           ("assets/cv/Imen_Ketata_Scenario_Narratives.pdf", ("Les 4 récits de scénarios (PDF)", "The 4 scenario stories (PDF)"))],
    tools=["ATLAS.ti", "Overleaf", "Excel"],
),
}

VIDEO_CAPTIONS = {
    "ps-story": ("Récit animé · El Jem", "Animated story · El Jem"),
    "ps-closerie": ("Rendez-vous à La Closerie", "Meet-up at La Closerie"),
    "ps-bts": ("Coulisses · préparation des coffrets", "Behind the scenes · packing boxes"),
    "ps-ou": ("Où trouver nos coffrets", "Where to find our boxes"),
    "ps-clients": ("Vos moments en famille", "Your family moments"),
    "ps-crm-demo": ("Notre outil de gestion · démo (données fictives)", "Our management tool · demo (sample data)"),
    "bp-qoqa": ("Reel QoQa × Beauty-Pass", "QoQa × Beauty-Pass reel"),
    "bp-geneve": ("Reel · guide beauté Genève", "Reel · Geneva beauty guide"),
    "lr-atelier": ("Au cœur de l'atelier", "Inside the workshop"),
    "lr-devis": ("Demander un devis sur le site, sur téléphone", "Requesting a quote on the site, on a phone"),
    "lr-motion": ("Reel motion · la gamme en 40 secondes", "Motion reel · the range in 40 seconds"),
    "ps-asllema": ("Story · Petit Savoir sur Asllema", "Story · Petit Savoir on Asllema"),
    "bk-stop": ("Stop motion · Krambals, photo par photo", "Stop motion · Krambals, shot frame by frame"),
    "kiarsy-s26": ("Film de campagne · Season 26", "Campaign film · Season 26"),
    "kiarsy-dot": ("Reel · The Dot", "Reel · The Dot"),
    "kiarsy-f6": ("Reel · Flat6Labs", "Reel · Flat6Labs"),
}

SCENARIOS = [
    ("s1", "S1", "The Agent Economy", ("Des agents IA gèrent catalogue, prix et campagnes ; l'équipe ne traite que les exceptions.", "AI agents run catalogue, pricing and campaigns; the team only handles exceptions.")),
    ("s2", "S2", "Trust Infrastructure", ("La certification devient un ticket d'entrée exigé par les partenaires.", "Certification becomes an entry ticket demanded by partners.")),
    ("s3", "S3", "Human at the Core", ("L'IA prépare le terrain, la relation client reste humaine.", "AI prepares the ground; customer relationships stay human.")),
    ("s4", "S4", "Rebuilding Trust", ("Une adoption rapide sans gouvernance déclenche une crise de confiance.", "Fast adoption without governance triggers a trust crisis.")),
]

SKILLS = [
    (("Marketing & contenu", "Marketing & content"), "ps",
     ("Stratégie réseaux sociaux, carrousels, reels, campagnes d'influence, articles SEO.", "Social strategy, carousels, reels, influencer campaigns, SEO articles.")),
    (("Identité & design", "Identity & design"), "ki",
     ("Logos, packaging, chartes graphiques, visuels pour les réseaux, supports print.", "Logos, packaging, brand guidelines, social visuals, print.")),
    (("Vente & partenariats", "Sales & partnerships"), "bp",
     ("Prospection B2B, présentation de l'offre, onboarding de partenaires, prix par canal.", "B2B prospecting, pitching, partner onboarding, pricing by channel.")),
    (("Données & IA", "Data & AI"), "lr",
     ("Suivi des KPI dans Power BI et Excel, agents IA qui automatisent les tâches répétitives. Je cherche où l'IA peut vraiment aider une entreprise : repérer les étapes qui font perdre du temps, les simplifier, et libérer l'équipe pour ce qui compte.", "KPI tracking in Power BI and Excel, AI agents that automate repetitive work. I look for where AI can truly help a business: spotting the steps that waste time, simplifying them, and freeing the team for what matters.")),
]

TOOLS = [
    (("Création", "Creative"), ["Photoshop", "Illustrator", "Premiere Pro", "After Effects", "Canva"]),
    (("Marketing & web", "Marketing & web"), ["WordPress", "Rank Math", "Google Analytics", "Search Console", "Meta Ads", "LinkedIn Ads"]),
    (("Données", "Data"), ["Excel (avancé)", "Power BI", "R", "Dataiku", "ATLAS.ti"]),
    (("IA", "AI"), ["Claude", "ChatGPT", "Gemini", "Kling", "ElevenLabs"]),
    (("Bureautique", "Office"), ["Word", "PowerPoint", "Outlook", "SharePoint", "Google Workspace", "Notion"]),
]

LANGS = [(("Français", "French"), "C2", 1.0), (("Anglais", "English"), "C2", 1.0),
         (("Arabe", "Arabic"), ("Langue maternelle", "Native"), 1.0), (("Allemand", "German"), ("A1, en cours", "A1, learning"), .22)]

CERTS = {
    "dataiku": [("Dataiku_ML_Practitioner_2023", "ML Practitioner"), ("Dataiku_Core_Designer_2023", "Core Designer")],
}

FLOWS = {
    "bp": [
        (("Prospection", "Prospecting"), ("Je repère les instituts canton par canton et je qualifie chaque piste.", "I find salons canton by canton and qualify every lead.")),
        (("Premier contact", "First contact"), ("E-mail personnalisé, présentation de l'offre, relances suivies jusqu'à la réponse.", "Personalised e-mail, pitch of the offer, follow-ups until I get an answer.")),
        (("Signature", "Signing"), ("Le formulaire du partenaire devient la source unique : ses infos ne sont saisies qu'une fois.", "The partner's form becomes the single source: details are entered only once.")),
        (("Mise en ligne", "Go live"), ("Les agents préparent en parallèle la fiche SEO, le carrousel, la base et le dossier ; je relis et je valide.", "Agents prepare the SEO listing, carousel, database and file in parallel; I review and sign off.")),
    ],
    "lr": [
        (("Demande sur le site", "Request on the site"), ("Le client choisit ses pièces et ses quantités, puis envoie sa demande.", "The customer picks parts and quantities, then sends the request.")),
        (("Alerte sur la plateforme", "Alert on the platform"), ("La demande apparaît aussitôt sur la plateforme de gestion.", "The request pops up straight away on the management platform.")),
        (("Prix calculés", "Prices calculated"), ("Les prix de chaque pièce sont déjà renseignés, sans saisie.", "Each part's price is already filled in, no typing.")),
        (("Devis généré", "Quote generated"), ("Le devis est généré automatiquement, puis suivi jusqu'à la commande.", "The quote is generated automatically, then tracked to the order.")),
    ],
}

# Logos shown on the professional project tiles
LOGOS = {
    "beauty-pass": "svg:beautypass", "petit-savoir": "img:ps-wordmark", "le-raccordement": "img:lr-logo",
    "alpen-health": "svg:alpen", "kiarsy": "img:kiarsy-logo", "the-bakers": "img:bakers-logo",
    "brandsroom": "img:br-logo",
    "hes-so": "img:hesso-logo", "recherche": "img:hesso-logo",
    "ihec": "img:logo-ihec", "almeria": "img:logo-ual",
    "enactus": "img:logo-enactus", "leo": "img:logo-leo", "smart": "img:logo-leo-alpha", "acts": "img:logo-acts",
    "ha": "img:logo-ha", "bovine": "img:logo-bovine",
}

# Brand colours used when a project tile is hovered (background, text)
BRAND = {
    "petit-savoir": ("#f2d489", "#2b1d05"), "beauty-pass": ("#e86aa6", "#fff"), "le-raccordement": ("#7dbb42", "#fff"),
    "alpen-health": ("#1e3a5f", "#fff"), "kiarsy": ("#e6d8bf", "#2c2418"), "the-bakers": ("#e4471f", "#fff"),
    "brandsroom": ("#7fd3dc", "#10282b"), "bovine": ("#8a3b22", "#fff"), "ha": ("#c0603a", "#fff"),
}

# All certificates, shown together at the bottom of the page (watermarked images only)
CERT_ALL = [
    ("HES-SO_Diplome_Master_2026", ("Master of Science en Business Administration", "Master of Science in Business Administration"), "HES-SO · 2026"),
    ("HES-SO_Bulletin_de_notes_2026", ("Bulletin de notes du Master", "Master's transcript of grades"), "HES-SO · 2026"),
    ("HES-SO_Supplement_au_diplome_2026", ("Supplément au diplôme de Master", "Master's diploma supplement"), "HES-SO · 2026"),
    ("Diplome_Licence_Marketing_IHEC_Sfax_2023", ("Licence en sciences de gestion, Marketing", "Bachelor in Management, Marketing"), "IHEC Sfax · 2023"),
    ("Dataiku_ML_Practitioner_2023", ("Dataiku ML Practitioner", "Dataiku ML Practitioner"), "Dataiku · 2023"),
    ("Dataiku_Core_Designer_2023", ("Dataiku Core Designer", "Dataiku Core Designer"), "Dataiku · 2023"),
    ("Enactus_Tunisia_Attestation_2023", ("Attestation Enactus Tunisia", "Enactus Tunisia certificate"), "Enactus · 2023"),
    ("Orange_Digital_Center_UX_UI_2022", ("UX/UI Design", "UX/UI Design"), "Orange Digital Center · 2022"),
    ("Enactus_IHEC_Sfax_Attestation_activite", ("Attestation d'activité Enactus", "Enactus activity certificate"), "Enactus IHEC Sfax"),
    ("Leo_Club_Sfax_Mediterranee_Alpha_Affiliation_2019", ("Affiliation Leo Club Alpha", "Leo Club Alpha membership"), "Leo Club · 2019"),
    ("Leo_Mediterranee_Alpha_Remerciement", ("Certificat de remerciement", "Certificate of appreciation"), "Leo Club Méditerranée Alpha"),
    ("Leo_Club_Sfax_Mediterranee_Affiliation_2018", ("Affiliation Leo Club", "Leo Club membership"), "Leo Club · 2018"),
    ("ACTS_Lettre_de_remerciement_2017", ("Lettre de remerciement", "Letter of thanks"), "ACTS · 2017"),
]
