"""Константы ошибок и сообщений."""


class Errors:
    """
    Константы сообщений об ошибках.
    
    Использование:
        return False, Errors.NOT_ENOUGH_WOOD
    """
    
    # Ресурсы
    NOT_ENOUGH_WOOD = "Недостаточно дерева"
    NOT_ENOUGH_SEEDS = "Недостаточно семян"
    NOT_ENOUGH_COINS = "Недостаточно монет"
    
    # Общие
    NOT_ENOUGH_RESOURCES = "Не хватает ресурсов"
    UNKNOWN_RESOURCE = "Неизвестный ресурс"
    
    # Инструменты
    NO_HOE = "Нужна мотыга. Обартись к торговцу"
    ALREADY_HAS_HOE = "У вас уже есть мотыга"
    
    # Действия
    WRONG_CELL = "Место не подходит"
    NOTHING_HERE = "Здесь нечего собирать"
    NOT_MATURE = "Растение ещё не созрело"
    NO_TREES = "Здесь нет дерева"
    CANT_PLANT_HERE = "Сажать можно только в грядку"
    CANT_DIG_HERE = "Место не подходит для грядки"
    
    # Магазин
    CANT_BUY = "Этот товар нельзя купить"
    CANT_SELL = "Этот товар нельзя продать"
    MERCHANT_SLEEPING = "Торговец спит. Дождитесь, когда он проснется"
    MERCHANT_TOO_FAR = "Подойдите ближе к торговцу"


class Messages:
    """
    Константы успешных сообщений.
    
    Использование:
        return True, Messages.ITEM_CRAFTED.format(item.name)
    """
    
    # Крафт
    ITEM_CRAFTED = "Скрафчено: {}"
    
    # Магазин
    ITEM_BOUGHT = "Куплено: {}"
    RESOURCE_SOLD = "Продано: {} {} за {} монет"
    
    # Действия
    TREE_CHOPPED = "Срублено дерево"
    TREE_CHOPPED_WITH_SEEDS = "Срублено дерево + найдены семена!"
    SEED_PLANTED = "Семя посажено"
    PLOT_BUILT = "{} построена!"
    CROP_HARVESTED = "Собрано {} семян и 1 дерево"
    CROP_HARVESTED_SINGULAR = "Собрано {} семя и 1 дерево"
