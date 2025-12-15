from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class TagBase(BaseModel):
    name: str
    color: str = "#6366f1"

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int

    class Config:
        from_attributes = True

class ConfigurationBase(BaseModel):
    type: str
    filename: str
    path: Optional[str] = None
    content: str

class ConfigurationCreate(ConfigurationBase):
    pass

class ConfigurationUpdate(BaseModel):
    filename: Optional[str] = None
    content: Optional[str] = None

class Configuration(ConfigurationBase):
    id: int
    collection_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CollectionBase(BaseModel):
    name: str
    description: Optional[str] = None
    visibility: str = "private"

class CollectionCreate(CollectionBase):
    pass

class CollectionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    visibility: Optional[str] = None

class Collection(CollectionBase):
    id: int
    starred: int
    created_at: datetime
    updated_at: datetime
    configurations: List[Configuration] = []
    tags: List[Tag] = []

    class Config:
        from_attributes = True

class CollectionSummary(CollectionBase):
    id: int
    starred: int
    created_at: datetime
    updated_at: datetime
    config_count: int = 0
    tags: List[Tag] = []

    class Config:
        from_attributes = True

class SearchResult(BaseModel):
    collections: List[CollectionSummary]
    total: int

class GitHubRepoCreate(BaseModel):
    name: str
    description: Optional[str] = None
    private: bool = True
    collection_id: int

class GitHubRepoResponse(BaseModel):
    success: bool
    repo_url: str
    message: str
