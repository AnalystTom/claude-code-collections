from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.CollectionSummary])
def list_collections(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    collections = db.query(models.Collection).offset(skip).limit(limit).all()
    result = []
    for c in collections:
        summary = schemas.CollectionSummary(
            id=c.id,
            name=c.name,
            description=c.description,
            visibility=c.visibility,
            starred=c.starred,
            created_at=c.created_at,
            updated_at=c.updated_at,
            config_count=len(c.configurations),
            tags=[schemas.Tag.model_validate(t) for t in c.tags]
        )
        result.append(summary)
    return result

@router.post("/", response_model=schemas.Collection)
def create_collection(collection: schemas.CollectionCreate, db: Session = Depends(get_db)):
    db_collection = models.Collection(**collection.model_dump())
    db.add(db_collection)
    db.commit()
    db.refresh(db_collection)
    return db_collection

@router.get("/{collection_id}", response_model=schemas.Collection)
def get_collection(collection_id: int, db: Session = Depends(get_db)):
    collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")
    return collection

@router.put("/{collection_id}", response_model=schemas.Collection)
def update_collection(collection_id: int, collection: schemas.CollectionUpdate, db: Session = Depends(get_db)):
    db_collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not db_collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    update_data = collection.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_collection, key, value)

    db.commit()
    db.refresh(db_collection)
    return db_collection

@router.delete("/{collection_id}")
def delete_collection(collection_id: int, db: Session = Depends(get_db)):
    db_collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not db_collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    db.delete(db_collection)
    db.commit()
    return {"message": "Collection deleted"}

@router.post("/{collection_id}/star")
def toggle_star(collection_id: int, db: Session = Depends(get_db)):
    collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    collection.starred = 0 if collection.starred else 1
    db.commit()
    return {"starred": collection.starred}

@router.post("/{collection_id}/configurations", response_model=schemas.Configuration)
def add_configuration(collection_id: int, config: schemas.ConfigurationCreate, db: Session = Depends(get_db)):
    collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    db_config = models.Configuration(collection_id=collection_id, **config.model_dump())
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config

@router.post("/{collection_id}/tags/{tag_id}")
def add_tag_to_collection(collection_id: int, tag_id: int, db: Session = Depends(get_db)):
    collection = db.query(models.Collection).filter(models.Collection.id == collection_id).first()
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    tag = db.query(models.Tag).filter(models.Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")

    if tag not in collection.tags:
        collection.tags.append(tag)
        db.commit()

    return {"message": "Tag added to collection"}
