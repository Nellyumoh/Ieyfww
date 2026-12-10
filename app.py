import os
from datetime import datetime, timezone, timedelta
from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

# Initialize Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

# Initialize FastAPI
app = FastAPI(title="IEYFWW API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- AUTH ROUTES ---
router = APIRouter(prefix="/auth", tags=["auth"])
otp_log = {}
OTP_MAX_PER_HOUR = 3

class SendOTPReq(BaseModel):
    email: str

class VerifyOTPReq(BaseModel):
    email: str
    token: str

def _rate_limit_ok(email: str) -> bool:
    now = datetime.now(timezone.utc)
    history = [t for t in otp_log.get(email, []) if now - t < timedelta(hours=1)]
    otp_log[email] = history
    return len(history) < OTP_MAX_PER_HOUR

@router.post("/send-otp")
def send_otp(req: SendOTPReq):
    if not _rate_limit_ok(req.email):
        raise HTTPException(429, "Too many OTP requests. Try again in an hour.")
    try:
        supabase.auth.sign_in_with_otp({"email": req.email})
    except Exception as e:
        raise HTTPException(400, f"OTP send failed: {e}")
    otp_log.setdefault(req.email, []).append(datetime.now(timezone.utc))
    return {"ok": True, "message": "OTP sent successfully to your email"}

@router.post("/verify-otp")
def verify_otp(req: VerifyOTPReq):
    try:
        res = supabase.auth.verify_otp({"email": req.email, "token": req.token, "type": "email"})
    except Exception as e:
        raise HTTPException(401, f"Invalid OTP: {e}")
    if not res.session:
        raise HTTPException(401, "No session returned")
    return {"access_token": res.session.access_token, "user_id": res.user.id}

app.include_router(router)

# --- ROOT ROUTES ---
@app.get("/")
def read_root():
    return {"message": "Welcome to IEYFWW API"}

@app.get("/health")
def health():
    return {"status": "ok", "service": "ieyfww-api"}
