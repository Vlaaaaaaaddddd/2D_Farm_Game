"""Константы ошибок и сообщений."""


class Errors:
    """
    ошибки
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
    NO_HUMMER = "Для этой постройки нужен молоток!"
    ALREADY_HAS_HOE = "У вас уже есть мотыга"
    ALREADY_HAS_HUMMER = "У вас уже есть молоток"

    
    # Действия
    WRONG_CELL = "Место не подходит"
    NOTHING_HERE = "Здесь нечего собирать"
    NOT_MATURE = "Растение ещё не созрело"
    NO_TREES = "Здесь нет дерева"
    CANT_PLANT_HERE = "Сажать можно только в грядку"
    CANT_BUILD_HERE = "Место не подходит для строительства"
    NOT_ENOUGH_RESOURCES = "Не хватает ресурсов"
    NO_BUILDING_SELECTED = "Не выбрана постройка"
    CANT_DESTROY = "Нельзя разрушить это"
    
    # Магазин
    CANT_BUY = "Этот товар нельзя купить"
    CANT_SELL = "Этот товар нельзя продать"
    MERCHANT_SLEEPING = "Торговец спит. Дождитесь, когда он проснется"
    MERCHANT_TOO_FAR = "Подойдите ближе к торговцу"
    


class Messages:
    """
    Сообщения о происходящем
    """
    
    # Постройка
    ITEM_CRAFTED = "Скрафчено: {}"
    
    # Магазин
    ITEM_BOUGHT = "Куплено: {}"
    RESOURCE_SOLD = "Продано: {} {} за {} монет"
    
    # Действия
    TREE_CHOPPED = "Срублено дерево"
    TREE_CHOPPED_WITH_SEEDS = "Срублено дерево + найдены семена!"
    SEED_PLANTED = "Семя посажено"
    PLOT_BUILT = "Построил {}!"
    CROP_HARVESTED = "Собрано {} семян и 1 дерево"
    CROP_HARVESTED_SINGULAR = "Собрано {} семя и 1 дерево"
    DESTROYED = "Разрушено"

    # Сохранение
    GAME_SAVED = "Игра сохранена"
    GAME_LOADED = "Игра загружена"
    NO_SAVE_FILE = "Нет доступных сохранений"
    LOAD_FAILED = "Не удалось загрузить: {}"

    # Погода 
    WEATHER_STANDARD = "Погода нормализовалась."
    WEATHER_RAIN = "Начался проливной дождь. Урожай растет быстрее!"
    WEATHER_DROUGHT = "Наступила засуха. Растениям не хватает воды..."
