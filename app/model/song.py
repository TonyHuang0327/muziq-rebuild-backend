from sqlmodel import Field, SQLModel


class Song(SQLModel, table=True):
    __tablename__ = "songs"

    id: str = Field(primary_key=True)
    title: str = Field(index=True)
    artist: str = Field(index=True)
    preview_url: str | None = None


class SongResponse(SQLModel):
    status: str
    data: list[Song]