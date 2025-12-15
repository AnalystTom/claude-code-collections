from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.get("/{config_id}", response_model=schemas.Configuration)
def get_configuration(config_id: int, db: Session = Depends(get_db)):
    config = db.query(models.Configuration).filter(models.Configuration.id == config_id).first()
    if not config:
        raise HTTPException(status_code=404, detail="Configuration not found")
    return config

@router.put("/{config_id}", response_model=schemas.Configuration)
def update_configuration(config_id: int, config: schemas.ConfigurationUpdate, db: Session = Depends(get_db)):
    db_config = db.query(models.Configuration).filter(models.Configuration.id == config_id).first()
    if not db_config:
        raise HTTPException(status_code=404, detail="Configuration not found")

    update_data = config.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_config, key, value)

    db.commit()
    db.refresh(db_config)
    return db_config

@router.delete("/{config_id}")
def delete_configuration(config_id: int, db: Session = Depends(get_db)):
    db_config = db.query(models.Configuration).filter(models.Configuration.id == config_id).first()
    if not db_config:
        raise HTTPException(status_code=404, detail="Configuration not found")

    db.delete(db_config)
    db.commit()
    return {"message": "Configuration deleted"}
