from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text

from .db import engine, Base, get_db
from .models import CvParsed
from .schemas import CvResponse, CvListItem
from .services.text_extract import extract_text
from .services.cv_extract import extract_all

app = FastAPI(title="CV Analyzer Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# crée la table automatiquement (ok pour dev)
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/db-check")
def db_check():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"db": "connected"}

@app.post("/api/cv/upload", response_model=CvResponse)
async def upload_cv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    file_bytes = await file.read()

    try:
        text_cv = extract_text(file_bytes, file.filename, file.content_type or "")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    if len(text_cv.strip()) < 50:
        raise HTTPException(status_code=400, detail="Texte trop court (CV scanné image ?).")

    data = extract_all(text_cv)

    doc = CvParsed(
        filename=file.filename,
        raw_text=text_cv,
        full_name=data["full_name"],
        email=data["email"],
        phone=data["phone"],
        location=data["location"],
        skills=",".join(data["skills"])
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    return {
        "id": doc.id,
        "filename": doc.filename,
        "full_name": doc.full_name,
        "email": doc.email,
        "phone": doc.phone,
        "location": doc.location,
        "skills": data["skills"],
    }

@app.get("/api/cv", response_model=list[CvListItem])
def list_cvs(db: Session = Depends(get_db)):
    items = db.query(CvParsed).order_by(CvParsed.id.desc()).limit(50).all()
    return [{"id": x.id, "filename": x.filename, "full_name": x.full_name, "email": x.email} for x in items]

@app.get("/api/cv/{cv_id}", response_model=CvResponse)
def get_cv(cv_id: int, db: Session = Depends(get_db)):
    x = db.query(CvParsed).filter(CvParsed.id == cv_id).first()
    if not x:
        raise HTTPException(status_code=404, detail="CV introuvable")

    skills = [s for s in (x.skills or "").split(",") if s]
    return {
        "id": x.id,
        "filename": x.filename,
        "full_name": x.full_name,
        "email": x.email,
        "phone": x.phone,
        "location": x.location,
        "skills": skills,
    }
