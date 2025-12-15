from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db
import uuid

router = APIRouter()

@router.post("/create-repo", response_model=schemas.GitHubRepoResponse)
def create_github_repo(repo: schemas.GitHubRepoCreate, db: Session = Depends(get_db)):
    """
    Stub endpoint for GitHub repo creation.
    In a real implementation, this would use the GitHub API with OAuth tokens.
    """
    collection = db.query(models.Collection).filter(
        models.Collection.id == repo.collection_id
    ).first()

    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")

    # Generate mock repo URL
    mock_id = str(uuid.uuid4())[:8]
    mock_url = f"https://github.com/user/{repo.name}-{mock_id}"

    return schemas.GitHubRepoResponse(
        success=True,
        repo_url=mock_url,
        message=f"Repository '{repo.name}' created with {len(collection.configurations)} configurations. (Demo mode - GitHub integration requires OAuth setup)"
    )
