FROM python:3.10-slim

WORKDIR /app

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source
COPY . .

# CRUCIAL : On informe Docker que l'API écoute sur le port 5000
EXPOSE 5000

# On lance l'application Flask au lieu des tests
CMD ["python", "app/main.py"]