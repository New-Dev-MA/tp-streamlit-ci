
from pathlib import Path
from streamlit.testing.v1 import AppTest

# Chemin absolu vers le fichier app.py
APP_PATH = Path(__file__).resolve().parent.parent / "app.py"

def test_interface_streamlit():
    at = AppTest.from_file(APP_PATH).run()

    assert not at.exception
    assert at.title[0].value == "Tableau de bord des ventes"
