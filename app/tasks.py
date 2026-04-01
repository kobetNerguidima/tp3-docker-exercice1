tasks = ['task1', 'task2']

def add_task(task):
    tasks.append(task)
    return task

def get_tasks():
    return tasks

def delete_task(task_to_delete):
    if task_to_delete in tasks:
        tasks.remove(task_to_delete)
        return True # Succès
    return False # La tâche n'existait pas