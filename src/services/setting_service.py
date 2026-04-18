from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
from src.repositories.base_repo import BaseRepository
from src.models.setting import Setting

class SettingRepository(BaseRepository[Setting]):
    def __init__(self, db: Session):
        super().__init__(Setting, db)

    def get_by_key(self, key: str):
        return self.db.query(Setting).filter(Setting.key == key).first()

class SettingService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = SettingRepository(db)

    def get_setting(self, key: str, default=None):
        setting = self.repo.get_by_key(key)
        return setting.value if setting else default

    def get_all_settings(self):
        return self.repo.get_all()

    def set_setting(self, key: str, value: str):
        setting = self.repo.get_by_key(key)
        if setting:
            return self.repo.update(setting, {"value": value})
        else:
            return self.repo.create({"key": key, "value": value})

    def update_setting(self, setting_id: int, value: str):
        setting = self.repo.get_by_id(setting_id)
        if not setting:
            return None
        return self.repo.update(setting, {"value": value})

    def delete_setting(self, setting_id: int):
        return self.repo.delete(setting_id)