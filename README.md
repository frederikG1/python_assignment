UV is a Python package manager for installing dependencies and creating virtual environments.
Setup is very simple:
(if not already installed) curl -LsSf https://astral.sh/uv/install.sh | sh

Creating the virtual environment:
uv venv .venv #creates
.venv/scripts/activate #activates

python-dotenv gets installed, which handles reading of .env files into the virtual environment