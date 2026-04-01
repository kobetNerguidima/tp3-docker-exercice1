from flask import Flask, request, jsonify
# IMPORTANT : Ajoute "delete_task" à l'importation ici
from tasks import add_task, get_tasks, delete_task 

app = Flask(__name__)

# 1. Lister les tâches (GET)
@app.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify(get_tasks())

# 2. Créer une tâche (POST)
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.json
    if not data or "task" not in data:
        return jsonify({"error": "Données invalides"}), 400
    task = add_task(data["task"])
    return jsonify({"task": task}), 201

# 3. Supprimer une tâche (DELETE) - AJOUT POUR L'EXO 2
@app.route("/tasks/<string:task_name>", methods=["DELETE"])
def remove_task(task_name):
    # Appelle la fonction delete_task que tu as définie dans tasks.py
    result = delete_task(task_name)
    
    # On vérifie si la tâche existait (si ta fonction renvoie la liste ou un booléen)
    return jsonify({"message": f"Tentative de suppression de : {task_name}", "current_tasks": result}), 200

if __name__ == "__main__":
    # host="0.0.0.0" est crucial pour Docker
    app.run(host="0.0.0.0", port=5000)