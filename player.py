# player.py
from config import *


class Player:
    """Класс игрока с инвентарём и крафтом."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.wood = 5
        self.seeds = 0
        self.tools = {
            "hoe": False,
            "fence": 0,
            "super_seed": 0
        }

    def move(self, dx, dy, world):
        """Перемещение игрока с проверкой границ и коллизий."""
        new_x = self.x + dx
        new_y = self.y + dy

        if not (0 <= new_x < world.cols and 0 <= new_y < world.rows):
            return

        if world.get_cell(new_x, new_y) == STONE:
            return

        self.x = new_x
        self.y = new_y

    def can_afford(self, recipe):
        """Проверка достаточности ресурсов для крафта."""
        return (self.wood >= recipe["cost_wood"] and 
                self.seeds >= recipe["cost_seeds"])

    def craft(self, recipe):
        """Создание предмета. Возвращает (успех, сообщение)."""
        if not self.can_afford(recipe):
            return False, "Не хватает ресурсов!"

        item_key = recipe["key"]

        if item_key == "hoe" and self.tools.get("hoe"):
            return False, "У вас уже есть мотыга!"

        self.wood -= recipe["cost_wood"]
        self.seeds -= recipe["cost_seeds"]

        if item_key == "hoe":
            self.tools["hoe"] = True
        else:
            self.tools[item_key] += 1

        return True, f"Скрафчено: {recipe['name']}"