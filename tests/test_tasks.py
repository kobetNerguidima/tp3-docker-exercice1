import sys
import os

# Ajoute le dossier 'app' au chemin de recherche de Python pour que pytest le trouve
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))

from tasks import add_task, get_tasks, delete_task

def test_add_task():
    """Vérifie que l'ajout d'une tâche fonctionne (Exercice 1)"""
    add_task("tache-test")
    assert "tache-test" in get_tasks()

def test_delete_task():
    """Vérifie que la suppression d'une tâche fonctionne (Exercice 2)"""
    # 1. On ajoute une tâche spécifique
    add_task("test-delete")
    # 2. On la supprime avec ta nouvelle fonction
    delete_task("test-delete")
    # 3. On vérifie qu'elle n'est plus présente dans la liste
    assert "test-delete" not in get_tasks()