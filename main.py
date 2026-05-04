from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from universal_vqe import UniversalVQESolver

# Database Configuration
DATABASE_URL = "sqlite:///./quantum_research.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ResearchResult(Base):
    __tablename__ = "molecular_runs"
    id = Column(Integer, primary_key=True, index=True)
    molecule_str = Column(String)
    energy = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MoleculeRequest(BaseModel):
    atoms: list[str]
    coords: list[float]

@app.post("/simulate")
async def simulate(req: MoleculeRequest):
    try:
        solver = UniversalVQESolver(req.atoms, req.coords)
        # Awaiting the async mock computation
        result_energy = await solver.run()
        
        db = SessionLocal()
        new_entry = ResearchResult(
            molecule_str=", ".join(req.atoms),
            energy=result_energy
        )
        db.add(new_entry)
        db.commit()
        db.close()
        
        return {"energy": result_energy}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    db = SessionLocal()
    history = db.query(ResearchResult).order_by(ResearchResult.id.desc()).all()
    db.close()
    return history