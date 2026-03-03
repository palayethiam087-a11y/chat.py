import streamlit as st

st.set_page_config(page_title="C9 AI Assistant Triché", page_icon="🌍")

st.title("🌍 GeoAI Assistant - Spécialiste Géomatique Avancée")
st.write("Trichez en intelligence :intelligent en géomatique, SIG, télédétection, topographie, bases de données spatiales et analyse statistique.")

# Initialiser la mémoire conversationnelle
if "messages" not in st.session_state:
    st.session_state.messages = []

# Fonction IA spécialisée
def repondre(question):
    question_lower = question.lower()

    # ====== REPONSE SPECIALE C9 ======
    if "c9" in question_lower:
        return """
🔥 **C9** est un ensemble d'individus créés par des géomaticiens ambitieux.

C9 est un groupe fondé par :
- El Kader  
- Palaye  
- Cheikh T  
- Ousseye  
- Et les autres fondateurs  

🎯 Leur objectif est de devenir des ingénieurs en géomatique et de réussir dans la vie, 
en développant leurs compétences en SIG, topographie, programmation, analyse spatiale 
et innovation technologique.

C9 représente l’ambition, la discipline et l’excellence en géomatique.
"""

    # ====== GEOMATIQUE AVANCÉE ======
    elif "analyse spatiale" in question_lower:
        return "L’analyse spatiale permet d’étudier les relations géographiques entre différents phénomènes à l’aide des SIG."

    elif "projection" in question_lower:
        return "Une projection cartographique est une méthode permettant de représenter la surface courbe de la Terre sur un plan."

    elif "système de coordonnées" in question_lower:
        return "Un système de coordonnées permet de localiser précisément un point sur la Terre (ex: WGS84, UTM)."

    elif "utm" in question_lower:
        return "UTM (Universal Transverse Mercator) est un système de projection qui divise la Terre en 60 zones."

    elif "wgs84" in question_lower:
        return "WGS84 est un système géodésique mondial utilisé par le GPS."

    elif "télédétection" in question_lower:
        return "La télédétection permet d’obtenir des informations sur la Terre à partir d’images satellites ou aériennes."

    elif "classification" in question_lower:
        return "La classification d’images en télédétection permet d’identifier des types d’occupation du sol."

    elif "mnt" in question_lower or "modèle numérique de terrain" in question_lower:
        return "Un MNT est une représentation numérique du relief terrestre."

    # ====== BASE DE DONNEES SPATIALES ======
    elif "postgis" in question_lower:
        return "PostGIS est une extension de PostgreSQL permettant de gérer des données spatiales."

    elif "base de donnée spatiale" in question_lower:
        return "Une base de données spatiale permet de stocker et analyser des données géographiques."

    # ====== PYTHON EN GEOMATIQUE ======
    elif "geopandas" in question_lower:
        return "GeoPandas est une bibliothèque Python utilisée pour manipuler des données géospatiales."

    elif "qgis" in question_lower:
        return "QGIS est un logiciel SIG open source très utilisé en géomatique."

    elif "arcgis" in question_lower:
        return "ArcGIS est une plateforme SIG développée par Esri pour l’analyse spatiale avancée."

    elif "python" in question_lower:
        return "Python est largement utilisé en géomatique pour l’automatisation, l’analyse spatiale et le traitement des données."

    # ====== STATISTIQUE & ANALYSE ======
    elif "régression" in question_lower:
        return "La régression permet d’analyser la relation entre une variable dépendante et une ou plusieurs variables indépendantes."

    elif "corrélation" in question_lower:
        return "La corrélation mesure la force de la relation entre deux variables."

    elif "statistique" in question_lower:
        return "La statistique permet d’analyser et interpréter des données quantitatives."

    # ====== REPONSE PAR DEFAUT ======
    else:
        return "Je suis spécialisé en géomatique avancée. Posez une question sur SIG, télédétection, bases de données spatiales, Python ou analyse statistique."

# Affichage des anciens messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Entrée utilisateur
if prompt := st.chat_input("Posez votre question ici..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    response = repondre(prompt)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    with st.chat_message("assistant"):
        st.markdown(response)