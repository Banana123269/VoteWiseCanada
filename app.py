
import streamlit as st

# =========================================================
# VOTEWISE CANADA
# =========================================================

st.set_page_config(
    page_title="VoteWise Canada",
    page_icon="🇨🇦",
    layout="wide"
)

# =========================================================
# PASSWORD PROTECTION
# =========================================================

import hmac

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

try:
    SITE_PASSWORD = st.secrets["site_password"]
except Exception:
    st.error(
        "Website password is not configured yet. "
        "Please configure it in Streamlit Secrets."
    )
    st.stop()

if not st.session_state.authenticated:

    st.title("🇨🇦 VoteWise Canada")
    st.subheader("Private Website Access")
    st.write("Enter the shared password to access the website.")
    st.write("Entrez le mot de passe pour accéder au site.")

    with st.form("password_form"):
        entered_password = st.text_input(
            "Website password / Mot de passe",
            type="password"
        )

        submitted = st.form_submit_button("Enter / Entrer")

    if submitted:
        if hmac.compare_digest(
            entered_password,
            str(SITE_PASSWORD)
        ):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password / Mot de passe incorrect.")

    st.stop()


# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>
.stApp {
    background-color: #F7F6F2;
    color: #27313D;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #172B4D;
}

.hero {
    background: #172B4D;
    padding: 48px 40px;
    border-radius: 12px;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 40px;
}

.hero p {
    color: #E8EDF2;
    font-size: 17px;
}

.eyebrow {
    color: #D6A85F;
    font-weight: bold;
    letter-spacing: 2px;
}

.info-card {
    background: white;
    border: 1px solid #E5E8EC;
    border-radius: 10px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #172B4D;
}

.info-card p {
    color: #647080;
}

.small-note {
    color: #647080;
    font-size: 14px;
}

div[data-testid="stExpander"] {
    background-color: white;
    border: 1px solid #E5E8EC;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# LANGUAGE
# =========================================================

if "language" not in st.session_state:
    st.session_state.language = "en"

language_choice = st.sidebar.selectbox(
    "Language / Langue",
    ["English", "Français"],
    index=0 if st.session_state.language == "en" else 1
)

lang = "en" if language_choice == "English" else "fr"
st.session_state.language = lang

# =========================================================
# WEBSITE CONTENT
# =========================================================

content = {

"en": {

    "navigation": "VOTEWISE CANADA",
    "home": "Home",
    "basics": "Election Basics",
    "voting": "Your Voting Guide",
    "system": "Electoral System",
    "results": "Election Results",
    "government": "How Government Works",
    "explore": "Explore Canada",
    "information": "Information Centre",

    "hero_label": "UNDERSTANDING DEMOCRACY",
    "hero_title": "Democracy starts with understanding.",
    "hero_text": "Explore Canadian elections, learn how government works, and discover the institutions that shape our democracy.",

    "home_title": "Explore Canadian Democracy",
    "home_text": "Learn about elections, voting, government and Canada's political system through clear and accessible information.",
    "about_title": "About VoteWise Canada",
    "about_text": "VoteWise Canada is an educational project that helps people understand Canadian democracy through accessible explanations and reliable information.",
    "footer": "VoteWise Canada | An educational project about Canadian democracy.",

    "basics_intro": "Understand the essential ideas behind Canadian federal elections.",

    "basics_sections": [
        ("What is a federal election?",
         "A federal election allows eligible Canadian voters to choose a representative for their local electoral district. These representatives become Members of Parliament and sit in the House of Commons. The election results help determine who can form the federal government."),

        ("What is Parliament?",
         "Parliament is Canada's federal law-making institution. It consists of three parts: the Crown, the Senate and the House of Commons. The House of Commons is elected by Canadians. Senators are appointed."),

        ("What is a Member of Parliament?",
         "A Member of Parliament, or MP, represents the people of a federal electoral district. MPs debate important issues, examine proposed laws, vote on legislation and bring the concerns of their communities to Parliament."),

        ("What are political parties?",
         "Political parties are organizations that bring together people with shared political ideas or goals. Parties nominate candidates to run in elections. Voters choose a candidate on their ballot, who may represent a political party or run independently."),

        ("What is an electoral district?",
         "An electoral district, also called a riding or constituency, is a geographic area represented by one Member of Parliament in the House of Commons.")
    ],

    "voting_intro": "Learn about voting in a Canadian federal election.",

    "voting_sections": [
        ("Who can vote?",
         "To vote in a Canadian federal election, a person must be a Canadian citizen, be at least 18 years old on election day, and prove their identity and address according to Elections Canada requirements."),

        ("Why is voting important?",
         "Voting is one way citizens participate in democracy. It allows voters to choose the person who represents their electoral district in the House of Commons."),

        ("Where do people vote?",
         "Voters can cast their ballots at assigned polling stations. Elections Canada also provides other voting methods, including advance polls and voting by mail, subject to its rules."),

        ("What happens at a polling station?",
         "Election workers verify the voter's eligibility and identity. The voter receives a ballot, marks their choice privately, and places the ballot in the ballot box."),

        ("Is voting private?",
         "Yes. A person's choice on a ballot is secret. Voters do not have to tell anyone which candidate they selected.")
    ],

    "voting_steps": [
        ("1. Check your registration",
         "Check your voter information and make sure you know the requirements."),
        ("2. Find your voting options",
         "Review your assigned polling location and the available voting methods."),
        ("3. Bring the required identification",
         "Follow Elections Canada's identification requirements."),
        ("4. Mark your ballot",
         "Choose one candidate and mark your ballot privately."),
        ("5. Submit your ballot",
         "Place your completed ballot in the ballot box.")
    ],

    "system_intro": "Discover how Canada's federal electoral system works.",

    "system_sections": [
        ("First-past-the-post",
         "Canada uses a voting system called first-past-the-post for federal elections. In each electoral district, the candidate who receives more votes than any other candidate wins that district. A candidate does not need more than 50% of the votes to win."),

        ("How are seats determined?",
         "Each electoral district elects one Member of Parliament. The number of seats a political party wins is based on how many districts its candidates win."),

        ("What is a majority government?",
         "A majority government occurs when a party, or a coalition of parties, holds more than half of the seats in the House of Commons."),

        ("What is a minority government?",
         "A minority government occurs when the governing party or group does not hold more than half of the seats. It needs support from members of other parties to maintain the confidence of the House."),

        ("What is an independent candidate?",
         "An independent candidate runs for election without representing a registered political party.")
    ],

    "results_intro": "Learn how election results are counted, reported and understood.",

    "results_sections": [
        ("How are votes counted?",
         "After voting ends, election workers count the ballots according to official procedures. The results are reported for each electoral district."),

        ("What is a riding result?",
         "A riding result shows how many votes each candidate received in one electoral district. The candidate with the most votes is elected as its Member of Parliament."),

        ("What is the popular vote?",
         "The popular vote is the total number or percentage of votes received by candidates or political parties across the country. It is different from the number of seats won."),

        ("What are seats in Parliament?",
         "A seat represents one elected position in the House of Commons. A party's seat total is the number of electoral districts won by its candidates."),

        ("What is an official result?",
         "Election results go through official reporting and validation procedures. Elections Canada publishes official information and results after the required processes.")
    ],

    "results_note": "This page explains how to understand election results. For actual election results, consult Elections Canada's official website.",

    "government_intro": "Discover the institutions and responsibilities that make up Canada's federal government.",

    "government_sections": [
        ("The three branches of government",
         "Canada's federal system has three branches. The legislative branch makes laws, the executive branch administers and carries out laws, and the judicial branch interprets laws and applies the Constitution."),

        ("The legislative branch",
         "The legislative branch is Parliament. It includes the Crown, the Senate and the House of Commons. Proposed federal laws are examined and debated through Parliament."),

        ("The executive branch",
         "The executive branch is responsible for putting laws and government decisions into action. It is led by the Prime Minister and Cabinet."),

        ("The judicial branch",
         "The judicial branch consists of independent courts. Courts interpret laws, resolve legal disputes and determine how the Constitution applies."),

        ("The Prime Minister",
         "The Prime Minister is the head of Canada's federal government. The Prime Minister leads Cabinet and helps set the government's priorities."),

        ("The Cabinet",
         "Cabinet is made up of the Prime Minister and ministers responsible for different areas of government, such as health, finance and transportation."),

        ("The Senate",
         "The Senate is the upper chamber of Parliament. Senators are appointed and review proposed federal legislation."),

        ("The House of Commons",
         "The House of Commons is the elected chamber of Parliament. Its Members of Parliament debate laws, represent their communities and hold the government accountable."),

        ("How does a bill become law?",
         "A bill is a proposed law. It goes through several stages of debate, study and voting. To become federal law, it must be approved by both the House of Commons and the Senate in the same form and receive Royal Assent.")
    ],

    "explore_intro": "Canada has different levels of government. Each level has its own responsibilities.",

    "explore_sections": [
        ("Federal government",
         "The federal government makes decisions about matters affecting the whole country. Examples include national defence, citizenship, criminal law and international relations."),

        ("Provincial and territorial governments",
         "Provincial and territorial governments are responsible for many regional matters. Examples include education, health care administration, provincial highways and natural resources, depending on constitutional responsibilities."),

        ("Municipal governments",
         "Municipal governments manage local services in cities and towns. Examples include local roads, public transit, parks, libraries, waste collection and local planning.")
    ],

    "explore_example_title": "Example: Who is responsible?",

    "explore_examples": [
        ("National defence", "Federal government"),
        ("Public schools", "Provincial or territorial government"),
        ("Local parks", "Municipal government"),
        ("Citizenship", "Federal government"),
        ("Local garbage collection", "Municipal government")
    ],

    "info_intro": "Find useful official resources to learn more about Canadian democracy.",

    "resources": [
        ("Elections Canada",
         "Official information about federal elections, voting, registration and results.",
         "https://www.elections.ca/"),

        ("House of Commons",
         "Learn about Members of Parliament, debates, legislation and the work of the House.",
         "https://www.ourcommons.ca/"),

        ("Parliament of Canada",
         "Explore Parliament, the Senate and Canada's parliamentary system.",
         "https://www.parl.ca/"),

        ("The Supreme Court of Canada",
         "Learn about Canada's highest court and its role in the judicial system.",
         "https://www.scc-csc.ca/"),

        ("Government of Canada",
         "Find federal government departments, programs and public information.",
         "https://www.canada.ca/")
    ],

    "search_label": "Search educational topics",
    "search_placeholder": "Example: Parliament, voting, Senate...",
    "search_button": "Search",
    "search_results": "Search results",
    "no_results": "No matching topics were found. Try another search.",
    "official_sources": "Official resources",
    "learn_more": "Learn more",
    "process_title": "The federal election process",
    "process_intro": "Here is a simplified overview of the main stages of a federal election.",
    "sources_title": "Sources and further learning"
},

"fr": {

    "navigation": "VOTEWISE CANADA",
    "home": "Accueil",
    "basics": "Les bases des élections",
    "voting": "Votre guide de vote",
    "system": "Le système électoral",
    "results": "Résultats électoraux",
    "government": "Le fonctionnement du gouvernement",
    "explore": "Explorer le Canada",
    "information": "Centre d'information",

    "hero_label": "COMPRENDRE LA DÉMOCRATIE",
    "hero_title": "La démocratie commence par la compréhension.",
    "hero_text": "Explorez les élections canadiennes, découvrez le fonctionnement du gouvernement et apprenez-en davantage sur les institutions démocratiques.",

    "home_title": "Explorer la démocratie canadienne",
    "home_text": "Découvrez les élections, le vote, le gouvernement et le système politique canadien grâce à des explications claires et accessibles.",
    "about_title": "À propos de VoteWise Canada",
    "about_text": "VoteWise Canada est un projet éducatif qui aide les gens à comprendre la démocratie canadienne grâce à des explications accessibles et à des renseignements fiables.",
    "footer": "VoteWise Canada | Un projet éducatif sur la démocratie canadienne.",

    "basics_intro": "Comprenez les notions essentielles des élections fédérales canadiennes.",

    "basics_sections": [
        ("Qu'est-ce qu'une élection fédérale?",
         "Une élection fédérale permet aux électeurs canadiens admissibles de choisir un représentant pour leur circonscription. Ces représentants deviennent des députés à la Chambre des communes. Les résultats de l'élection contribuent à déterminer qui peut former le gouvernement fédéral."),

        ("Qu'est-ce que le Parlement?",
         "Le Parlement est l'institution fédérale chargée d'adopter les lois au Canada. Il comprend trois parties : la Couronne, le Sénat et la Chambre des communes. Les Canadiens élisent les députés de la Chambre des communes. Les sénateurs sont nommés."),

        ("Qu'est-ce qu'un député?",
         "Un député représente les citoyens d'une circonscription fédérale. Les députés débattent des enjeux importants, examinent les projets de loi, votent sur les lois et représentent les préoccupations de leur communauté au Parlement."),

        ("Que sont les partis politiques?",
         "Les partis politiques sont des organisations qui rassemblent des personnes ayant des idées ou des objectifs politiques communs. Les partis présentent des candidats aux élections. Les électeurs choisissent un candidat sur leur bulletin de vote. Ce candidat peut représenter un parti ou être indépendant."),

        ("Qu'est-ce qu'une circonscription électorale?",
         "Une circonscription électorale, aussi appelée comté ou circonscription, est une zone géographique représentée par un député à la Chambre des communes.")
    ],

    "voting_intro": "Découvrez comment fonctionne le vote lors d'une élection fédérale canadienne.",

    "voting_sections": [
        ("Qui peut voter?",
         "Pour voter à une élection fédérale canadienne, une personne doit être citoyenne canadienne, avoir au moins 18 ans le jour de l'élection et prouver son identité et son adresse conformément aux exigences d'Élections Canada."),

        ("Pourquoi le vote est-il important?",
         "Le vote est une façon pour les citoyens de participer à la démocratie. Il permet aux électeurs de choisir la personne qui représentera leur circonscription à la Chambre des communes."),

        ("Où peut-on voter?",
         "Les électeurs peuvent voter dans leur bureau de scrutin désigné. Élections Canada offre également d'autres méthodes, notamment le vote par anticipation et le vote par la poste, selon ses règles."),

        ("Que se passe-t-il dans un bureau de scrutin?",
         "Les travailleurs électoraux vérifient l'admissibilité et l'identité de l'électeur. Celui-ci reçoit un bulletin de vote, fait son choix en privé et dépose son bulletin dans l'urne."),

        ("Le vote est-il secret?",
         "Oui. Le choix d'une personne sur son bulletin de vote est secret. Les électeurs ne sont pas obligés de dire pour quel candidat ils ont voté.")
    ],

    "voting_steps": [
        ("1. Vérifier son inscription",
         "Vérifiez vos renseignements électoraux et les exigences applicables."),
        ("2. Trouver ses options de vote",
         "Consultez votre lieu de vote et les méthodes de vote disponibles."),
        ("3. Apporter les pièces d'identité nécessaires",
         "Respectez les exigences d'identification d'Élections Canada."),
        ("4. Remplir son bulletin",
         "Choisissez un candidat et marquez votre bulletin en privé."),
        ("5. Déposer son bulletin",
         "Placez votre bulletin rempli dans l'urne.")
    ],

    "system_intro": "Découvrez le fonctionnement du système électoral fédéral canadien.",

    "system_sections": [
        ("Le scrutin majoritaire uninominal à un tour",
         "Le Canada utilise un système appelé scrutin majoritaire uninominal à un tour pour les élections fédérales. Dans chaque circonscription, le candidat qui obtient plus de votes que les autres candidats remporte cette circonscription. Il n'est pas nécessaire d'obtenir plus de 50 % des votes pour gagner."),

        ("Comment les sièges sont-ils déterminés?",
         "Chaque circonscription élit un député. Le nombre de sièges remportés par un parti dépend du nombre de circonscriptions gagnées par ses candidats."),

        ("Qu'est-ce qu'un gouvernement majoritaire?",
         "Un gouvernement majoritaire est formé lorsqu'un parti, ou une coalition de partis, détient plus de la moitié des sièges à la Chambre des communes."),

        ("Qu'est-ce qu'un gouvernement minoritaire?",
         "Un gouvernement minoritaire est formé lorsque le parti ou le groupe au pouvoir ne détient pas plus de la moitié des sièges. Il doit obtenir l'appui de députés d'autres partis pour conserver la confiance de la Chambre."),

        ("Qu'est-ce qu'un candidat indépendant?",
         "Un candidat indépendant se présente à une élection sans représenter un parti politique enregistré.")
    ],

    "results_intro": "Découvrez comment les résultats électoraux sont comptés, publiés et interprétés.",

    "results_sections": [
        ("Comment les votes sont-ils comptés?",
         "Après la fermeture des bureaux de vote, les travailleurs électoraux comptent les bulletins selon les procédures officielles. Les résultats sont publiés pour chaque circonscription."),

        ("Qu'est-ce qu'un résultat de circonscription?",
         "Un résultat de circonscription indique le nombre de votes obtenus par chaque candidat dans une circonscription électorale. Le candidat qui obtient le plus de votes est élu député."),

        ("Qu'est-ce que le vote populaire?",
         "Le vote populaire représente le nombre total ou le pourcentage de votes obtenus par les candidats ou les partis politiques dans l'ensemble du pays. Il est différent du nombre de sièges remportés."),

        ("Que sont les sièges au Parlement?",
         "Un siège représente un poste élu à la Chambre des communes. Le nombre de sièges d'un parti correspond au nombre de circonscriptions remportées par ses candidats."),

        ("Qu'est-ce qu'un résultat officiel?",
         "Les résultats électoraux font l'objet de procédures officielles de déclaration et de validation. Élections Canada publie les renseignements et résultats officiels après les étapes nécessaires.")
    ],

    "results_note": "Cette page explique comment comprendre les résultats électoraux. Pour consulter les résultats réels, visitez le site officiel d'Élections Canada.",

    "government_intro": "Découvrez les institutions et les responsabilités du gouvernement fédéral canadien.",

    "government_sections": [
        ("Les trois pouvoirs du gouvernement",
         "Le système fédéral canadien comprend trois pouvoirs. Le pouvoir législatif adopte les lois, le pouvoir exécutif administre et applique les lois, et le pouvoir judiciaire interprète les lois et applique la Constitution."),

        ("Le pouvoir législatif",
         "Le pouvoir législatif est le Parlement. Il comprend la Couronne, le Sénat et la Chambre des communes. Les projets de loi fédéraux sont examinés et débattus au Parlement."),

        ("Le pouvoir exécutif",
         "Le pouvoir exécutif est responsable de mettre en œuvre les lois et les décisions gouvernementales. Il est dirigé par le premier ministre et le Cabinet."),

        ("Le pouvoir judiciaire",
         "Le pouvoir judiciaire est composé de tribunaux indépendants. Les tribunaux interprètent les lois, règlent les différends juridiques et déterminent comment la Constitution s'applique."),

        ("Le premier ministre",
         "Le premier ministre est le chef du gouvernement fédéral du Canada. Il dirige le Cabinet et contribue à établir les priorités du gouvernement."),

        ("Le Cabinet",
         "Le Cabinet est composé du premier ministre et de ministres responsables de différents domaines du gouvernement, comme la santé, les finances et les transports."),

        ("Le Sénat",
         "Le Sénat est la chambre haute du Parlement. Les sénateurs sont nommés et examinent les projets de loi fédéraux."),

        ("La Chambre des communes",
         "La Chambre des communes est la chambre élue du Parlement. Ses députés débattent des lois, représentent leurs communautés et demandent des comptes au gouvernement."),

        ("Comment un projet de loi devient-il une loi?",
         "Un projet de loi est une proposition de loi. Il passe par plusieurs étapes de débat, d'étude et de vote. Pour devenir une loi fédérale, il doit être adopté dans la même forme par la Chambre des communes et le Sénat, puis recevoir la sanction royale.")
    ],

    "explore_intro": "Le Canada possède différents ordres de gouvernement. Chaque ordre a ses propres responsabilités.",

    "explore_sections": [
        ("Le gouvernement fédéral",
         "Le gouvernement fédéral prend des décisions concernant l'ensemble du pays. Ses responsabilités comprennent notamment la défense nationale, la citoyenneté, le droit criminel et les relations internationales."),

        ("Les gouvernements provinciaux et territoriaux",
         "Les gouvernements provinciaux et territoriaux sont responsables de nombreux domaines régionaux. Parmi les exemples figurent l'éducation, l'administration des soins de santé, les routes provinciales et les ressources naturelles, selon les responsabilités constitutionnelles."),

        ("Les gouvernements municipaux",
         "Les gouvernements municipaux gèrent les services locaux dans les villes et les municipalités. Parmi les exemples figurent les routes locales, le transport en commun, les parcs, les bibliothèques, la collecte des déchets et l'aménagement local.")
    ],

    "explore_example_title": "Exemple : Qui est responsable?",

    "explore_examples": [
        ("Défense nationale", "Gouvernement fédéral"),
        ("Écoles publiques", "Gouvernement provincial ou territorial"),
        ("Parcs locaux", "Gouvernement municipal"),
        ("Citoyenneté", "Gouvernement fédéral"),
        ("Collecte locale des déchets", "Gouvernement municipal")
    ],

    "info_intro": "Trouvez des ressources officielles pour en apprendre davantage sur la démocratie canadienne.",

    "resources": [
        ("Élections Canada",
         "Renseignements officiels sur les élections fédérales, le vote, l'inscription et les résultats.",
         "https://www.elections.ca/"),

        ("Chambre des communes",
         "Découvrez les députés, les débats, les lois et le travail de la Chambre.",
         "https://www.ourcommons.ca/"),

        ("Parlement du Canada",
         "Explorez le Parlement, le Sénat et le système parlementaire canadien.",
         "https://www.parl.ca/"),

        ("Cour suprême du Canada",
         "Découvrez la plus haute cour du Canada et son rôle dans le système judiciaire.",
         "https://www.scc-csc.ca/"),

        ("Gouvernement du Canada",
         "Trouvez les ministères, les programmes et les renseignements du gouvernement fédéral.",
         "https://www.canada.ca/")
    ],

    "search_label": "Rechercher des sujets éducatifs",
    "search_placeholder": "Exemple : Parlement, vote, Sénat...",
    "search_button": "Rechercher",
    "search_results": "Résultats de recherche",
    "no_results": "Aucun sujet correspondant n'a été trouvé. Essayez une autre recherche.",
    "official_sources": "Ressources officielles",
    "learn_more": "En savoir plus",
    "process_title": "Le processus électoral fédéral",
    "process_intro": "Voici un aperçu simplifié des principales étapes d'une élection fédérale.",
    "sources_title": "Sources et ressources supplémentaires"
}

}

t = content[lang]

# =========================================================
# NAVIGATION
# =========================================================

pages = [
    t["home"],
    t["basics"],
    t["voting"],
    t["system"],
    t["results"],
    t["government"],
    t["explore"],
    t["information"]
]

st.sidebar.markdown("## 🇨🇦 VoteWise Canada")
selected_page = st.sidebar.radio(
    t["navigation"],
    pages
)

st.sidebar.markdown("---")
st.sidebar.caption(
    "Canada • Democracy • Education"
    if lang == "en"
    else "Canada • Démocratie • Éducation"
)

# =========================================================
# REUSABLE PAGE FUNCTIONS
# =========================================================

def show_hero(title, description):
    st.markdown(f"""
    <div class="hero">
        <p class="eyebrow">VOTEWISE CANADA</p>
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def show_sections(sections):
    for heading, description in sections:
        with st.expander(heading, expanded=False):
            st.write(description)


def show_steps(steps):
    for heading, description in steps:
        st.markdown(f"### {heading}")
        st.write(description)


def show_resources(resources):
    for name, description, url in resources:
        with st.container():
            st.markdown(f"### {name}")
            st.write(description)
            st.link_button(
                t["learn_more"],
                url
            )
            st.markdown("---")


# =========================================================
# HOME PAGE
# =========================================================

if selected_page == t["home"]:

    st.markdown("## 🇨🇦 VoteWise Canada")

    show_hero(
        t["hero_title"],
        t["hero_text"]
    )

    st.markdown(f"## {t['home_title']}")
    st.write(t["home_text"])

    home_cards = [
        (t["basics"], t["basics_intro"]),
        (t["voting"], t["voting_intro"]),
        (t["system"], t["system_intro"]),
        (t["results"], t["results_intro"]),
        (t["government"], t["government_intro"]),
        (t["explore"], t["explore_intro"]),
        (t["information"], t["info_intro"])
    ]

    columns = st.columns(2)

    for i, (heading, description) in enumerate(home_cards):
        with columns[i % 2]:
            st.markdown(f"""
            <div class="info-card">
                <h3>{heading}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(f"## {t['about_title']}")
    st.write(t["about_text"])


# =========================================================
# ELECTION BASICS
# =========================================================

elif selected_page == t["basics"]:

    show_hero(
        t["basics"],
        t["basics_intro"]
    )

    show_sections(t["basics_sections"])

    st.markdown("---")
    st.markdown(f"## {t['official_sources']}")

    st.write(
        "Elections Canada"
        if lang == "en"
        else "Élections Canada"
    )

    st.link_button(
        "Elections Canada / Élections Canada",
        "https://www.elections.ca/"
    )


# =========================================================
# YOUR VOTING GUIDE
# =========================================================

elif selected_page == t["voting"]:

    show_hero(
        t["voting"],
        t["voting_intro"]
    )

    st.markdown(f"## {t['process_title']}")
    st.write(t["process_intro"])

    show_steps(t["voting_steps"])

    st.markdown("---")
    st.markdown("## " + (
        "Important voting information"
        if lang == "en"
        else "Renseignements importants sur le vote"
    ))

    show_sections(t["voting_sections"])

    st.link_button(
        "Elections Canada / Élections Canada",
        "https://www.elections.ca/"
    )


# =========================================================
# ELECTORAL SYSTEM
# =========================================================

elif selected_page == t["system"]:

    show_hero(
        t["system"],
        t["system_intro"]
    )

    show_sections(t["system_sections"])

    st.markdown("---")
    st.markdown(
        "## " + (
            "Understanding the electoral system"
            if lang == "en"
            else "Comprendre le système électoral"
        )
    )

    st.write(
        "In the federal system, each electoral district elects one MP. The total number of seats won by each party helps determine which party or group can form government."
        if lang == "en"
        else "Dans le système fédéral, chaque circonscription élit un député. Le nombre total de sièges remportés par chaque parti contribue à déterminer quel parti ou groupe peut former le gouvernement."
    )

    st.link_button(
        "Elections Canada / Élections Canada",
        "https://www.elections.ca/"
    )


# =========================================================
# ELECTION RESULTS
# =========================================================

elif selected_page == t["results"]:

    show_hero(
        t["results"],
        t["results_intro"]
    )

    show_sections(t["results_sections"])

    st.info(t["results_note"])

    st.link_button(
        "Official election results / Résultats officiels",
        "https://www.elections.ca/"
    )


# =========================================================
# HOW GOVERNMENT WORKS
# =========================================================

elif selected_page == t["government"]:

    show_hero(
        t["government"],
        t["government_intro"]
    )

    show_sections(t["government_sections"])

    st.markdown("---")
    st.markdown(f"## {t['official_sources']}")

    st.link_button(
        "House of Commons / Chambre des communes",
        "https://www.ourcommons.ca/"
    )


# =========================================================
# EXPLORE CANADA
# =========================================================

elif selected_page == t["explore"]:

    show_hero(
        t["explore"],
        t["explore_intro"]
    )

    show_sections(t["explore_sections"])

    st.markdown("---")
    st.markdown(f"## {t['explore_example_title']}")

    for responsibility, government in t["explore_examples"]:
        st.markdown(f"**{responsibility}**")
        st.write(government)
        st.markdown("---")


# =========================================================
# INFORMATION CENTRE
# =========================================================

elif selected_page == t["information"]:

    show_hero(
        t["information"],
        t["info_intro"]
    )

    st.markdown(f"## {t['search_label']}")

    search_term = st.text_input(
        t["search_label"],
        placeholder=t["search_placeholder"]
    )

    if search_term:

        all_sections = []

        for page_name, section_list in [
            (t["basics"], t["basics_sections"]),
            (t["voting"], t["voting_sections"]),
            (t["system"], t["system_sections"]),
            (t["results"], t["results_sections"]),
            (t["government"], t["government_sections"]),
            (t["explore"], t["explore_sections"])
        ]:

            for heading, description in section_list:
                all_sections.append(
                    (page_name, heading, description)
                )

        matches = []

        for page_name, heading, description in all_sections:

            searchable_text = (
                page_name + " " + heading + " " + description
            ).lower()

            if search_term.lower() in searchable_text:
                matches.append(
                    (page_name, heading, description)
                )

        st.markdown(f"### {t['search_results']}")

        if matches:
            for page_name, heading, description in matches:
                with st.expander(f"{page_name} — {heading}"):
                    st.write(description)
        else:
            st.warning(t["no_results"])

    st.markdown("---")
    st.markdown(f"## {t['sources_title']}")

    show_resources(t["resources"])


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")
st.caption(t["footer"])
