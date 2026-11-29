"""Exécuter le notebook avec l'interpréteur et les dépendances de ce terminal."""

import asyncio
import sys
from pathlib import Path

import nbformat
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpec
from nbclient import NotebookClient


if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

racine = Path(__file__).resolve().parents[1]
chemin = racine / "01_ventes_noel.ipynb"
notebook = nbformat.read(chemin, as_version=4)
# Utiliser ce Python, même si un autre noyau Jupyter est installé sur le PC.
gestionnaire = KernelManager(kernel_name="python3")
gestionnaire._kernel_spec = KernelSpec(
    argv=[sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
    display_name="Python du projet", language="python",
)
try:
    NotebookClient(
        notebook, km=gestionnaire, timeout=180,
        resources={"metadata": {"path": str(racine)}},
    ).execute()
finally:
    if gestionnaire.has_kernel:
        gestionnaire.shutdown_kernel(now=True)
nbformat.validate(notebook)
nbformat.write(notebook, chemin)
print(f"Notebook exécuté sans erreur : {chemin.name}")
