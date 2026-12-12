# Cloud Notes App (GCP + Flask + Firestore)

## 1. GCP Setup
```bash
gcloud config set project YOUR_PROJECT_ID
gcloud services enable run.googleapis.com cloudbuild.googleapis.com firestore.googleapis.com
```
Create a **Firestore Database** in **Native mode** via the GCP Console.

## 2. Run Locally (Optional)
```bash
gcloud auth application-default login
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## 3. Deploy to Cloud Run
```bash
gcloud run deploy cloud-notes-app \
  --source . \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated
```
