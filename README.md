# CV Analyzer Backend 🧠📄

Backend du projet **CV Analyzer**, une application d’analyse automatique de CV utilisant le **Traitement Automatique du Langage (NLP)** avec **spaCy**, développée avec **FastAPI** et **PostgreSQL**.

Ce service permet :
- l’upload de CV (PDF / DOCX)
- l’extraction automatique d’informations clés
- le stockage des résultats en base de données
- l’exposition d’une API REST consommée par une application Angular

---

## 🚀 Fonctionnalités

- Upload de CV (PDF, DOCX)
- Extraction automatique :
  - Nom et prénom (NLP – spaCy NER)
  - Email (regex)
  - Téléphone (regex)
  - Localisation (NLP – spaCy)
  - Compétences (matching par dictionnaire)
- Stockage des CV analysés dans PostgreSQL
- API REST documentée avec Swagger

---

## 🧠 Utilisation de l’IA

L’intelligence artificielle repose sur **spaCy**, un framework NLP open-source :
- Modèle pré-entraîné `fr_core_news_sm`
- Reconnaissance d’entités nommées (NER) :
  - `PER` → personne
  - `LOC / GPE` → lieux

👉 Le projet n’utilise **aucun LLM payant**, il est **100 % gratuit**.

---

## 🛠️ Stack technique

- **Python 3.10+**
- **FastAPI**
- **spaCy (NLP)**
- **SQLAlchemy**
- **PostgreSQL**
- **pdfplumber / PyMuPDF / python-docx**
- **Swagger UI**

---

## ⚙️ Installation

### 1️⃣ Cloner le projet
```bash
git clone https://github.com/TON_USERNAME/cv-analyzer-backend.git
cd cv-analyzer-backend
```
### 2️⃣ Créer un environnement virtuel
python -m venv .venv
.venv\Scripts\activate   # Windows

### 3️⃣ Installer les dépendances
pip install -r requirements.txt
python -m spacy download fr_core_news_sm

### 4️⃣ Configurer la base PostgreSQL
Créer une base cvdb et définir la variable d’environnement :
DATABASE_URL=postgresql+psycopg://cvuser:cvpass@localhost:5432/cvdb

### 5️⃣ Lancer le serveur
uvicorn app.main:app --reload

📚 API & Documentation

Swagger UI :
👉 http://127.0.0.1:8000/docs

Endpoints principaux

POST /api/cv/upload → upload et analyse d’un CV

GET /api/cv → liste des CV analysés

GET /api/cv/{id} → détail d’un CV
