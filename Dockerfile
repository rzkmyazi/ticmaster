# ============================================================================
# TIC MASTER — image de production
#
# Cette image contient TOUT le nécessaire : le site démarre sans avoir besoin
# d'aller chercher quoi que ce soit ailleurs. C'est la fin de la dépendance à
# PythonAnywhere (le build de Render téléchargeait l'archive de PythonAnywhere ;
# quand PythonAnywhere est tombé, Render est tombé avec lui).
#
# Construction :  docker build -t ticmaster .
# Essai local :   docker run -p 8000:8000 --env-file .env ticmaster
# ============================================================================
FROM python:3.12-slim

# Fuseau horaire d'Antananarivo : les dates affichées aux apprenants doivent
# être les leurs, pas celles du serveur.
ENV TZ=Indian/Antananarivo \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Dépendances système minimales : gunicorn n'en a pas besoin, mais la
# compression des images téléversées et le chiffrement en demandent.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        tzdata libjpeg62-turbo zlib1g curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# On installe les dépendances AVANT de copier le code : tant que
# requirements.txt ne change pas, Docker réutilise la couche et le déploiement
# passe de plusieurs minutes à quelques secondes.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Le code, maintenant.
COPY . .

# Le volume persistant (base + fichiers envoyés) se monte sur /data.
RUN mkdir -p /app/uploads /app/instance /data/uploads

# Un utilisateur non privilégié : si l'application est compromise, l'attaquant
# n'obtient pas root dans le conteneur.
RUN useradd --create-home --uid 10001 ticmaster \
    && chown -R ticmaster:ticmaster /app /data
USER ticmaster

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -fsS http://127.0.0.1:${PORT:-8000}/sante || exit 1

# Le script prépare la base puis lance gunicorn. Il est séparé pour rester
# lisible et testable.
CMD ["./demarrer.sh"]
