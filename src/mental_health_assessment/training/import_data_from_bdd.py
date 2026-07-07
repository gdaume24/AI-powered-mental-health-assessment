import pandas as pd
import sys
import os
import sqlite3
import inspect

currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)
bdd_path = os.path.join(parentdir, "bdd_sqlite", "db.db")
from mental_health_assessment import nettoyage_df

def charger_donnees(chemin_bdd):

    con = sqlite3.connect(chemin_bdd)
    df = pd.read_sql_query("SELECT * from questionnaires", con)
    con.close()
    print("Le jeu de donnée a été chargé à partir de la base de données.")

    return df

