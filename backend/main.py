from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from passlib.context import CryptContext

import models
from database import engine, SessionLocal
from routes import router  # On importe le routeur qu'on vient de créer

# --- 1. Création de l'app ---
app = FastAPI()

# --- 2. Configuration CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 3. Inclusion des routes ---
# On dit à FastAPI : "Toutes les routes définies dans router font partie de l'app"
app.include_router(router)

# --- 4. Startup (Création tables et user par défaut) ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password):
    return pwd_context.hash(password)


@app.on_event("startup")
def startup_event():
    # Création des tables
    models.Base.metadata.create_all(bind=engine)

    # Création user par défaut
    db = SessionLocal()
    user = db.query(models.User).filter(models.User.email == "admin@inov.cm").first()
    if not user:
        fake_user = models.User(
            email="admin@inov.cm",
            hashed_password=get_password_hash("admin123"),
            is_active=True
        )
        db.add(fake_user)
        db.commit()
        print("✅ Utilisateur par défaut créé : admin@inov.cm / admin123")
    db.close()