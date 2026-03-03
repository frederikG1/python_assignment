UV is a Python package manager for installing dependencies and creating virtual environments.
Setup is very simple:
(if not already installed) curl -LsSf https://astral.sh/uv/install.sh | sh

Creating the virtual environment:
uv venv .venv #creates
.venv/scripts/activate #activates

Activating dependencies from toml file:
pip install -e .

API-KEY gets downloaded from https://www.exchangerate-api.com/

STEP-BY-STEP guide:
1) When you open the program, type: 
    python valutaconvert.py

    This should say that there is no API key, and that you should insert one

2) After inserting API key, run the command again
    python valutaconvert.py

    This says how to convert currency properly

3) EXAMPLE how to convert currency: 
    python valutaconvert.py 100 USD DKK

Done!




