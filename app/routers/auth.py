from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2AuthorizationCodeBearer
from authlib.integrations.starlette_client import OAuth
from starlette.requests import Request
from jose import jwt
import os
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Customer

router = APIRouter()

# Configure the OAuth client with Google details
oauth = OAuth()
oauth.register(
    name='google',
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    access_token_url='https://accounts.google.com/o/oauth2/token',
    authorize_url='https://accounts.google.com/o/oauth2/auth',
    client_kwargs={'scope': 'openid email profile'}
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/login")
async def login(request: Request):
    redirect_uri = request.url_for('auth')
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/auth")
async def auth(request: Request, db: Session = Depends(get_db)):
    token = await oauth.google.authorize_access_token(request)
    user_info = await oauth.google.parse_id_token(request, token)
    google_id = user_info['sub']
    name = user_info.get('name', '')

    # Check if user exists or create
    user = db.query(Customer).filter(Customer.googleid == google_id).first()
    if not user:
        user = Customer(name=name, googleid=google_id)
        db.add(user)
        db.commit()
        db.refresh(user)

    # Create JWT Token payload
    jwt_secret = os.getenv("JWT_SECRET")
    payload = {
        "sub": str(user.id),
        "name": user.name,
    }
    jwt_token = jwt.encode(payload, jwt_secret, algorithm="HS256")

    return {"access_token": jwt_token, "token_type": "bearer"}
