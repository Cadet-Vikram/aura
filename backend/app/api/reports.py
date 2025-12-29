from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile, Form
from sqlalchemy.orm import Session
from app.api import deps
from app.core.database import get_db
from app.models.models import Report, User
from pydantic import BaseModel
from datetime import datetime
import shutil
import os
import uuid

router = APIRouter()

class ReportResponse(BaseModel):
    id: int
    report_type: str
    status: str
    description: Optional[str] = None
    child_name: Optional[str] = None
    image_path: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.post("/", response_model=ReportResponse)
def create_report(
    *,
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
    report_type: str = Form(...),
    description: str = Form(None),
    child_name: str = Form(None),
    age_approx: int = Form(None),
    gender: str = Form(None),
    latitude: float = Form(None),
    longitude: float = Form(None),
    image: UploadFile = File(None)
) -> Any:
    # Save image if provided
    image_path_str = None
    if image:
        # Create uploads directory if not exists
        upload_dir = "uploads"
        os.makedirs(upload_dir, exist_ok=True)
        
        file_extension = image.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_extension}"
        image_path_str = os.path.join(upload_dir, filename)
        
        with open(image_path_str, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
    
    report = Report(
        reporter_id=current_user.id,
        report_type=report_type,
        description=description,
        child_name=child_name,
        age_approx=age_approx,
        gender=gender,
        latitude=latitude,
        longitude=longitude,
        image_path=image_path_str,
        status="OPEN"
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return report

@router.get("/", response_model=List[ReportResponse])
def get_reports(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    report_type: Optional[str] = None
) -> Any:
    query = db.query(Report)
    if report_type:
        query = query.filter(Report.report_type == report_type)
    return query.offset(skip).limit(limit).all()

@router.get("/{report_id}", response_model=ReportResponse)
def get_report(
    report_id: int,
    db: Session = Depends(get_db),
) -> Any:
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report
