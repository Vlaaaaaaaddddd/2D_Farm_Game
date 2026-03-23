"""Класс игрока."""
from __future__ import annotations
from typing import Tuple, Optional, TYPE_CHECKING
from enums import CellType
from recipes import CraftRecipe, ShopItem, BUILD_RECIPES, PLANT_RECIPES

if TYPE_CHECKING:
    from world import World


class Player:
    """Игрок с инвентарём и действиями."""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.wood = 5
        self.seeds = 0
        self.coins = 10
        self.tools: dict[str, int | bool] = {
            "hoe": False,
            "fence": 0,
            "super_seed": 0
        }

    @property
    def has_hoe(self) -> bool:
        return bool(self.tools.get("hoe"))

    def move(self, dx: int, dy: int, world: World) -> bool:
        """Перемещение игрока. Возвращает True если успешно."""
        new_x = self.x + dx
        new_y = self.y + dy

        if not world.is_valid_position(new_x, new_y):
            return False

        cell = world.get_cell(new_x, new_y)
        if cell == CellType.STONE:
            return False

        self.x = new_x
        self.y = new_y
        return True

    def chop_tree(self, world: World) -> Tuple[bool, str]:
        """Срубить дерево. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell != CellType.TREE:
            return False, "Здесь нет дерева"

        world.set_cell(self.x, self.y, CellType.EMPTY)
        self.wood += 1
        
        import random
        if random.random() < 0.5:
            self.seeds += 1
            return True, "Срублено дерево + найдены семена!"
        return True, "Срублено дерево"

    def harvest_crop(self, world: World) -> Tuple[bool, str]:
        """Собрать урожай. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell not in (CellType.PLANTED, CellType.STAGE_3):
            return False, "Здесь нечего собирать"

        import random
        age = world.get_plant_age(self.x, self.y)
        if age < world.GROWTH_TIME:
            return False, "Растение ещё не созрело"

        world.set_cell(self.x, self.y, CellType.FARM_PLOT)
        world.reset_plant_age(self.x, self.y)
        harvested = random.randint(1, 3)
        self.seeds += harvested
        return True, f"Собрано {harvested} семян"

    def dig_plot(self, world: World) -> Tuple[bool, str]:
        """Вскопать грядку. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        recipe = BUILD_RECIPES[CellType.FARM_PLOT]
        if cell != CellType.EMPTY:
            return False, "Место не подходит для грядки"

        if not self.has_hoe:
            return False, "Нужна мотыга (TAB - крафт)"

        if self.wood < recipe.cost_wood:
            return False, f"Недостаточно дерева (нужно {recipe.cost_wood})"

        world.set_cell(self.x, self.y, CellType.FARM_PLOT)
        self.wood -= recipe.cost_wood
        return True, f"{recipe.name} построена!"

    def plant_seed(self, world: World) -> Tuple[bool, str]:
        """Посадить семя. Возвращает (успех, сообщение)."""
        cell = world.get_cell(self.x, self.y)
        if cell != CellType.FARM_PLOT:
            return False, "Сажать можно только в грядку"
        recipe = PLANT_RECIPES[CellType.TREE]
        if self.seeds < recipe.cost_seeds:
            return False, "Нет семян"

        world.set_cell(self.x, self.y, CellType.STAGE_1)
        world.set_plant_age(self.x, self.y, 0)
        self.seeds -= recipe.cost_seeds
        return True, "Семя посажено"

    def craft(self, recipe: CraftRecipe) -> Tuple[bool, str]:
        """Скрафтить предмет. Возвращает (успех, сообщение)."""
        has_item = self.tools.get(recipe.key, False)
        if not recipe.can_craft(self.wood, self.seeds, bool(has_item)):
            if recipe.key == "hoe" and has_item:
                return False, "У вас уже есть мотыга"
            return False, "Не хватает ресурсов"

        self.wood -= recipe.cost_wood
        self.seeds -= recipe.cost_seeds

        if recipe.key == "hoe":
            self.tools["hoe"] = True
        else:
            current = self.tools.get(recipe.key, 0)
            self.tools[recipe.key] = current + 1 if isinstance(current, int) else 1

        return True, f"Скрафчено: {recipe.name}"

    def buy_item(self, item: ShopItem) -> Tuple[bool, str]:
        """Купить предмет. Возвращает (успех, сообщение)."""
        if not item.is_buyable():
            return False, "Этот товар нельзя купить"

        if self.coins < item.cost:
            return False, "Недостаточно монет"

        if item.resource == "hoe" and self.has_hoe:
            return False, "У вас уже есть мотыга"

        self.coins -= item.cost
        
        if item.resource == "wood":
            self.wood += item.amount
        elif item.resource == "seeds":
            self.seeds += item.amount
        elif item.resource == "hoe":
            self.tools["hoe"] = True

        return True, f"Куплено: {item.name}"

    def sell_resource(self, item: ShopItem) -> Tuple[bool, str]:
        """Продать ресурс. Возвращает (успех, сообщение)."""
        if not item.is_sellable():
            return False, "Этот товар нельзя продать"

        if item.resource == "wood":
            if self.wood < item.amount:
                return False, "Недостаточно дерева"
            self.wood -= item.amount
        elif item.resource == "seeds":
            if self.seeds < item.amount:
                return False, "Недостаточно семян"
            self.seeds -= item.amount
        else:
            return False, "Неизвестный ресурс"

        self.coins += item.price
        return True, f"Продано: {item.amount} {item.resource} за {item.price} монет"

    def get_inventory_str(self) -> str:
        """Получить строку инвентаря для HUD."""
        hoe_status = "ЕСТЬ" if self.has_hoe else "НЕТ"
        return (f"Дерево: {self.wood} | Семена: {self.seeds} | "
                f"Монеты: {self.coins} | Мотыга: {hoe_status}")
