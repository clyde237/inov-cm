from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from pydantic import BaseModel
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone

import requests
import models
from database import get_db, SessionLocal

# --- Création du Routeur ---
router = APIRouter()

# --- Configuration Auth (Gardée ici car utilisée par les routes) ---
SECRET_KEY = "votre_cle_secrete_tres_longue_et_compliquee"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# --- Schémas Pydantic (Déplacés ici pour la propreté) ---
class LoginRequest(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class SettingsUpdate(BaseModel):
    openrouter_key: str
    getlate_key: str


class ContentCreate(BaseModel):
    title: str
    content: str
    department: str
    platform: str


# --- Fonctions Utilitaires Auth ---
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


# --- ROUTES ---

@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, login_data.email, login_data.password)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/users/me")
def read_users_me():
    return {"message": "Connecté avec succès"}


@router.post("/generate-ideas")
async def generate_ideas(request: Request, db: Session = Depends(get_db)):
    try:
        data = await request.json()
        department = data.get("department")
        network = data.get("network")
        content_type = data.get("contentType")
        instructions = data.get("instructions", "")
        ai_model = data.get("aiModel")

        settings = db.query(models.Settings).filter(models.Settings.id == 1).first()
        api_key = settings.openrouter_key if settings else None

        if not api_key:
            raise HTTPException(status_code=400, detail="Clé API OpenRouter non configurée.")

        prompt_text = f"""
        Génère 3 idées de posts pour le département : {department}.
        Contexte :
        - Réseaux sociaux cibles : {network}
        - Type de contenu souhaité : {content_type}
        - Instructions spécifiques : {instructions}
        Réponds UNIQUEMENT par une liste numérotée.
        """

        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:5173",
                "X-Title": "Inov CMS"
            },
            json={
                "model": ai_model,
                "messages": [
                    {"role": "system", "content": "Tu es un expert marketing. Liste numérotée uniquement."},
                    {"role": "user", "content": prompt_text}
                ]
            }
        )
        response.raise_for_status()
        return response.json()

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/save-settings")
async def save_settings(settings: SettingsUpdate, db: Session = Depends(get_db)):
    try:
        db_settings = db.query(models.Settings).filter(models.Settings.id == 1).first()
        if not db_settings:
            db_settings = models.Settings(id=1)
            db.add(db_settings)

        db_settings.openrouter_key = settings.openrouter_key
        db_settings.getlate_key = settings.getlate_key
        db.commit()
        return {"message": "Paramètres sauvegardés avec succès"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/save-content")
async def save_content(content_data: ContentCreate, db: Session = Depends(get_db)):
    try:
        new_content = models.Content(
            title=content_data.title,
            content=content_data.content,
            department=content_data.department,
            platform=content_data.platform,
            status="Brouillon",
            # La date est gérée par le modèle (default=...)
        )
        db.add(new_content)
        db.commit()
        return {"message": "Idée sauvegardée avec succès en brouillon !"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/contents")
def get_contents(db: Session = Depends(get_db)):
    try:
        contents = db.query(models.Content).all()
        result = []
        for c in contents:
            result.append({
                "id": c.id,
                "title": c.title,
                "excerpt": c.content[:100] + "..." if len(c.content) > 100 else c.content,
                "dept": c.department,
                "platform": c.platform,
                "status": c.status,
                "date": c.created_at.strftime("%d %b %Y") if c.created_at else ""
            })
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))