from tasks import add_task, get_tasks, delete_task

def test_add_task():
    # Test de l'ajout
    add_task("tache-test")
    assert "tache-test" in get_tasks()

def test_delete_task():
    # Test de la suppression (Exo 2)
    add_task("test-delete")
    delete_task("test-delete")
    assert "test-delete" not in get_tasks()