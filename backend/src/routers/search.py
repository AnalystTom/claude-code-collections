from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import or_
from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.get("/", response_model=schemas.SearchResult)
def search(q: str = "", type: str = None, db: Session = Depends(get_db)):
    query = db.query(models.Collection)

    if q:
        search_term = f"%{q}%"
        query = query.filter(
            or_(
                models.Collection.name.ilike(search_term),
                models.Collection.description.ilike(search_term)
            )
        )

    if type:
        query = query.join(models.Configuration).filter(
            models.Configuration.type == type
        ).distinct()

    collections = query.all()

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

    return schemas.SearchResult(collections=result, total=len(result))
