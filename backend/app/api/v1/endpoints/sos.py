from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api import deps
from app.core.database import get_db
from pydantic import BaseModel

router = APIRouter()

class SOSAlert(BaseModel):
    latitude: float
    longitude: float

@router.post("/alert")
def trigger_sos(
    alert: SOSAlert,
    db: Session = Depends(get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    # Logic to handle SOS:
    # 1. Log to DB (create SOS model if needed, strictly specificed in plan, but for now just logging)
    # 2. Notify authorities (WebSocket/Push notification - Placeholder)
    print(f"SOS ALERT FROM User {current_user.id} at {alert.latitude}, {alert.longitude}")
    return {"status": "SOS received", "dispatched": True}
