import pickle
from pathlib import Path

import streamlit_authenticator as stauth

passwords = ["abc123", "def456"]

hashed_passwords = stauth.Hasher().hash_list(passwords)

file_path = Path(__file__).parent / "hashed_pw.pkl"
with file_path.open("wb") as file:
    pickle.dump(hashed_passwords, file)
