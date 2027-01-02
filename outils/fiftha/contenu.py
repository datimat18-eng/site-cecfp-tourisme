"""Contenu du site FIFTHA 2027.

Source : Dossier de présentation FIFTHA 2027 (mise à jour du 2 janvier 2027) et
Bilan officiel FIFTHA 2026. Après modification : python3 outils/fiftha/generer.py
Seuls les partenaires indiqués « acquis » dans le dossier sont affichés.
"""
BASE = "https://www.cecfp-tourisme.com/fiftha/"
CHEMIN = "/fiftha/"
LIEU_COMPLET = "Hôtel Président, Yamoussoukro, Côte d'Ivoire"
CSP = ("default-src 'self'; img-src 'self' data: blob:; style-src 'self'; script-src 'self'; font-src 'self'; "
       "connect-src 'self'; form-action 'self'; base-uri 'self'; object-src 'none'")
NAV_ANCIEN = [("programme", "programme"), ("partenaires", "partenaires"), ("bilan", "edition-2026"),
       ("actu", "actualites"), ("infos", "infos-pratiques"), ("presse", "presse")]

FR = {
 "nom_long": "Forum International de la Formation Touristique et Hôtelière en Afrique",
 "saut": "Aller au contenu", "menu": "Menu", "inscrire": "Je m'inscris",
 "bandeau": "2ᵉ édition · 27, 28 et 29 mai 2027 · Hôtel Président, Yamoussoukro",
 "nav": {"programme": "Programme", "partenaires": "Partenaires", "bilan": "Édition 2026", "infos": "Infos pratiques",
         "presse": "Presse & kit", "actu": "Actualités", "documents": "Documents", "badge": "Mon visuel « J'y serai »", "liens": "Tous les liens", "confid": "Confidentialité"},
 "contact": "Contact", "commissariat": "Commissariat Général du FIFTHA", "explorer": "Explorer", "porteurs": "Porté par",
 "patronage": "Sous le Patronage de Monsieur le Ministre du Tourisme et des Loisirs de Côte d'Ivoire",
 "maj": "Programme prévisionnel, mis à jour le 2 janvier 2027", "partager": "Partager :",
 "partage_texte": "FIFTHA 2027, 27-29 mai à Yamoussoukro : gastronomie, tourisme culturel et formation.",
 "meta": {
  "accueil": ("FIFTHA 2027 · Yamoussoukro, 27-29 mai | Forum de la formation touristique et hôtelière en Afrique", "2e édition du FIFTHA à Yamoussoukro, 27-29 mai 2027 : gastronomie, tourisme culturel africain, formation, emploi et investissement. 800 participants visés, 12 pays."),
  "programme": ("Programme FIFTHA 2027 : 3 jours à Yamoussoukro", "Conférences, panels, démonstrations de chefs, concours culinaire inter-écoles, espace emploi et stages, Trophées FIFTHA."),
  "inscription": ("Inscription FIFTHA 2027", "Pré-inscrivez-vous au FIFTHA 2027 : participant, école, partenaire, exposant, intervenant, presse."),
  "partenaires": ("Devenir partenaire du FIFTHA 2027", "Partenaire officiel, Or, Argent, site hôte, transporteur, média : rejoignez le forum africain de la formation hôtelière."),
  "bilan": ("FIFTHA 2026 : le bilan de la 1re édition", "Plus de 500 participants, 8 pays, 3 panels et la Déclaration d'Abidjan 2026."),
  "infos": ("Venir au FIFTHA 2027 à Yamoussoukro", "Lieu, accès, séjour, visa et lettre d'invitation pour le FIFTHA 2027."),
  "presse": ("Presse et kit de communication FIFTHA 2027", "Communiqué, visuels officiels à télécharger et accréditation presse."),
  "badge": ("J'y serai ! Créez votre visuel FIFTHA 2027", "Créez et partagez votre visuel « J'y serai » pour le FIFTHA 2027."),
  "liens": ("FIFTHA 2027 : tous les liens", "Inscription, programme, partenariat, WhatsApp : tout le FIFTHA 2027 en une page."),
  "confid": ("Confidentialité | FIFTHA 2027", "Protection des données personnelles des inscrits au FIFTHA 2027."),
 },
 "jours": [
  {"date": "Jeudi 27 mai", "titre": "Patrimoine et identités culinaires", "points": ["Ouverture officielle", "Conférence inaugurale", "Panel 1 : gastronomie et tourisme culturel", "Démonstrations de chefs", "Dîner de gala"]},
  {"date": "Vendredi 28 mai", "titre": "Former autrement aux métiers du goût", "points": ["Panel 2 : pédagogie, numérique et alternance", "Ateliers pratiques", "Rencontres B2B", "Finale du concours culinaire inter-écoles"]},
  {"date": "Samedi 29 mai", "titre": "Emploi, investissement et mobilité", "points": ["Panel 3", "Espace emploi et stages", "Signature des conventions", "Déclaration de Yamoussoukro", "Cérémonie des Trophées FIFTHA et clôture"]},
 ],
 "calendrier": [("2 déc. 2026", "Conseil de l'AMFORHT : choix de fin mai 2027"), ("Janvier 2027", "Lancement officiel et conférence de presse"), ("Janv. – mars 2027", "Programme définitif"), ("Avril 2027", "Inscriptions, logistique et accréditations"), ("27 – 29 mai 2027", "FIFTHA 2027 à Yamoussoukro")],
 "partenaires": [("AMFORHT", "Co-porteur"), ("Cabinet CECFP", "Co-porteur, appui technique"), ("Ministère du Tourisme et des Loisirs", "Patronage"), ("ONU Tourisme", "Partenaire"), ("Région Île-de-France", "Partenaire"), ("Université Sorbonne Paris Nord", "Partenaire"), ("AMFORHT Côte d'Ivoire", "Partenaire")],
 "accueil": {
  "sur": "Forum International de la Formation Touristique et Hôtelière en Afrique · 2ᵉ édition",
  "theme": "« La gastronomie et le tourisme culturel africain, leviers de développement et d'identité »",
  "dates": "27 – 29 mai 2027", "lieu": "Hôtel Président · Yamoussoukro, Côte d'Ivoire",
  "devenir": "Devenir partenaire", "fini": "Le FIFTHA 2027 a commencé !", "rebours": "Compte à rebours", "u": ["jours", "heures", "min", "sec"],
  "google": "Ajouter à Google Agenda", "ics": "Outlook / iPhone (.ics)", "alt": "L'Afrique, la gastronomie et l'hospitalité réunies au FIFTHA",
  "chiffres": [("800", "participants visés"), ("12", "pays"), ("3", "jours"), ("25", "intervenants visés"), ("15", "écoles au concours"), ("300", "jeunes à l'espace emploi et stages")],
  "t_actu": "Actualités", "voir_actu": "Toutes les actualités et la revue de presse", "s_pourquoi": "Pourquoi le FIFTHA", "t_pourquoi": "Le forum africain qui relie formation, industrie et financement",
  "bref": "Après plus de 500 participants à Abidjan en 2026, le FIFTHA s'installe à Yamoussoukro, ville retenue par le Conseil d'Administration de l'AMFORHT.",
  "pourquoi": [("Emploi", "La FENITOURCI recense plus de 16 000 emplois vacants faute de candidats formés."), ("Formation", "Un triple écart chez les jeunes diplômés : technique, comportemental et linguistique."), ("Financement", "La formation repose surtout sur les frais de scolarité."), ("Identité", "Gastronomie et culture africaines, des leviers d'attractivité encore sous-exploités.")],
  "s_publics": "Pour qui", "t_publics": "Votre place au FIFTHA",
  "publics": [("Écoles et instituts", "Concours culinaire, alternance, mobilité et conventions avec les entreprises."), ("Étudiants et jeunes diplômés", "Espace emploi et stages, ateliers, rencontres avec les recruteurs."), ("Hôteliers et restaurateurs", "Recruter, former vos équipes et nouer des partenariats en B2B."), ("Institutions", "Construire les politiques de formation et suivre les recommandations."), ("Investisseurs et financeurs", "Identifier des projets et les modèles de financement de la formation."), ("Chefs et médias", "Démonstrations, patrimoine culinaire et couverture de l'événement.")],
  "s_prog": "Programme prévisionnel", "t_prog": "Trois journées à Yamoussoukro", "voir_prog": "Voir le programme complet",
  "t_cal": "La route vers le FIFTHA 2027", "s_part": "Ils sont engagés", "t_part": "Partenaires et soutiens", "voir_part": "Rejoindre les partenaires",
  "t_faq": "Questions fréquentes", "t_lettre": "Restez informé", "lettre": "Recevez le programme définitif, les intervenants et l'ouverture des inscriptions.",
 },
 "faq": [
  ("Quand et où se tient le FIFTHA 2027 ?", "Du jeudi 27 au samedi 29 mai 2027, à l'Hôtel Président de Yamoussoukro, en Côte d'Ivoire."),
  ("Comment s'inscrire ?", "Remplissez le formulaire de pré-inscription. Le Commissariat Général vous confirmera ensuite les modalités."),
  ("L'inscription est-elle payante ?", "Les modalités de participation seront communiquées par le Commissariat Général. La pré-inscription en ligne ne demande aucun paiement."),
  ("Mon école peut-elle participer au concours culinaire ?", "Oui : choisissez le profil « École » dans le formulaire. 15 écoles sont attendues au concours inter-écoles."),
  ("Puis-je obtenir une lettre d'invitation pour mon visa ?", "Oui, choisissez le profil « Lettre d'invitation (visa) » dans le formulaire."),
 ],
 "programme": {"titre": "Programme prévisionnel", "chapo": "Du 27 au 29 mai 2027 à l'Hôtel Président de Yamoussoukro.",
  "note": "Les horaires et les intervenants seront publiés avec le programme définitif.", "t_disp": "Le dispositif",
  "dispositif": [("Plénière", "800 places"), ("Démonstrations", "Une cuisine de démonstration"), ("Exposition", "Un village d'exposition"), ("B2B", "Un espace de rencontres d'affaires et des ateliers")],
  "t_obj": "Nos objectifs", "objectifs": ["Valoriser les patrimoines culinaires et culturels africains et les métiers de bouche.", "Rapprocher écoles, entreprises, investisseurs et pouvoirs publics.", "Développer la mobilité et les certifications internationales.", "Suivre les quatre recommandations de la Déclaration d'Abidjan 2026."],
  "t_concours": "Concours, Trophées et appel à intervenants", "concours": "Le concours culinaire inter-écoles et les Trophées FIFTHA distinguent les lauréats et les pionniers de la formation.",
  "b_concours": "Inscrire mon école", "b_interv": "Proposer une intervention"},
 "form": {"profil": "Vous venez comme", "profils": [("participant", "Participant"), ("ecole", "École (concours, délégation)"), ("partenaire", "Partenaire / sponsor"), ("exposant", "Exposant"), ("intervenant", "Intervenant"), ("presse", "Presse / média"), ("invitation", "Lettre d'invitation (visa)"), ("contact", "Autre demande")],
  "nom": "Nom et prénom(s)", "email": "E-mail", "tel": "Téléphone / WhatsApp", "org": "Entreprise, école ou institution", "fonction": "Fonction ou statut", "pays": "Pays", "ville": "Ville",
  "niveau": "Niveau de partenariat", "niveaux": ["Partenaire officiel", "Partenaire Or", "Partenaire Argent", "Site hôte", "Transporteur officiel", "Média et en nature"],
  "media": "Nom du média", "sujet": "Sujet proposé", "candidats": "Nombre de candidats au concours", "passeport": "Nom exact figurant sur le passeport (ne pas indiquer le numéro)",
  "sexe": "Sexe", "sexes": ["Femme", "Homme"], "connu": "Comment avez-vous entendu parler du FIFTHA ?", "canaux": ["Réseaux sociaux", "WhatsApp", "Mon école ou mon entreprise", "Un proche ou un collègue", "Presse", "Courrier officiel", "Autre"], "t_jours": "Jours de participation", "jours": ["Jeudi 27", "Vendredi 28", "Samedi 29"], "message": "Message",
  "consent": "J'accepte que mes informations soient utilisées pour gérer ma demande et me contacter au sujet du FIFTHA. Voir", "consent_lettre": "J'accepte de recevoir les informations du FIFTHA par e-mail.",
  "image": "J'autorise l'utilisation de mon image (photos et vidéos du forum) sur les supports du FIFTHA. (facultatif)",
  "envoyer": "Envoyer ma demande", "abonner": "Je m'abonne", "ok": "Merci, votre demande est enregistrée. Référence :", "ko": "L'envoi n'a pas abouti. Vérifiez les champs, ou écrivez à info.fiftha@gmail.com."},
 "inscription": {"titre": "Inscription", "chapo": "Un seul formulaire pour participer, exposer, soutenir ou couvrir le FIFTHA 2027.", "note": "Aucun paiement n'est demandé sur ce formulaire. * Champs obligatoires.",
  "merci": "Merci !", "merci_t": "Votre demande est enregistrée. Le Commissariat Général vous contactera.", "retour": "Retour à l'accueil"},
 "pp": {"titre": "Devenir partenaire", "chapo": "Associez votre marque au forum africain de la formation touristique et hôtelière.",
  "raisons": [("Visibilité", "Plénière, stands, supports et communication avant, pendant et après le forum."), ("Rencontres", "Décideurs publics, écoles, hôteliers, investisseurs de plusieurs pays."), ("Impact", "Une contribution concrète à l'emploi des jeunes et à la professionnalisation du secteur.")],
  "t_offres": "Les niveaux de partenariat", "choisir": "Choisir", "montants": "Montants précisés dans le dossier de sponsoring, après validation du budget par l'AMFORHT.",
  "offres": [("Partenaire officiel", "Naming d'une journée ou d'un panel, prise de parole en plénière, stand premium, 10 places protocolaires."), ("Partenaire Or", "Parrainage du concours culinaire ou du dîner de gala, stand, 6 places."), ("Partenaire Argent", "Logo sur les supports, stand, 3 places."), ("Site hôte", "Statut dédié, prise de parole, stand, places protocolaires."), ("Transporteur officiel", "Statut dédié, prise de parole, stand, places protocolaires."), ("Média et en nature", "Visibilité en échange de services : diffusion, hébergement, transport, produits.")],
  "t_kit": "Relayez le FIFTHA sur votre site", "kit": "Copiez ce code sur votre site : la bannière renvoie vers le site officiel.", "copier": "Copier le code", "copie": "Code copié ✓"},
 "bilan": {"video_legende": "Intervention du Commissaire Général du FIFTHA lors d'un panel de la 1ʳᵉ édition, à Abidjan.", "titre": "FIFTHA 2026", "chapo": "1ʳᵉ édition, 13 au 15 mai 2026 à Abidjan : « Former autrement pour répondre aux mutations du marché touristique africain ».",
  "chiffres": [("500+", "participants"), ("8", "pays"), ("15", "panélistes"), ("3", "panels"), ("8+", "établissements"), ("4", "recommandations")],
  "pays": "Côte d'Ivoire · Bénin · Burkina Faso · Cameroun · Congo · France · Mali · Togo", "t_galerie": "En images", "t_affiches": "Les affiches de la 1ʳᵉ édition", "t_videos": "En vidéo",
  "t_jours": "Trois temps forts", "journees": [("13 mai · Abidjan", "Ouverture officielle, keynote de Mme Hamida REZEG et trois panels."), ("14 mai · Yamoussoukro", "Basilique Notre-Dame de la Paix, lac aux crocodiles sacrés, établissements hôteliers et lycée hôtelier."), ("15 mai · Abidjan", "Mise en réseau, rencontres institutionnelles et principe d'une 2ᵉ édition.")],
  "t_panels": "Les enseignements des panels", "panels": [("Financer la formation", "Modèles public-privé pertinents mais peu déployés ; l'investissement à impact reste une opportunité."), ("Réinventer la pédagogie", "L'humain précède la technologie ; l'alternance favorise l'insertion ; les compétences digitales sont attendues."), ("Former des talents mobiles", "Formaliser la relation école-entreprise et lever les freins à la mobilité.")],
  "t_reco": "La Déclaration d'Abidjan", "reco": [("Financement régional", "Créer à l'UEMOA un véhicule dédié à la formation hôtelière."), ("Instance de dialogue", "Co-construire en Côte d'Ivoire les référentiels de compétences."), ("Financer là où c'est nécessaire", "Équipements, formateurs, attractivité des métiers."), ("Partenariat international", "Jumelages de lycées hôteliers, échanges d'enseignants, mobilité.")],
  "citation": "« L'éducation et le développement des compétences sont des priorités stratégiques pour l'ONU Tourisme et des fondations essentielles à la croissance durable du secteur touristique, en particulier en Afrique. »",
  "auteur": "M. Ion VILCU, Directeur des Membres Affiliés, ONU Tourisme"},
 "infos": {"titre": "Infos pratiques", "chapo": "Préparez votre venue à Yamoussoukro, capitale politique de la Côte d'Ivoire.", "alt": "Yamoussoukro, sa basilique et ses palmiers",
  "cartes": [("Le lieu", "Hôtel Président, Yamoussoukro. Plénière, ateliers, démonstrations et village d'exposition."), ("Accès", "Yamoussoukro est à environ 240 km d'Abidjan, soit environ 3 heures par la route. L'aéroport d'accès international est Abidjan."), ("Visa", "Les formalités dépendent de votre nationalité. Vérifiez-les auprès de l'ambassade de Côte d'Ivoire ; une lettre d'invitation peut être demandée."), ("Hébergement", "Les solutions d'hébergement seront communiquées aux inscrits."), ("À découvrir", "La Basilique Notre-Dame de la Paix et le lac aux caïmans."), ("Santé", "Renseignez-vous sur les vaccinations exigées, notamment la fièvre jaune.")],
  "carte": "Ouvrir la carte", "visa_b": "Demander une invitation"},
 "presse": {"titre": "Presse et kit de communication", "chapo": "Journalistes, partenaires, écoles : relayez le FIFTHA 2027.", "t_comm": "En bref",
  "communique": "La 2ᵉ édition du FIFTHA, Forum International de la Formation Touristique et Hôtelière en Afrique, se tiendra du 27 au 29 mai 2027 à l'Hôtel Président de Yamoussoukro, sous le Patronage de Monsieur le Ministre du Tourisme et des Loisirs. Portée par l'AMFORHT et le Cabinet CECFP, elle vise 800 participants de 12 pays autour du thème « La gastronomie et le tourisme culturel africain, leviers de développement et d'identité ».",
  "t_kit": "Visuels officiels", "visuels": ["Flyer Afrique", "Flyer Forum", "Affiche", "Publication carrée", "Story / statut WhatsApp", "Bannière web"], "telecharger": "Télécharger", "logo": "Télécharger le logo FIFTHA", "accred": "Demander une accréditation"},
 "badge": {"titre": "J'y serai !", "chapo": "Créez votre visuel et partagez-le : chaque partage fait rayonner le FIFTHA.", "visuel": "J'Y SERAI", "dates": "27 – 29 MAI 2027 · YAMOUSSOUKRO",
  "nom": "Votre nom", "role": "Votre fonction ou organisation", "photo": "Votre photo (facultatif)", "telecharger": "Télécharger mon visuel", "partager": "Partager", "prive": "Votre photo reste sur votre appareil : elle n'est ni envoyée ni enregistrée."},
 "liens": {"chapo": "Tout le forum en une page.", "l": ["Je m'inscris", "Programme", "Créer mon visuel « J'y serai »", "Devenir partenaire", "Inscrire mon école", "Revivre 2026", "Venir à Yamoussoukro"], "qr": "Scannez pour ouvrir le site"},
 "confid": {"titre": "Confidentialité", "chapo": "Comment vos données sont traitées sur le site FIFTHA.",
  "sections": [("Responsable du traitement", "Commissariat Général du FIFTHA, info.fiftha@gmail.com."), ("Données collectées", "Les informations que vous saisissez dans les formulaires. Aucune publicité, aucun traceur tiers, aucun cookie de mesure d'audience."), ("Finalité", "Gérer les inscriptions, demandes de partenariat, accréditations et informations liées au FIFTHA."), ("Destinataires", "L'équipe d'organisation du FIFTHA. Vos données ne sont pas vendues."), ("Conservation", "Au plus 12 mois après le forum, sauf demande de suppression de votre part."), ("Vos droits", "Accès, rectification, opposition et suppression : écrivez à info.fiftha@gmail.com. La loi ivoirienne n° 2013-450 relative à la protection des données à caractère personnel s'applique ; l'autorité compétente est l'ARTCI.")]},
}

EN = {
 "nom_long": "International Forum on Tourism and Hospitality Training in Africa",
 "saut": "Skip to content", "menu": "Menu", "inscrire": "Register",
 "bandeau": "2nd edition · 27–29 May 2027 · Hôtel Président, Yamoussoukro",
 "nav": {"programme": "Programme", "partenaires": "Partners", "bilan": "2026 edition", "infos": "Plan your visit",
         "presse": "Press & media kit", "actu": "News", "documents": "Documents", "badge": "My “I'll be there” visual", "liens": "All links", "confid": "Privacy"},
 "contact": "Contact", "commissariat": "FIFTHA General Commissioner's Office", "explorer": "Explore", "porteurs": "Organised by",
 "patronage": "Under the patronage of the Minister of Tourism and Leisure of Côte d'Ivoire",
 "maj": "Provisional programme, updated 2 January 2027", "partager": "Share:",
 "partage_texte": "FIFTHA 2027, 27-29 May in Yamoussoukro: gastronomy, cultural tourism and training.",
 "meta": {
  "accueil": ("FIFTHA 2027 · Yamoussoukro, 27-29 May | Africa's tourism and hospitality training forum", "2nd FIFTHA in Yamoussoukro, 27-29 May 2027: African gastronomy, cultural tourism, training, jobs and investment. 800 delegates targeted from 12 countries."),
  "programme": ("FIFTHA 2027 programme: 3 days in Yamoussoukro", "Keynotes, panels, chef demonstrations, inter-school culinary competition, jobs and internships area, FIFTHA Awards."),
  "inscription": ("Register for FIFTHA 2027", "Pre-register as a delegate, school, partner, exhibitor, speaker or journalist."),
  "partenaires": ("Partner with FIFTHA 2027", "Official, Gold, Silver, host site, carrier and media partnerships."),
  "bilan": ("FIFTHA 2026: first edition review", "Over 500 delegates, 8 countries, 3 panels and the 2026 Abidjan Declaration."),
  "infos": ("Getting to FIFTHA 2027 in Yamoussoukro", "Venue, access, accommodation, visa and invitation letter."),
  "presse": ("FIFTHA 2027 press and media kit", "Press summary, official visuals and press accreditation."),
  "badge": ("I'll be there! Create your FIFTHA 2027 visual", "Create and share your FIFTHA 2027 visual."),
  "liens": ("FIFTHA 2027: all links", "Registration, programme, partnership and WhatsApp on one page."),
  "confid": ("Privacy | FIFTHA 2027", "How FIFTHA 2027 handles personal data."),
 },
 "jours": [
  {"date": "Thursday 27 May", "titre": "Culinary heritage and identities", "points": ["Official opening", "Inaugural lecture", "Panel 1: gastronomy and cultural tourism", "Chef demonstrations", "Gala dinner"]},
  {"date": "Friday 28 May", "titre": "New ways to train for food professions", "points": ["Panel 2: teaching, digital and work-study", "Hands-on workshops", "B2B meetings", "Inter-school culinary competition final"]},
  {"date": "Saturday 29 May", "titre": "Jobs, investment and mobility", "points": ["Panel 3", "Jobs and internships area", "Signing of agreements", "Yamoussoukro Declaration", "FIFTHA Awards ceremony and closing"]},
 ],
 "calendrier": [("2 Dec 2026", "AMFORHT Board: end of May 2027 chosen"), ("January 2027", "Official launch and press conference"), ("Jan – Mar 2027", "Final programme"), ("April 2027", "Registration, logistics and accreditation"), ("27 – 29 May 2027", "FIFTHA 2027 in Yamoussoukro")],
 "partenaires": [("AMFORHT", "Co-organiser"), ("Cabinet CECFP", "Co-organiser, technical support"), ("Ministry of Tourism and Leisure", "Patronage"), ("UN Tourism", "Partner"), ("Île-de-France Region", "Partner"), ("Université Sorbonne Paris Nord", "Partner"), ("AMFORHT Côte d'Ivoire", "Partner")],
 "accueil": {
  "sur": "International Forum on Tourism and Hospitality Training in Africa · 2nd edition",
  "theme": "“African gastronomy and cultural tourism, drivers of development and identity”",
  "dates": "27 – 29 May 2027", "lieu": "Hôtel Président · Yamoussoukro, Côte d'Ivoire",
  "devenir": "Become a partner", "fini": "FIFTHA 2027 has started!", "rebours": "Countdown", "u": ["days", "hours", "min", "sec"],
  "google": "Add to Google Calendar", "ics": "Outlook / iPhone (.ics)", "alt": "Africa, gastronomy and hospitality at FIFTHA",
  "chiffres": [("800", "delegates targeted"), ("12", "countries"), ("3", "days"), ("25", "speakers targeted"), ("15", "schools competing"), ("300", "young people in the jobs area")],
  "t_actu": "News", "voir_actu": "All news and press coverage", "s_pourquoi": "Why FIFTHA", "t_pourquoi": "The African forum connecting training, industry and finance",
  "bref": "After more than 500 delegates in Abidjan in 2026, FIFTHA moves to Yamoussoukro, the city chosen by the AMFORHT Board.",
  "pourquoi": [("Jobs", "FENITOURCI reports over 16,000 vacancies for lack of trained candidates."), ("Training", "A triple gap among young graduates: technical, behavioural and language skills."), ("Finance", "Training relies mainly on tuition fees."), ("Identity", "African gastronomy and culture remain under-used assets.")],
  "s_publics": "Who should attend", "t_publics": "Your place at FIFTHA",
  "publics": [("Schools and institutes", "Culinary competition, work-study, mobility and agreements with employers."), ("Students and graduates", "Jobs and internships area, workshops, meet recruiters."), ("Hoteliers and restaurateurs", "Recruit, train your teams and build B2B partnerships."), ("Institutions", "Shape training policy and follow up recommendations."), ("Investors and funders", "Identify projects and training finance models."), ("Chefs and media", "Demonstrations, culinary heritage and event coverage.")],
  "s_prog": "Provisional programme", "t_prog": "Three days in Yamoussoukro", "voir_prog": "Full programme",
  "t_cal": "Road to FIFTHA 2027", "s_part": "Committed", "t_part": "Partners and supporters", "voir_part": "Join our partners",
  "t_faq": "Frequently asked questions", "t_lettre": "Stay informed", "lettre": "Get the final programme, speakers and registration news.",
 },
 "faq": [
  ("When and where is FIFTHA 2027?", "Thursday 27 to Saturday 29 May 2027 at the Hôtel Président, Yamoussoukro, Côte d'Ivoire."),
  ("How do I register?", "Fill in the pre-registration form. The General Commissioner's Office will then confirm the details."),
  ("Is there a fee?", "Participation terms will be announced by the organisers. No payment is requested online at pre-registration."),
  ("Can my school enter the culinary competition?", "Yes: choose the “School” profile. 15 schools are expected."),
  ("Can I get a visa invitation letter?", "Yes, choose the “Invitation letter (visa)” profile."),
 ],
 "programme": {"titre": "Provisional programme", "chapo": "27–29 May 2027 at the Hôtel Président, Yamoussoukro.",
  "note": "Times and speakers will be published with the final programme.", "t_disp": "On site",
  "dispositif": [("Plenary", "800 seats"), ("Demonstrations", "A demonstration kitchen"), ("Exhibition", "An exhibition village"), ("B2B", "Business meeting area and workshops")],
  "t_obj": "Our goals", "objectifs": ["Promote African culinary and cultural heritage and food professions.", "Bring together schools, companies, investors and governments.", "Develop mobility and international certification.", "Follow up the four recommendations of the 2026 Abidjan Declaration."],
  "t_concours": "Competition, Awards and call for speakers", "concours": "The inter-school culinary competition and the FIFTHA Awards honour winners and training pioneers.",
  "b_concours": "Register my school", "b_interv": "Propose a talk"},
 "form": {"profil": "You are", "profils": [("participant", "Delegate"), ("ecole", "School (competition, delegation)"), ("partenaire", "Partner / sponsor"), ("exposant", "Exhibitor"), ("intervenant", "Speaker"), ("presse", "Press / media"), ("invitation", "Invitation letter (visa)"), ("contact", "Other request")],
  "nom": "Full name", "email": "E-mail", "tel": "Phone / WhatsApp", "org": "Company, school or institution", "fonction": "Job title or status", "pays": "Country", "ville": "City",
  "niveau": "Partnership level", "niveaux": ["Official partner", "Gold partner", "Silver partner", "Host site", "Official carrier", "Media and in-kind"],
  "media": "Media name", "sujet": "Proposed topic", "candidats": "Number of competitors", "passeport": "Exact name on passport (do not enter the number)",
  "sexe": "Gender", "sexes": ["Female", "Male"], "connu": "How did you hear about FIFTHA?", "canaux": ["Social media", "WhatsApp", "My school or company", "A friend or colleague", "Press", "Official letter", "Other"], "t_jours": "Days attending", "jours": ["Thursday 27", "Friday 28", "Saturday 29"], "message": "Message",
  "consent": "I agree that my details are used to handle my request and contact me about FIFTHA. See", "consent_lettre": "I agree to receive FIFTHA news by e-mail.",
  "image": "I allow my image (forum photos and videos) to be used in FIFTHA materials. (optional)",
  "envoyer": "Send my request", "abonner": "Subscribe", "ok": "Thank you, your request has been recorded. Reference:", "ko": "Sending failed. Please check the fields or write to info.fiftha@gmail.com."},
 "inscription": {"titre": "Registration", "chapo": "One form to attend, exhibit, support or cover FIFTHA 2027.", "note": "No payment is requested on this form. * Required fields.",
  "merci": "Thank you!", "merci_t": "Your request has been recorded. The organisers will contact you.", "retour": "Back to home"},
 "pp": {"titre": "Become a partner", "chapo": "Associate your brand with Africa's tourism and hospitality training forum.",
  "raisons": [("Visibility", "Plenary, stands, materials and communication before, during and after."), ("Networking", "Public decision-makers, schools, hoteliers and investors from several countries."), ("Impact", "A concrete contribution to youth employment and sector professionalisation.")],
  "t_offres": "Partnership levels", "choisir": "Choose", "montants": "Amounts are set out in the sponsorship file, after AMFORHT approves the budget.",
  "offres": [("Official partner", "Naming of a day or panel, plenary speaking slot, premium stand, 10 protocol seats."), ("Gold partner", "Sponsorship of the culinary competition or gala dinner, stand, 6 seats."), ("Silver partner", "Logo on materials, stand, 3 seats."), ("Host site", "Dedicated status, speaking slot, stand, protocol seats."), ("Official carrier", "Dedicated status, speaking slot, stand, protocol seats."), ("Media and in-kind", "Visibility in exchange for services: broadcasting, accommodation, transport, products.")],
  "t_kit": "Feature FIFTHA on your website", "kit": "Paste this code on your site: the banner links to the official website.", "copier": "Copy the code", "copie": "Code copied ✓"},
 "bilan": {"video_legende": "The FIFTHA Commissioner General speaking during a panel at the 1st edition, Abidjan.", "titre": "FIFTHA 2026", "chapo": "1st edition, 13–15 May 2026 in Abidjan: “Training differently to meet the changes in the African tourism market”.",
  "chiffres": [("500+", "delegates"), ("8", "countries"), ("15", "panellists"), ("3", "panels"), ("8+", "schools"), ("4", "recommendations")],
  "pays": "Côte d'Ivoire · Benin · Burkina Faso · Cameroon · Congo · France · Mali · Togo", "t_galerie": "Gallery", "t_affiches": "First edition posters", "t_videos": "Videos",
  "t_jours": "Three highlights", "journees": [("13 May · Abidjan", "Official opening, keynote by Ms Hamida REZEG and three panels."), ("14 May · Yamoussoukro", "Basilica of Our Lady of Peace, sacred crocodile lake, hotels and hotel school."), ("15 May · Abidjan", "Networking, institutional meetings and agreement on a 2nd edition.")],
  "t_panels": "What the panels told us", "panels": [("Financing training", "Relevant but rarely used public-private models; impact investment remains an opportunity."), ("Reinventing teaching", "People come before technology; work-study helps employment; digital skills are expected."), ("Training mobile talent", "Formalise school-employer links and remove barriers to mobility.")],
  "t_reco": "The Abidjan Declaration", "reco": [("Regional finance", "Create a dedicated hospitality training vehicle within WAEMU."), ("A dialogue body", "Co-design skills frameworks in Côte d'Ivoire."), ("Fund where needed", "Equipment, trainers, attractiveness of careers."), ("International partnership", "Hotel school twinning, teacher exchanges, mobility.")],
  "citation": "“Education and skills development are strategic priorities for UN Tourism and essential foundations for the sustainable growth of tourism, particularly in Africa.” (translated from French)",
  "auteur": "Mr Ion VILCU, Director of Affiliate Members, UN Tourism"},
 "infos": {"titre": "Plan your visit", "chapo": "Prepare your trip to Yamoussoukro, the political capital of Côte d'Ivoire.", "alt": "Yamoussoukro, its basilica and palm trees",
  "cartes": [("Venue", "Hôtel Président, Yamoussoukro. Plenary, workshops, demonstrations and exhibition village."), ("Access", "Yamoussoukro is about 240 km from Abidjan, around 3 hours by road. Abidjan is the international gateway."), ("Visa", "Requirements depend on your nationality. Check with the Côte d'Ivoire embassy; an invitation letter can be requested."), ("Accommodation", "Options will be sent to registrants."), ("Discover", "The Basilica of Our Lady of Peace and the caiman lake."), ("Health", "Check required vaccinations, in particular yellow fever.")],
  "carte": "Open the map", "visa_b": "Request an invitation"},
 "presse": {"titre": "Press and media kit", "chapo": "Journalists, partners, schools: spread the word about FIFTHA 2027.", "t_comm": "At a glance",
  "communique": "The 2nd FIFTHA, International Forum on Tourism and Hospitality Training in Africa, will be held on 27–29 May 2027 at the Hôtel Président in Yamoussoukro, under the patronage of the Minister of Tourism and Leisure. Organised by AMFORHT and Cabinet CECFP, it targets 800 delegates from 12 countries around the theme “African gastronomy and cultural tourism, drivers of development and identity”.",
  "t_kit": "Official visuals", "visuels": ["Africa flyer", "Forum flyer", "Poster", "Square post", "Story / WhatsApp status", "Web banner"], "telecharger": "Download", "logo": "Download the FIFTHA logo", "accred": "Request accreditation"},
 "badge": {"titre": "I'll be there!", "chapo": "Create your visual and share it.", "visuel": "I'LL BE THERE", "dates": "27 – 29 MAY 2027 · YAMOUSSOUKRO",
  "nom": "Your name", "role": "Your role or organisation", "photo": "Your photo (optional)", "telecharger": "Download my visual", "partager": "Share", "prive": "Your photo stays on your device: it is neither uploaded nor stored."},
 "liens": {"chapo": "The whole forum on one page.", "l": ["Register", "Programme", "Create my “I'll be there” visual", "Become a partner", "Register my school", "Relive 2026", "Getting to Yamoussoukro"], "qr": "Scan to open the website"},
 "confid": {"titre": "Privacy", "chapo": "How your data is handled on the FIFTHA website.",
  "sections": [("Data controller", "FIFTHA General Commissioner's Office, info.fiftha@gmail.com."), ("Data collected", "What you enter in the forms. No advertising, no third-party trackers, no analytics cookies."), ("Purpose", "Managing registrations, partnership requests, accreditation and FIFTHA information."), ("Recipients", "The FIFTHA organising team. Your data is not sold."), ("Retention", "No longer than 12 months after the forum, unless you ask for deletion sooner."), ("Your rights", "Access, correction, objection and deletion: write to info.fiftha@gmail.com. Ivorian law no. 2013-450 on personal data protection applies; the authority is ARTCI.")]},
}
# ---------------------------------------------------------------- actualités et revue de presse
# Ajouter un article : une entrée dans chacune des deux listes « articles » (même « slug »).
# Ajouter une coupure de presse : (média, date, titre, résumé, lien ou "").
_LIBERTE_FR = ("Liberté, n° 319", "20 mai 2026", "Pari gagné pour Mathieu Dati et l'Amforht", "Article de JC ADOPO consacré à la 1ʳᵉ édition du FIFTHA.", "")
FR["meta"]["actu"] = ("Actualités et revue de presse | FIFTHA 2027", "Les nouvelles du FIFTHA 2027 et les articles parus sur le forum.")
EN["meta"]["actu"] = ("News and press coverage | FIFTHA 2027", "FIFTHA 2027 news and press articles about the forum.")
FR["actu"] = {"titre": "Actualités", "chapo": "Les nouvelles du forum et ce que la presse en dit.", "lire": "Lire", "voir": "Consulter", "retour": "Toutes les actualités", "auteur": "Commissariat Général du FIFTHA",
 "t_revue": "Revue de presse", "envoyer": "Journalistes : signalez-nous vos articles à info.fiftha@gmail.com.",
 "revue": [_LIBERTE_FR, ("AMFORHT", "2026", "FIFTHA 2026", "La fiche de la 1ʳᵉ édition sur le site de l'Association mondiale pour la formation hôtelière et touristique.", "https://www.amforht.org/agenda/fiftha-2026")],
 "articles": [
  {"slug": "yamoussoukro-2027", "iso": "2027-01-02", "date": "2 janvier 2027", "titre": "Cap sur Yamoussoukro, du 27 au 29 mai 2027", "chapo": "La 2ᵉ édition du FIFTHA se tiendra à l'Hôtel Président.",
   "texte": ["Après Abidjan en 2026, le FIFTHA s'installe à Yamoussoukro, ville retenue par le Conseil d'Administration de l'AMFORHT.", "Placée sous le Patronage de Monsieur le Ministre du Tourisme et des Loisirs, cette édition vise 800 participants venus de 12 pays autour du thème « La gastronomie et le tourisme culturel africain, leviers de développement et d'identité ».", "Au programme : conférences, panels, démonstrations de chefs, concours culinaire inter-écoles, espace emploi et stages, et Trophées FIFTHA."]},
  {"slug": "gastronomie-tourisme-culturel", "iso": "2027-01-02", "date": "2 janvier 2027", "titre": "Gastronomie et tourisme culturel : le thème de 2027", "chapo": "Un patrimoine à valoriser, des métiers à former.",
   "texte": ["La gastronomie et la culture africaines sont des leviers d'attractivité encore sous-exploités. La 2ᵉ édition du FIFTHA les place au cœur de ses travaux.", "Le secteur manque de candidats formés : la FENITOURCI recense plus de 16 000 emplois vacants. Former aux métiers de bouche et de l'accueil, c'est répondre à la fois à l'enjeu de l'emploi et à celui de l'identité.", "Les travaux doivent aboutir à la Déclaration de Yamoussoukro."]},
  {"slug": "bilan-2026", "iso": "2026-05-15", "date": "Mai 2026", "titre": "FIFTHA 2026 : plus de 500 participants à Abidjan", "chapo": "Huit pays réunis et une Déclaration en quatre recommandations.",
   "texte": ["Du 13 au 15 mai 2026, la 1ʳᵉ édition a réuni écoles, employeurs, financeurs et pouvoirs publics autour de la formation touristique et hôtelière.", "Trois panels ont porté sur le financement de la formation, la pédagogie et la mobilité des talents. La journée du 14 mai a conduit les participants à Yamoussoukro.", "La Déclaration d'Abidjan 2026 formule quatre recommandations que la 2ᵉ édition doit suivre."]},
 ]}
EN["actu"] = {"titre": "News", "chapo": "Forum news and press coverage.", "lire": "Read", "voir": "View", "retour": "All news", "auteur": "FIFTHA General Commissioner's Office",
 "t_revue": "Press coverage", "envoyer": "Journalists: send us your articles at info.fiftha@gmail.com.",
 "revue": [("Liberté, no. 319", "20 May 2026", "Pari gagné pour Mathieu Dati et l'Amforht", "Article in French by JC ADOPO on the first FIFTHA.", ""), ("AMFORHT", "2026", "FIFTHA 2026", "The first edition on the website of the World Association for Hospitality and Tourism Training.", "https://www.amforht.org/agenda/fiftha-2026")],
 "articles": [
  {"slug": "yamoussoukro-2027", "iso": "2027-01-02", "date": "2 January 2027", "titre": "Next stop Yamoussoukro, 27–29 May 2027", "chapo": "The 2nd FIFTHA will be held at the Hôtel Président.",
   "texte": ["After Abidjan in 2026, FIFTHA moves to Yamoussoukro, the city chosen by the AMFORHT Board.", "Under the patronage of the Minister of Tourism and Leisure, this edition targets 800 delegates from 12 countries around “African gastronomy and cultural tourism, drivers of development and identity”.", "On the programme: keynotes, panels, chef demonstrations, an inter-school culinary competition, a jobs and internships area and the FIFTHA Awards."]},
  {"slug": "gastronomie-tourisme-culturel", "iso": "2027-01-02", "date": "2 January 2027", "titre": "Gastronomy and cultural tourism: the 2027 theme", "chapo": "Heritage to promote, professions to train for.",
   "texte": ["African gastronomy and culture are still under-used drivers of attractiveness. The 2nd FIFTHA puts them at the heart of its work.", "The sector lacks trained candidates: FENITOURCI reports over 16,000 vacancies. Training for food and hospitality professions answers both the jobs and the identity challenge.", "The work is expected to lead to the Yamoussoukro Declaration."]},
  {"slug": "bilan-2026", "iso": "2026-05-15", "date": "May 2026", "titre": "FIFTHA 2026: over 500 delegates in Abidjan", "chapo": "Eight countries and a four-point Declaration.",
   "texte": ["From 13 to 15 May 2026, the first edition brought together schools, employers, funders and governments around tourism and hospitality training.", "Three panels covered training finance, teaching and talent mobility. On 14 May delegates visited Yamoussoukro.", "The 2026 Abidjan Declaration makes four recommendations for the 2nd edition to follow up."]},
 ]}
# ---------------------------------------------------------------- international, services et assistant
FR["nav"].update({"deleg": "Délégations et protocole", "direct": "En direct (votes, questions)", "carte": "Ma carte de visite QR"})
EN["nav"].update({"deleg": "Delegations and protocol", "direct": "Live (polls, questions)", "carte": "My QR business card"})
FR["form"]["profils"][-1:-1] = [("delegation", "Délégation officielle / ambassade"), ("transfert", "Transfert aéroport"), ("audience", "Demande d'audience"), ("satisfaction", "Avis de satisfaction")]
EN["form"]["profils"][-1:-1] = [("delegation", "Official delegation / embassy"), ("transfert", "Airport transfer"), ("audience", "Audience request"), ("satisfaction", "Satisfaction feedback")]
FR["form"].update({"personnes": "Nombre de personnes", "arrivee": "Date et heure d'arrivée", "vol": "Numéro de vol", "note": "Votre note (5 = excellent)", "whatsapp": "J'accepte de recevoir les informations du forum par WhatsApp. (facultatif)"})
EN["form"].update({"personnes": "Number of people", "arrivee": "Arrival date and time", "vol": "Flight number", "note": "Your rating (5 = excellent)", "whatsapp": "I agree to receive forum news on WhatsApp. (optional)"})
FR["pp"].update({"dossier": "Télécharger le dossier de partenariat", "interet": "Manifester mon intérêt", "fiches": "Voir les fiches partenaires"})
EN["pp"].update({"dossier": "Download the partnership file", "interet": "Express interest", "fiches": "Partner profiles"})
FR["meta"]["deleg"] = ("Délégations étrangères et protocole | FIFTHA 2027", "Lettres d'invitation, visas, hôtels, transferts, audiences et accueil protocolaire.")
EN["meta"]["deleg"] = ("Foreign delegations and protocol | FIFTHA 2027", "Invitation letters, visas, hotels, transfers, audiences and protocol.")
FR["meta"]["carte"] = ("Carte de visite QR | FIFTHA 2027", "Créez votre carte de visite numérique pour échanger vos contacts au FIFTHA.")
EN["meta"]["carte"] = ("QR business card | FIFTHA 2027", "Create your digital business card to exchange contacts at FIFTHA.")
FR["deleg"] = {"titre": "Espace international et protocole", "chapo": "Pour les délégations, ambassades, organisations internationales et personnalités officielles.",
 "services": [("Lettre d'invitation", "Demandez une invitation officielle pour vos démarches."), ("Délégation par pays", "Annoncez la composition et l'arrivée de votre délégation."), ("Assistance visa", "Nous vous orientons dans les formalités, qui restent décidées par les autorités."), ("Hôtels", "Les hôtels partenaires seront communiqués après confirmation."), ("Transferts aéroport", "Indiquez votre vol pour l'étude de votre transfert."), ("Audiences et protocole", "Formulez vos demandes d'audience et vos besoins d'accueil.")],
 "boutons": [("Demander une invitation", "invitation"), ("Annoncer une délégation", "delegation"), ("Demander un transfert", "transfert"), ("Demander une audience", "audience")],
 "note": "Chaque demande est examinée par le Commissariat Général. Les courriers officiels sont signés et cachetés par lui."}
EN["deleg"] = {"titre": "International and protocol desk", "chapo": "For delegations, embassies, international organisations and officials.",
 "services": [("Invitation letter", "Request an official invitation for your formalities."), ("Country delegations", "Tell us who is coming and when."), ("Visa assistance", "We guide you; decisions remain with the authorities."), ("Hotels", "Partner hotels will be announced once confirmed."), ("Airport transfers", "Give your flight so the transfer can be studied."), ("Audiences and protocol", "Send audience requests and welcome needs.")],
 "boutons": [("Request an invitation", "invitation"), ("Register a delegation", "delegation"), ("Request a transfer", "transfert"), ("Request an audience", "audience")],
 "note": "Each request is reviewed by the General Commissioner's Office, which signs and stamps official letters."}
FR["carte"] = {"titre": "Ma carte de visite QR", "chapo": "Faites scanner ce code pour donner vos coordonnées.", "champs": ["Nom et prénom(s)", "Organisation", "Fonction", "Téléphone", "E-mail"], "note": "Vos informations restent sur votre appareil. Faites une capture d'écran pour garder le code."}
EN["carte"] = {"titre": "My QR business card", "chapo": "Let people scan this code to get your details.", "champs": ["Full name", "Organisation", "Role", "Phone", "E-mail"], "note": "Your details stay on your device. Take a screenshot to keep the code."}
# Assistant : (mots-clés sans accents, réponse, page ou None, suite d'adresse)
FR["assistant"] = {"bonjour": "Bonjour ! Posez-moi une question sur le FIFTHA 2027.", "defaut": "Je n'ai pas la réponse. Écrivez au Commissariat Général :", "reponses": [
 ("date quand jour mai", "Du 27 au 29 mai 2027.", "programme", ""), ("lieu salle adresse yamoussoukro venir acces abidjan route", "À l'Hôtel Président de Yamoussoukro, à environ 3 heures de route d'Abidjan.", "infos-pratiques", ""),
 ("inscri participer pre badge", "La pré-inscription se fait en ligne.", "inscription", ""), ("prix tarif payant cout paiement frais", "Les modalités de participation seront communiquées par le Commissariat Général. Aucun paiement en ligne n'est demandé.", "inscription", ""),
 ("visa invitation passeport ambassade delegation protocole", "L'espace international traite les invitations, délégations et transferts.", "delegations", ""), ("partenaire sponsor stand exposer exposant", "Plusieurs niveaux de partenariat sont proposés.", "partenaires", ""),
 ("programme panel conference theme gastronomie", "Trois journées : patrimoine culinaire, formation, puis emploi et investissement.", "programme", ""), ("ecole concours culinaire etudiant stage emploi", "Les écoles peuvent s'inscrire au concours culinaire.", "inscription", "?profil=ecole"),
 ("presse journaliste media accreditation", "Le kit presse et la demande d'accréditation sont en ligne.", "presse", ""), ("contact telephone whatsapp email joindre", "+225 07 07 65 06 45 ou info.fiftha@gmail.com.", None, "")]}
EN["assistant"] = {"bonjour": "Hello! Ask me about FIFTHA 2027.", "defaut": "I don't have that answer. Write to the organisers:", "reponses": [
 ("date when day may", "27 to 29 May 2027.", "programme", ""), ("venue where location yamoussoukro get road abidjan", "Hôtel Président, Yamoussoukro, about 3 hours by road from Abidjan.", "infos-pratiques", ""),
 ("regist attend sign badge", "Pre-register online.", "inscription", ""), ("price fee cost pay payment", "Terms will be announced by the organisers. No online payment is requested.", "inscription", ""),
 ("visa invitation passport embassy delegation protocol", "The international desk handles invitations, delegations and transfers.", "delegations", ""), ("partner sponsor stand exhibit", "Several partnership levels are available.", "partenaires", ""),
 ("programme program panel conference theme food", "Three days: culinary heritage, training, then jobs and investment.", "programme", ""), ("school competition student intern job", "Schools can enter the culinary competition.", "inscription", "?profil=ecole"),
 ("press journalist media accreditation", "The press kit and accreditation request are online.", "presse", ""), ("contact phone whatsapp email", "+225 07 07 65 06 45 or info.fiftha@gmail.com.", None, "")]}
# ---------------------------------------------------------------- rubriques de la plateforme
NAV = [("programme", "programme"), ("billet", "billetterie"), ("expo", "exposition"), ("b2b", "b2b"), ("partenaires", "partenaires"), ("medias", "medias"), ("infos", "infos-pratiques")]
NAV_PLUS = [("apropos", "a-propos"), ("inter", "intervenants"), ("deleg", "delegations"), ("invest", "investissement"), ("emploi", "emploi-formation"), ("gastro", "gastronomie"), ("bilan", "edition-2026"), ("actu", "actualites"), ("presse", "presse")]
FR["nav"].update({"plus": "Plus ▾", "espace": "Mon espace", "billet": "Billetterie", "expo": "Exposition", "b2b": "B2B", "medias": "Médias", "apropos": "À propos", "inter": "Intervenants", "invest": "Investissement", "emploi": "Emploi et formation", "gastro": "Gastronomie"})
EN["nav"].update({"plus": "More ▾", "espace": "My space", "billet": "Passes", "expo": "Exhibition", "b2b": "B2B", "medias": "Media", "apropos": "About", "inter": "Speakers", "invest": "Investment", "emploi": "Jobs and training", "gastro": "Gastronomy"})
FR["form"].update({"pass": "Pass souhaité", "stand": "Stand souhaité (voir le plan)", "t_services": "Mobilier et prestations techniques", "services": [("mobilier", "Mobilier"), ("electricite", "Électricité"), ("internet", "Connexion internet"), ("decoration", "Décoration et signalétique")]})
EN["form"].update({"pass": "Pass requested", "stand": "Preferred stand (see floor plan)", "t_services": "Furniture and technical services", "services": [("mobilier", "Furniture"), ("electricite", "Power"), ("internet", "Internet access"), ("decoration", "Decoration and signage")]})
_M = {"billet": ("Billetterie et pass", "Passes"), "expo": ("Salon et stands", "Exhibition and stands"), "b2b": ("Rencontres d'affaires B2B", "B2B meetings"), "medias": ("FIFTHA Media Center", "FIFTHA Media Center"), "inter": ("Intervenants", "Speakers"), "apropos": ("À propos du FIFTHA", "About FIFTHA"), "invest": ("Investissement touristique", "Tourism investment"), "gastro": ("Gastronomie africaine", "African gastronomy"), "emploi": ("Emploi et formation", "Jobs and training")}
for _k, (_f, _e) in _M.items():
    FR["meta"][_k] = (_f + " | FIFTHA 2027", _f + " au FIFTHA 2027, du 27 au 29 mai à Yamoussoukro.")
    EN["meta"][_k] = (_e + " | FIFTHA 2027", _e + " at FIFTHA 2027, 27–29 May, Yamoussoukro.")
_PASS = ["visiteur", "professionnel", "full", "vip", "premium", "gala", "etudiant", "presse", "exposant", "officiel"]
def _pass(l): return [(k, n, d) for k, (n, d) in zip(_PASS, l)]
FR["billet"] = {"titre": "Billetterie et pass", "chapo": "Choisissez votre pass et envoyez votre demande.", "demander": "Demander ce pass", "note": "Les tarifs seront publiés après validation. Aucun paiement n'est demandé en ligne.", "pass": _pass([("Visiteur", "Espace exposition."), ("Professionnel", "Conférences et exposition."), ("Full Access", "Programme des trois jours."), ("VIP", "Salon VIP et prestations privilégiées."), ("Premium", "B2B et services exclusifs."), ("Gala", "Dîner de gala."), ("Étudiant", "Activités et conférences autorisées."), ("Presse", "Accréditation médiatique."), ("Exposant", "Accès professionnel exposant."), ("Officiel", "Accès selon le protocole.")])}
EN["billet"] = {"titre": "Passes", "chapo": "Choose your pass and send your request.", "demander": "Request this pass", "note": "Prices will be published once approved. No online payment is requested.", "pass": _pass([("Visitor", "Exhibition area."), ("Professional", "Conferences and exhibition."), ("Full Access", "Three-day programme."), ("VIP", "VIP lounge and privileged services."), ("Premium", "B2B and exclusive services."), ("Gala", "Gala dinner."), ("Student", "Authorised activities and conferences."), ("Press", "Media accreditation."), ("Exhibitor", "Exhibitor access."), ("Official", "Access according to protocol.")])}
FR["expo"] = {"titre": "Salon professionnel et stands", "chapo": "Exposez auprès des écoles, des hôteliers, des opérateurs et des investisseurs.", "t_espaces": "Les espaces envisagés", "t_plan": "Plan indicatif des stands", "reserver": "Demander un stand", "catalogue": "Catalogue des exposants et partenaires", "note": "Cliquez sur un numéro pour le demander. Plan indicatif, à adapter au site : la réservation n'est acquise qu'après confirmation écrite.", "espaces": [("Conférences et panels", "Les trois journées thématiques."), ("Exposition professionnelle", "Stands des écoles, entreprises et institutions."), ("Village gastronomique", "Démonstrations de chefs et concours culinaire."), ("Rencontres B2B", "Tables de rendez-vous."), ("Emploi et stages", "Recrutement et orientation."), ("Media Center", "Presse, interviews et retransmissions."), ("Salon officiel", "Accueil des délégations et personnalités.")]}
EN["expo"] = {"titre": "Trade show and stands", "chapo": "Meet schools, hoteliers, operators and investors.", "t_espaces": "Planned areas", "t_plan": "Indicative floor plan", "reserver": "Request a stand", "catalogue": "Exhibitor and partner catalogue", "note": "Click a number to request it. Indicative plan, subject to the venue: a booking is only confirmed in writing.", "espaces": [("Conferences and panels", "The three themed days."), ("Trade exhibition", "Schools, companies and institutions."), ("Gastronomy village", "Chef demonstrations and competition."), ("B2B meetings", "Meeting tables."), ("Jobs and internships", "Recruitment and guidance."), ("Media Center", "Press, interviews and streaming."), ("Official lounge", "Delegations and dignitaries.")]}
FR["b2b"] = {"titre": "Rencontres d'affaires B2B", "chapo": "Prenez rendez-vous avant même votre arrivée.", "inscrire": "Demander un accès B2B", "etapes": [("1. Inscrivez-vous", "Envoyez votre demande ; le Commissariat la valide."), ("2. Ouvrez votre espace", "Avec votre code personnel, publiez votre profil dans l'annuaire."), ("3. Cherchez vos partenaires", "Par secteur, pays, offre ou besoin."), ("4. Rencontrez-vous", "Demandez un créneau, échangez des messages ; une table est attribuée à l'acceptation.")]}
EN["b2b"] = {"titre": "B2B meetings", "chapo": "Book meetings before you arrive.", "inscrire": "Request B2B access", "etapes": [("1. Register", "Send your request; the organisers approve it."), ("2. Open your space", "Use your personal code and publish your profile."), ("3. Find partners", "By sector, country, offer or need."), ("4. Meet", "Request a slot and exchange messages; a table is assigned on acceptance.")]}
_NOMS_F = {"direct": "En direct", "replay": "Replay", "interview": "Interview", "podcast": "Podcast", "communique": "Communiqué", "journal": "Journal du forum", "emploi": "Offre"}
_NOMS_E = {"direct": "Live", "replay": "Replay", "interview": "Interview", "podcast": "Podcast", "communique": "Press release", "journal": "Forum daily", "emploi": "Opening"}
FR["medias"] = {"titre": "FIFTHA Media Center", "chapo": "FIFTHA TV, podcasts, communiqués et journal du forum.", "vide": "Les contenus seront publiés ici.", "ouvrir": "Ouvrir", "accred": "Accréditation journaliste", "photos": "Photothèque et vidéothèque", "noms": _NOMS_F, "sections": [("FIFTHA TV : direct et replays", "direct replay"), ("Interviews et podcasts", "interview podcast"), ("Communiqués et journal du forum", "communique journal")]}
EN["medias"] = {"titre": "FIFTHA Media Center", "chapo": "FIFTHA TV, podcasts, press releases and the forum daily.", "vide": "Content will be published here.", "ouvrir": "Open", "accred": "Press accreditation", "photos": "Photos and videos", "noms": _NOMS_E, "sections": [("FIFTHA TV: live and replays", "direct replay"), ("Interviews and podcasts", "interview podcast"), ("Press releases and forum daily", "communique journal")]}
FR["inter"] = {"titre": "Intervenants", "chapo": "25 intervenants attendus. Ils sont présentés dès leur confirmation.", "vide": "Les premiers intervenants seront annoncés prochainement.", "proposer": "Proposer une intervention"}
EN["inter"] = {"titre": "Speakers", "chapo": "25 speakers expected, introduced as they confirm.", "vide": "The first speakers will be announced soon.", "proposer": "Propose a talk"}
FR["apropos"] = {"titre": "À propos du FIFTHA", "chapo": "Forum International de la Formation Touristique et Hôtelière en Afrique.", "points": [("Historique", "1ʳᵉ édition à Abidjan en mai 2026 : plus de 500 participants, 8 pays, une Déclaration en quatre recommandations."), ("Vision", "Faire de la formation un moteur du développement touristique africain."), ("Objectifs 2027", "Réunir 800 participants de 12 pays autour de la gastronomie et du tourisme culturel, et adopter la Déclaration de Yamoussoukro."), ("Yamoussoukro", "Capitale politique de la Côte d'Ivoire, à environ 3 heures de route d'Abidjan.")], "boutons": [("Participer", "participant"), ("Nous contacter", "contact")]}
EN["apropos"] = {"titre": "About FIFTHA", "chapo": "International Forum on Tourism and Hospitality Training in Africa.", "points": [("History", "First edition in Abidjan, May 2026: over 500 delegates, 8 countries, a four-point Declaration."), ("Vision", "Make training a driver of African tourism."), ("2027 goals", "800 delegates from 12 countries on gastronomy and cultural tourism, and a Yamoussoukro Declaration."), ("Yamoussoukro", "Political capital of Côte d'Ivoire, about 3 hours by road from Abidjan.")], "boutons": [("Attend", "participant"), ("Contact us", "contact")]}
FR["invest"] = {"titre": "Opportunités et projets touristiques", "chapo": "Un espace de rencontre entre porteurs de projets et investisseurs.", "points": [("Porteurs de projets", "Présentez un projet hôtelier, touristique, culinaire ou de formation."), ("Investisseurs et financeurs", "Indiquez vos secteurs d'intérêt pour des rendez-vous ciblés."), ("Rendez-vous", "Les échanges se préparent dans l'espace B2B.")], "boutons": [("Présenter un projet", "contact"), ("Accéder au B2B", "participant")]}
EN["invest"] = {"titre": "Tourism projects and opportunities", "chapo": "Where project holders meet investors.", "points": [("Project holders", "Present a hotel, tourism, food or training project."), ("Investors and funders", "Tell us your sectors for targeted meetings."), ("Meetings", "Prepared in the B2B space.")], "boutons": [("Present a project", "contact"), ("Join B2B", "participant")]}
FR["gastro"] = {"titre": "Valoriser le patrimoine culinaire", "chapo": "La gastronomie, levier de développement et d'identité.", "points": [("Démonstrations de chefs", "Les savoir-faire africains mis en scène."), ("Concours culinaire inter-écoles", "Les élèves des écoles hôtelières en compétition."), ("Patrimoine et métiers", "Transmettre les recettes, former les professionnels.")], "boutons": [("Inscrire une école", "ecole"), ("Exposer", "exposant")]}
EN["gastro"] = {"titre": "Promoting culinary heritage", "chapo": "Gastronomy, a driver of development and identity.", "points": [("Chef demonstrations", "African know-how on stage."), ("Inter-school culinary competition", "Hospitality students compete."), ("Heritage and skills", "Passing on recipes, training professionals.")], "boutons": [("Register a school", "ecole"), ("Exhibit", "exposant")]}
FR["emploi"] = {"titre": "Emploi et formation", "chapo": "Rapprocher les établissements de formation et les recruteurs.", "t_offres": "Offres d'emploi et de stage", "points": [("Recruteurs", "Présentez vos besoins et rencontrez des candidats."), ("Établissements de formation", "Faites connaître vos filières."), ("Étudiants et jeunes", "300 jeunes attendus à l'espace emploi et stages.")], "boutons": [("Proposer une offre", "contact"), ("Inscrire une école", "ecole")]}
EN["emploi"] = {"titre": "Jobs and training", "chapo": "Connecting training institutions and recruiters.", "t_offres": "Jobs and internships", "points": [("Recruiters", "Share your needs and meet candidates."), ("Training institutions", "Showcase your programmes."), ("Students and young people", "300 young people expected at the jobs area.")], "boutons": [("Post an opening", "contact"), ("Register a school", "ecole")]}
FR["form"]["profils"][-1:-1] = [("adhesion", "Adhésion à l'AMFORHT (candidature)")]
EN["form"]["profils"][-1:-1] = [("adhesion", "AMFORHT membership (application)")]
FR["form"].update({"categorie": "Vous souhaitez adhérer en tant que", "categories": ["Personne (professionnel, formateur, étudiant)", "Établissement de formation", "Entreprise du tourisme ou de l'hôtellerie", "Institution ou association"],
  "adhesion_note": "Votre candidature est reçue par le Commissariat Général du FIFTHA, qui la transmet à l'AMFORHT. Les conditions et la décision d'admission relèvent de l'AMFORHT. Précisez vos motivations dans le message."})
EN["form"].update({"categorie": "You are applying as", "categories": ["Individual (professional, trainer, student)", "Training institution", "Tourism or hospitality company", "Institution or association"],
  "adhesion_note": "Your application is received by the FIFTHA General Commissariat, which forwards it to AMFORHT. Membership terms and admission are decided by AMFORHT. Please give your reasons in the message."})
FR["adhesion"] = {"titre": "Adhérer à l'AMFORHT", "texte": "Écoles, entreprises, institutions et professionnels : déposez votre candidature à l'Association Mondiale pour la Formation Hôtelière et Touristique.", "bouton": "Déposer ma candidature"}
EN["adhesion"] = {"titre": "Join AMFORHT", "texte": "Schools, companies, institutions and professionals: apply to the World Association for Hospitality and Tourism Education and Training.", "bouton": "Apply for membership"}
FR["confid"]["sections"].append(("Adhésion à l'AMFORHT", "Les candidatures d'adhésion sont transmises à l'AMFORHT, en France, pour leur examen."))
EN["confid"]["sections"].append(("AMFORHT membership", "Membership applications are forwarded to AMFORHT, in France, for review."))
FR["confid"]["sections"].append(("Compteur de visiteurs et espace B2B", "Le compteur n'utilise aucun cookie : une empreinte anonyme du jour évite de compter deux fois, puis elle est effacée. Dans l'espace B2B, votre profil n'apparaît que si vous l'avez demandé, et vos messages sont conservés sur nos serveurs."))
EN["confid"]["sections"].append(("Visitor counter and B2B space", "The counter uses no cookie: an anonymous daily fingerprint avoids double counting, then is erased. In the B2B space your profile is listed only if you choose, and your messages are stored on our servers."))
# ---------------------------------------------------------------- mot du Commissaire Général
FR["nav"]["mot"] = "Mot du Commissaire Général"
EN["nav"]["mot"] = "Commissioner General's welcome"
FR["meta"]["mot"] = ("Mot du Commissaire Général | FIFTHA 2027", "Le mot de bienvenue de M. DATI Mathieu, Commissaire Général du FIFTHA.")
EN["meta"]["mot"] = ("Commissioner General's welcome | FIFTHA 2027", "A welcome from Mr DATI Mathieu, FIFTHA Commissioner General.")
FR["mot"] = {"titre": "Mot du Commissaire Général", "chapo": "Bienvenue au FIFTHA 2027.", "lire": "Lire la suite", "signataire": "M. DATI Mathieu", "qualite": "Commissaire Général du FIFTHA",
 "texte": ["Mesdames, Messieurs, chers partenaires et amis,",
  "En mai 2026, à Abidjan, la première édition du FIFTHA a réuni plus de 500 participants de huit pays. Elle a montré qu'écoles, employeurs, financeurs et pouvoirs publics veulent travailler ensemble à la formation touristique et hôtelière. La Déclaration d'Abidjan en porte l'engagement.",
  "Du 27 au 29 mai 2027, je vous invite à Yamoussoukro pour la deuxième édition, autour d'un thème qui nous ressemble : « La gastronomie et le tourisme culturel africain, leviers de développement et d'identité ».",
  "Nos cuisines, nos savoir-faire et nos cultures sont une richesse. Ils peuvent devenir des emplois, des entreprises et une fierté partagée, à condition de former celles et ceux qui les feront vivre.",
  "Venez apprendre, transmettre, recruter, investir et nouer des partenariats. Votre présence fera la réussite de ce rendez-vous.",
  "À très bientôt à Yamoussoukro."]}
EN["mot"] = {"titre": "Commissioner General's welcome", "chapo": "Welcome to FIFTHA 2027.", "lire": "Read more", "signataire": "Mr DATI Mathieu", "qualite": "FIFTHA Commissioner General",
 "texte": ["Ladies and gentlemen, dear partners and friends,",
  "In May 2026, in Abidjan, the first FIFTHA brought together over 500 delegates from eight countries. It showed that schools, employers, funders and governments want to work together on tourism and hospitality training. The Abidjan Declaration records that commitment.",
  "From 27 to 29 May 2027, I invite you to Yamoussoukro for the second edition, around a theme that speaks of who we are: “African gastronomy and cultural tourism, drivers of development and identity”.",
  "Our cuisines, skills and cultures are a treasure. They can become jobs, businesses and shared pride, provided we train the women and men who will keep them alive.",
  "Come to learn, pass on, recruit, invest and build partnerships. Your presence will make this gathering a success.",
  "See you soon in Yamoussoukro."]}
# Le mot reste hors ligne tant que M. DATI ne l'a pas validé : passer à True pour le publier.
MOT_VALIDE = False
if MOT_VALIDE:
    NAV_PLUS.insert(0, ("mot", "mot-du-commissaire-general"))
# ---------------------------------------------------------------- le projet 2027 (dossier de présentation, parties publiques)
FR["nav"]["projet"], EN["nav"]["projet"] = "Le projet 2027", "The 2027 project"
FR["meta"]["projet"] = ("Le projet de la 2ᵉ édition | FIFTHA 2027", "Objectifs, résultats attendus, gouvernance et indicateurs du FIFTHA 2027.")
EN["meta"]["projet"] = ("The second edition project | FIFTHA 2027", "FIFTHA 2027 goals, expected results, governance and targets.")
FR["projet"] = {"titre": "Le projet de la 2ᵉ édition", "chapo": "« La gastronomie et le tourisme culturel africain, leviers de développement et d'identité » · 27 au 29 mai 2027, Hôtel Président, Yamoussoukro.",
 "blocs": [("Nos objectifs", [("Patrimoines", "Valoriser les patrimoines culinaires et culturels africains et les métiers de bouche."), ("Rencontres", "Rapprocher écoles, entreprises, investisseurs et pouvoirs publics."), ("Mobilité", "Développer la mobilité et les certifications internationales."), ("Continuité", "Suivre les quatre recommandations de la Déclaration d'Abidjan 2026.")]),
  ("Résultats attendus", [("Déclaration de Yamoussoukro", "Sur la gastronomie, le tourisme culturel et la formation."), ("Conventions", "Écoles, entreprises et institutions : alternance, stages, mobilité."), ("Suivi", "Un dispositif permanent de suivi des recommandations."), ("Trophées FIFTHA", "Les lauréats du concours et les pionniers de la formation distingués.")]),
  ("Gouvernance", [("Orientation", "Board de l'AMFORHT et comité international d'organisation."), ("Pilotage", "Commissariat Général : M. Mathieu DATI. Coordination générale AMFORHT : M. Djibril FOFANA. Appui technique : Cabinet CECFP."), ("Exécution", "Bureau Exécutif Restreint et cinq commissions : programme, partenariats, communication, logistique, gastronomie.")]),
  ("De 2026 à 2027", [("Participants", "Plus de 500 en 2026, 800 visés."), ("Pays représentés", "8 en 2026, 12 visés."), ("Intervenants", "15 en 2026, 25 visés."), ("Emploi et stages", "300 jeunes attendus à l'espace dédié.")])],
 "boutons": ["Voir le programme", "Le bilan 2026", "Devenir partenaire"]}
EN["projet"] = {"titre": "The second edition project", "chapo": "“African gastronomy and cultural tourism, drivers of development and identity” · 27–29 May 2027, Hôtel Président, Yamoussoukro.",
 "blocs": [("Our goals", [("Heritage", "Promote African culinary and cultural heritage and food professions."), ("Connections", "Bring together schools, companies, investors and governments."), ("Mobility", "Develop international mobility and certifications."), ("Continuity", "Follow up the four recommendations of the 2026 Abidjan Declaration.")]),
  ("Expected results", [("Yamoussoukro Declaration", "On gastronomy, cultural tourism and training."), ("Agreements", "Schools, companies and institutions: work-study, internships, mobility."), ("Follow-up", "A permanent mechanism for the recommendations."), ("FIFTHA Awards", "Competition winners and training pioneers honoured.")]),
  ("Governance", [("Direction", "AMFORHT Board and international organising committee."), ("Steering", "General Commissioner: Mr Mathieu DATI. AMFORHT general coordination: Mr Djibril FOFANA. Technical support: Cabinet CECFP."), ("Delivery", "Executive bureau and five committees: programme, partnerships, communication, logistics, gastronomy.")]),
  ("From 2026 to 2027", [("Delegates", "Over 500 in 2026, 800 targeted."), ("Countries", "8 in 2026, 12 targeted."), ("Speakers", "15 in 2026, 25 targeted."), ("Jobs and internships", "300 young people expected in the dedicated area.")])],
 "boutons": ["See the programme", "2026 report", "Become a partner"]}
NAV_PLUS.insert(0, ("projet", "projet-2027"))
FR["confid"]["sections"].append(("Assistant IA", "Lorsque l'assistant IA est activé, vos messages sont transmis à Anthropic pour produire la réponse. N'y indiquez pas de données personnelles."))
EN["confid"]["sections"].append(("AI assistant", "When the AI assistant is on, your messages are sent to Anthropic to produce the answer. Do not include personal data."))
FR["assistant"]["reponses"].insert(0, ("honneur frangialli", "L'invité d'honneur du FIFTHA 2027 est M. Francesco Frangialli, ancien Secrétaire Général de l'Organisation mondiale du tourisme.", None, ""))
EN["assistant"]["reponses"].insert(0, ("honour honor frangialli", "The guest of honour of FIFTHA 2027 is Mr Francesco Frangialli, former Secretary-General of the World Tourism Organization.", None, ""))
FR["confid"]["sections"].append(("Newsletter", "Chaque newsletter contient un lien de désinscription, effectif immédiatement."))
EN["confid"]["sections"].append(("Newsletter", "Every newsletter includes an unsubscribe link, effective immediately."))
T = {"fr": FR, "en": EN}
