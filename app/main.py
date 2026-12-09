from fastapi import FastAPI, Request
from pydantic import BaseModel
import structlog
import uuid
import time
import hashlib
import json
import os
import hmac
import joblib

# =========================================================
# FastAPI app
# =========================================================

app = FastAPI(
    title="Iris Prediction API",
    version="1.0.0"
)

# =========================================================
# Chargement modèle
# =========================================================

metadata_folder = "model_artifacts/"
model = joblib.load(metadata_folder + "model.pkl")

# =========================================================
# Chargement des métadonnées
# =========================================================

metadata = joblib.load(metadata_folder + "model_metadata.pkl")

MODEL_VERSION = metadata["model_version"]
MLFLOW_RUN_ID = metadata["mlflow_run_id"]
GIT_SHA = metadata["git_sha"]



# =========================================================
# Logging setup
# =========================================================

#  Création d'un dossier logs/ qui contiendra les audit logs. 
LOG_FILE = "logs/audit.jsonl"

os.makedirs("logs", exist_ok=True)

#  Fonction d’écriture des logs write_log ajoute une ligne JSON à chaque prédiction.
def write_log(entry: dict):

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

# =========================================================
# Configuration Structlog
# =========================================================

# Ajoutez la configuration de structlog.
structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True),
        structlog.processors.JSONRenderer(),
    ]
)

log = structlog.get_logger()

# =========================================================
# Input schema
# =========================================================

#  Schéma des données reçues par notre API
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
    user_id: str

""" {
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2,
  "user_id": "12345"
} """

# =========================================================
# Variables environnement
# =========================================================

AUDIT_HMAC_KEY = os.getenv("AUDIT_HMAC_KEY", "dev-secret-key")

# =========================================================
# Helpers
# =========================================================

#  Fonction de pseudonymisation 
def pseudonymize_user_id(user_id: str):

    return hmac.new(
        AUDIT_HMAC_KEY.encode(),
        user_id.encode(),
        hashlib.sha256
    ).hexdigest()


#  Fonction helper qui retourne ces métadonnées sous forme de dictionnaire, prête à être insérée dans un log
def get_model_metadata():
    return {
        "model_version": MODEL_VERSION,
        "git_sha": GIT_SHA,
        "mlflow_run_id": MLFLOW_RUN_ID
    }

# =========================================================
# Middleware Audit Trail
# =========================================================

#  Middleware pour l’audit des requêtes HTTP
@app.middleware("http")
async def audit_middleware(request: Request, call_next):

    request_id = str(uuid.uuid4())

    start_time = time.time()

    response = await call_next(request)

    latency_ms = int((time.time() - start_time) * 1000)


    log.info(
        "http_request",
        request_id=request_id,
        endpoint=request.url.path,
        latency_ms=latency_ms
    )

    response.headers["X-Request-ID"] = request_id

    return response

# =========================================================
# Healthcheck
# =========================================================

#  Endpoint racine pour vérifier que l’API fonctionne
@app.get("/")
def root():

    return {
        "message": "Iris Prediction API is running"
    }

# =========================================================
# Prediction endpoint
# =========================================================
#  Endpoint de prédiction qui reçoit les caractéristiques de l’iris et renvoie la prédiction du modèle, la confiance et un identifiant de requête unique.
@app.post("/predict")
def predict(data: IrisInput):

    # -----------------------------------------
    # Request metadata
    # -----------------------------------------

    request_id = str(uuid.uuid4())

    start = time.time()

    # -----------------------------------------
    # Features
    # -----------------------------------------

    X = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    # -----------------------------------------
    # Prediction
    # -----------------------------------------

    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]

    confidence = float(max(probabilities))

    # -----------------------------------------
    # Latency
    # -----------------------------------------

    latency_ms = int(
        (time.time() - start) * 1000
    )

    # -----------------------------------------
    # Pseudonymisation user_id
    # -----------------------------------------

    user_id_pseudo = pseudonymize_user_id(
        data.user_id
    )

    # -----------------------------------------
    # Model metadata
    # -----------------------------------------

    metadata = get_model_metadata()

    # -----------------------------------------
    # Audit log
    # -----------------------------------------

    log_entry = {

        "request_id": request_id,

        "model_version": metadata["model_version"],

        "git_sha": metadata["git_sha"],

        "mlflow_run_id": metadata["mlflow_run_id"],

        "prediction": int(prediction),

        "confidence": confidence,

        "latency_ms": latency_ms,

        "user_id_pseudo": user_id_pseudo
    }

    # -----------------------------------------
    # Write audit log
    # -----------------------------------------

    write_log(log_entry)

    # -----------------------------------------
    # API response
    # -----------------------------------------

    return {

        "request_id": request_id,

        "prediction": int(prediction),

        "confidence": confidence
    }