from sqlalchemy.orm import Session
from src.models.media import Media
from src.repositories.base_repo import BaseRepository

class MediaRepository(BaseRepository[Media]):
    def __init__(self, db: Session):
        super().__init__(Media, db)

    def get_by_filename(self, filename: str):
        return self.db.query(Media).filter(Media.filename == filename).first()