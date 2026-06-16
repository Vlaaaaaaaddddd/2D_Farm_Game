import json
import os
from datetime import datetime

class SaveSystem:
    SAVE_FILE = "savegame.json"

    @classmethod
    def save_exists(cls) -> bool:
        return os.path.exists(cls.SAVE_FILE)

    @classmethod
    def save_game(cls, session) -> None:
        save_data = {
            "meta": {
                "save_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "version": "1.0"
            },
            "player": session.player.to_dict(),
            "world": session.world.to_dict(),
            "weather": session.weather.to_dict(),
            "merchants": session.merchant_group.to_dict(),
            "pest_birds": session.pest_bird_flock.to_dict()
        }
        with open(cls.SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(save_data, f, ensure_ascii=False, indent=4)

    @classmethod
    def load_game(cls) -> dict:
        if not cls.save_exists():
            raise FileNotFoundError("Файл сохранения не найден")
        with open(cls.SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)