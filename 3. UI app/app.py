import os
import pickle
import sqlite3
from pathlib import Path
from typing import Any

import requests
import streamlit as st
import streamlit_authenticator as stauth

from mental_health_assessment.paths import PREDICTION_DB_PATH

APP_DIR = Path(__file__).resolve().parent
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")
# Mode démo public : pas d'écran de connexion, le visiteur utilise le compte de démonstration n°1.
DEMO_MODE = os.getenv("DEMO_MODE", "false").lower() in {"1", "true", "yes"}
PREDICTIONS_DB_PATH = PREDICTION_DB_PATH

USERS = [
    {"name": "Peter Parker", "username": "pparker"},
    {"name": "Rebecca Miller", "username": "rmiller"},
]


def load_credentials() -> dict[str, dict[str, dict[str, str]]]:
    """Load demo user credentials for Streamlit Authenticator."""
    passwords_path = APP_DIR / "hashed_pw.pkl"
    with passwords_path.open("rb") as file:
        hashed_passwords = pickle.load(file)

    return {
        "usernames": {
            user["username"]: {"name": user["name"], "password": hashed_passwords[index]}
            for index, user in enumerate(USERS)
        }
    }


def get_user_id(username: str) -> int:
    """Return the SQLite user id linked to the authenticated username."""
    with sqlite3.connect(PREDICTIONS_DB_PATH) as conn:
        row = conn.execute("SELECT id_user FROM user WHERE identifiant = ?", (username,)).fetchone()

    if row is None:
        raise ValueError(f"Utilisateur introuvable dans la base SQLite : {username}")
    return int(row[0])


def build_questionnaire_payload(id_user: int) -> dict[str, Any]:
    """Render the questionnaire and return the payload expected by the API."""
    st.title("Évaluation du besoin de traitement en santé mentale")
    st.caption(
        "Cette application estime, à partir d'un questionnaire professionnel, "
        "si les réponses indiquent un possible besoin d'accompagnement ou de traitement."
    )

    age = st.number_input("Quel est votre âge ?", min_value=1, max_value=120, value=25, step=1)

    st.write("##")
    gender = st.radio("Genre", ["Homme", "Femme", "Autre"])

    st.write("##")
    self_employed = st.radio("Êtes-vous travailleur indépendant ?", ["Oui", "Non", "Autre"])

    st.write("##")
    family_history = st.radio("Avez-vous des antécédents de problèmes de santé mentale dans la famille ?", ["Oui", "Non"])

    st.write("##")
    work_interfere = st.radio(
        "Si vous avez un problème de santé mentale, sentez-vous que cela interfère avec votre travail ?",
        ["Souvent", "Parfois", "Rarement", "Jamais", "Non concerné"],
    )

    st.write("##")
    no_employees = st.radio(
        "Combien d'employés votre entreprise ou organisation possède-t-elle ?",
        ["1-5", "6-25", "26-100", "100-500", "500-1000", "Plus de 1000"],
    )

    st.write("##")
    remote_work = st.radio("Travaillez-vous à distance au moins 50 % du temps ?", ["Oui", "Non"])

    st.write("##")
    tech_company = st.radio("Votre employeur est-il principalement une entreprise technologique ?", ["Oui", "Non"])

    st.write("##")
    benefits = st.radio("Votre employeur offre-t-il des prestations en matière de santé mentale ?", ["Oui", "Non", "Je ne sais pas"])

    st.write("##")
    care_options = st.radio("Connaissez-vous ces prestations ?", ["Oui", "Non", "Je ne suis pas sûr"])

    st.write("##")
    wellness_program = st.radio(
        "Votre employeur a-t-il déjà abordé la santé mentale dans un programme de bien-être ?",
        ["Oui", "Non", "Je ne sais pas"],
    )

    st.write("##")
    seek_help = st.radio(
        "Votre employeur propose-t-il des ressources pour s'informer ou demander de l'aide ?",
        ["Oui", "Non", "Je ne sais pas"],
    )

    st.write("##")
    anonymity = st.radio(
        "Votre anonymat est-il protégé si vous utilisez des ressources de santé mentale ?",
        ["Oui", "Non", "Je ne sais pas"],
    )

    st.write("##")
    leave = st.radio(
        "Est-il facile pour vous de prendre un congé médical pour un problème de santé mentale ?",
        ["Très facilement", "Assez facilement", "Assez difficilement", "Très difficilement", "Je ne sais pas"],
    )

    st.write("##")
    mental_health_consequence = st.radio(
        "Parler d'un problème de santé mentale à votre employeur aurait-il des conséquences négatives ?",
        ["Oui", "Non", "Peut-être"],
    )

    st.write("##")
    phys_health_consequence = st.radio(
        "Parler d'un problème de santé physique à votre employeur aurait-il des conséquences négatives ?",
        ["Oui", "Non", "Peut-être"],
    )

    st.write("##")
    coworkers = st.radio("Seriez-vous prêt à discuter d'un problème de santé mentale avec vos collègues ?", ["Oui", "Non", "Certains d'entre eux"])

    st.write("##")
    supervisor = st.radio("Seriez-vous prêt à discuter d'un problème de santé mentale avec votre hiérarchie ?", ["Oui", "Non", "Certains d'entre eux"])

    st.write("##")
    mental_health_interview = st.radio("En parleriez-vous à un employeur potentiel lors d'un entretien ?", ["Oui", "Non", "Peut-être"])

    st.write("##")
    phys_health_interview = st.radio("Parleriez-vous d'un problème de santé physique lors d'un entretien ?", ["Oui", "Non", "Peut-être"])

    st.write("##")
    mental_vs_physical = st.radio("Votre employeur prend-il autant au sérieux la santé mentale que la santé physique ?", ["Oui", "Non", "Je ne sais pas"])

    st.write("##")
    obs_consequence = st.radio(
        "Avez-vous observé des conséquences négatives pour des collègues concernés par des troubles mentaux ?",
        ["Oui", "Non"],
    )

    return {
        "Age": age,
        "Gender": gender,
        "self_employed": self_employed,
        "family_history": family_history,
        "work_interfere": work_interfere,
        "no_employees": no_employees,
        "remote_work": remote_work,
        "tech_company": tech_company,
        "benefits": benefits,
        "care_options": care_options,
        "wellness_program": wellness_program,
        "seek_help": seek_help,
        "anonymity": anonymity,
        "leave": leave,
        "mental_health_consequence": mental_health_consequence,
        "phys_health_consequence": phys_health_consequence,
        "coworkers": coworkers,
        "supervisor": supervisor,
        "mental_health_interview": mental_health_interview,
        "phys_health_interview": phys_health_interview,
        "mental_vs_physical": mental_vs_physical,
        "obs_consequence": obs_consequence,
        "id_user": id_user,
    }


def show_prediction_result(payload: dict[str, Any]) -> None:
    """Call the FastAPI prediction endpoint and display the result."""
    try:
        response = requests.post(f"{API_BASE_URL}/predict", params={"input_data": str(payload)}, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        st.error(f"Impossible de contacter l'API de prédiction : {exc}")
        return

    prediction = response.json().get("prediction")
    if prediction == "Yes":
        st.warning("Le modèle indique un possible besoin de traitement ou d'accompagnement en santé mentale.")
    elif prediction == "No":
        st.success("Le modèle n'indique pas de besoin de traitement en santé mentale d'après ces réponses.")
    else:
        st.info(f"Résultat retourné par le modèle : {prediction}")

    st.caption("Ce résultat est une estimation issue d'un modèle de démonstration et ne remplace pas l'avis d'un professionnel de santé.")


st.set_page_config(page_title="Santé mentale au travail · démo IA", page_icon=str(APP_DIR / "favicon.png"))

if DEMO_MODE:
    id_user = 1
    st.info("Démo publique : aucune connexion requise. Les réponses ne sont pas liées à votre identité.")
else:
    credentials = load_credentials()
    authenticator = stauth.Authenticate(
        credentials,
        cookie_name="mental_health_assessment",
        cookie_key=os.getenv("AUTH_COOKIE_KEY", "demo-cookie-key"),
        cookie_expiry_days=1,
    )

    authenticator.login(
        location="main",
        fields={
            "Form name": "Connexion",
            "Username": "Identifiant",
            "Password": "Mot de passe",
            "Login": "Se connecter",
        },
    )

    authentication_status = st.session_state.get("authentication_status")
    username = st.session_state.get("username")
    name = st.session_state.get("name")

    if authentication_status is False:
        st.error("Identifiant ou mot de passe incorrect.")
        st.stop()

    if authentication_status is not True:
        st.info("Connectez-vous pour accéder au questionnaire.")
        st.stop()

    if username is None:
        st.error("Connexion invalide : identifiant utilisateur manquant.")
        st.stop()

    try:
        id_user = get_user_id(username)
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    col1, col2 = st.columns([4, 2])
    with col1:
        authenticator.logout(button_name="Se déconnecter", location="main")
    with col2:
        st.text(f"Bienvenue {name}")

questionnaire_payload = build_questionnaire_payload(id_user)

if st.button("Lancer l'évaluation"):
    show_prediction_result(questionnaire_payload)