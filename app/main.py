from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router  # your routes.py

# Create FastAPI app
app = FastAPI()

# ✅ Enable CORS (VERY IMPORTANT for React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routes
app.include_router(router)

# ✅ Root API (test)
@app.get("/")
def home():
    return {"message": "Backend running successfully"}