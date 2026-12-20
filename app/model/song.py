from pydantic import BaseModel
from typing import List

class Song(BaseModel):
    """A single song in the search results."""
    id: str
    title: str
    artist: str
    previewUrl: str | None  # Optional URL for a 30-second iTunes preview.

class SongResponse(BaseModel):
    status: str
    data: List[Song]
