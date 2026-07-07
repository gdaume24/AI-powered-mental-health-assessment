"""Reusable example payloads for the prediction API.

Keep sample request bodies here so the API routes stay focused on behavior and
tests can reuse the same documented payloads without duplicating dictionaries.
"""

PREDICTION_EXAMPLE = {
    "Age": 25,
    "Gender": "Homme",
    "self_employed": "Oui",
    "family_history": "Oui",
    "work_interfere": "Souvent",
    "no_employees": "1-5",
    "remote_work": "Oui",
    "tech_company": "Oui",
    "benefits": "Oui",
    "care_options": "Oui",
    "wellness_program": "Oui",
    "seek_help": "Oui",
    "anonymity": "Oui",
    "leave": "Très facilement",
    "mental_health_consequence": "Oui",
    "phys_health_consequence": "Oui",
    "coworkers": "Oui",
    "supervisor": "Oui",
    "mental_health_interview": "Oui",
    "phys_health_interview": "Oui",
    "mental_vs_physical": "Oui",
    "obs_consequence": "Oui",
    "id_user": 2,
}

PREDICTION_TEST_EXAMPLE = {
    **PREDICTION_EXAMPLE,
    "Age": 55,
    "Gender": "Femme",
    "self_employed": "Non",
    "family_history": "Non",
    "remote_work": "Non",
    "tech_company": "Non",
    "benefits": "Non",
    "care_options": "Non",
    "wellness_program": "Non",
}
