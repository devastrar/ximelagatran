from fastapi import FastAPI, Depends, HTTPException, status, Request, Form
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from sqlalchemy import create_engine, Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, relationship
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional, List
import os

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./ximelagatran.db")

# Create FastAPI app
app = FastAPI(
    title="Ximelagatran Drug Information System",
    description="A comprehensive drug information management system for Ximelagatran",
    version="1.0.0"
)

# Static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Database setup
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__truncate_error=False)

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Database Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(200), nullable=False)
    full_name = Column(String(100))
    is_active = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    drugs = relationship("Drug", back_populates="creator")

class Drug(Base):
    __tablename__ = "drugs"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    generic_name = Column(String(100), nullable=False)
    brand_name = Column(String(100))
    description = Column(Text)
    mechanism_of_action = Column(Text)
    indications = Column(Text)
    dosage = Column(Text)
    side_effects = Column(Text)
    contraindications = Column(Text)
    drug_interactions = Column(Text)
    molecular_weight = Column(Float)
    chemical_formula = Column(String(100))
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    creator = relationship("User", back_populates="drugs")

# Create tables (with error handling for read-only filesystems)
def init_db():
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"Warning: Could not create database tables: {e}")

init_db()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Helper functions
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def get_user(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = get_user(db, username=username)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: User = Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

# API Routes
@app.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/users/")
async def create_user(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    full_name: str = Form(None),
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(User.username == username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    db_email = db.query(User).filter(User.email == email).first()
    if db_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(password)
    new_user = User(
        username=username,
        email=email,
        hashed_password=hashed_password,
        full_name=full_name
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully", "user_id": new_user.id}

@app.get("/api/users/me")
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "is_active": current_user.is_active
    }

# Drug API Routes
@app.post("/api/drugs/")
async def create_drug(
    name: str = Form(...),
    generic_name: str = Form(...),
    brand_name: str = Form(None),
    description: str = Form(None),
    mechanism_of_action: str = Form(None),
    indications: str = Form(None),
    dosage: str = Form(None),
    side_effects: str = Form(None),
    contraindications: str = Form(None),
    drug_interactions: str = Form(None),
    molecular_weight: float = Form(None),
    chemical_formula: str = Form(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    new_drug = Drug(
        name=name,
        generic_name=generic_name,
        brand_name=brand_name,
        description=description,
        mechanism_of_action=mechanism_of_action,
        indications=indications,
        dosage=dosage,
        side_effects=side_effects,
        contraindications=contraindications,
        drug_interactions=drug_interactions,
        molecular_weight=molecular_weight,
        chemical_formula=chemical_formula,
        created_by=current_user.id
    )
    db.add(new_drug)
    db.commit()
    db.refresh(new_drug)
    return {"message": "Drug created successfully", "drug_id": new_drug.id}

@app.get("/api/drugs/")
async def list_drugs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    drugs = db.query(Drug).offset(skip).limit(limit).all()
    return drugs

@app.get("/api/drugs/{drug_id}")
async def get_drug(drug_id: int, db: Session = Depends(get_db)):
    drug = db.query(Drug).filter(Drug.id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")
    return drug

@app.put("/api/drugs/{drug_id}")
async def update_drug(
    drug_id: int,
    name: str = Form(None),
    generic_name: str = Form(None),
    brand_name: str = Form(None),
    description: str = Form(None),
    mechanism_of_action: str = Form(None),
    indications: str = Form(None),
    dosage: str = Form(None),
    side_effects: str = Form(None),
    contraindications: str = Form(None),
    drug_interactions: str = Form(None),
    molecular_weight: float = Form(None),
    chemical_formula: str = Form(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    drug = db.query(Drug).filter(Drug.id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")
    
    if name:
        drug.name = name
    if generic_name:
        drug.generic_name = generic_name
    if brand_name is not None:
        drug.brand_name = brand_name
    if description is not None:
        drug.description = description
    if mechanism_of_action is not None:
        drug.mechanism_of_action = mechanism_of_action
    if indications is not None:
        drug.indications = indications
    if dosage is not None:
        drug.dosage = dosage
    if side_effects is not None:
        drug.side_effects = side_effects
    if contraindications is not None:
        drug.contraindications = contraindications
    if drug_interactions is not None:
        drug.drug_interactions = drug_interactions
    if molecular_weight is not None:
        drug.molecular_weight = molecular_weight
    if chemical_formula is not None:
        drug.chemical_formula = chemical_formula
    
    drug.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(drug)
    return {"message": "Drug updated successfully", "drug_id": drug.id}

@app.delete("/api/drugs/{drug_id}")
async def delete_drug(
    drug_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    drug = db.query(Drug).filter(Drug.id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")
    
    db.delete(drug)
    db.commit()
    return {"message": "Drug deleted successfully"}

# HTML Page Routes
@app.get("/", response_class=HTMLResponse)
async def index(request: Request, db: Session = Depends(get_db)):
    drugs = db.query(Drug).limit(10).all()
    return templates.TemplateResponse("index.html", {"request": request, "drugs": drugs})

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})

@app.get("/drugs/new", response_class=HTMLResponse)
async def drug_form_page(request: Request):
    return templates.TemplateResponse("drug_form.html", {"request": request, "drug": None})

@app.get("/drugs/{drug_id}", response_class=HTMLResponse)
async def drug_detail_page(request: Request, drug_id: int, db: Session = Depends(get_db)):
    drug = db.query(Drug).filter(Drug.id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")
    return templates.TemplateResponse("drug_detail.html", {"request": request, "drug": drug})

@app.get("/drugs/{drug_id}/edit", response_class=HTMLResponse)
async def drug_edit_page(request: Request, drug_id: int, db: Session = Depends(get_db)):
    drug = db.query(Drug).filter(Drug.id == drug_id).first()
    if not drug:
        raise HTTPException(status_code=404, detail="Drug not found")
    return templates.TemplateResponse("drug_form.html", {"request": request, "drug": drug})

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
