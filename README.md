# SberMA Farm

Инди-игра "Ферма" для проекта по программированию.

## Описание

2D фермерская игра на Pygame, где вы управляете персонажа, рубите деревья,
выращиваете урожай, крафтите предметы и торгуете с NPC-торговцем.

## Структура проекта

```
SberMA_game/
├── main.py                 # Точка входа
├── requirements.txt        # Зависимости
├── README.md
│
├── game/                   # Основной код игры
│   ├── __init__.py
│   ├── main_game.py        # Класс Game (игровой цикл)
│   │
│   ├── core/               # Базовые системы
│   │   ├── __init__.py
│   │   ├── enums.py        # Константы, перечисления
│   │   ├── events.py       # Менеджер событий
│   │   ├── errors.py       # Константы ошибок и сообщений
│   │   ├── fsm/            # Конечный автомат (FSM)
│   │   │   ├── __init__.py
│   │   │   ├── state.py    # Базовый класс State
│   │   │   └── fsm.py      # FSM (переключение состояний)
│   │   ├── pathfinding/    # Поиск пути
│   │   │   ├── __init__.py
│   │   │   └── astar.py    # Алгоритм A*
│   │   ├── commands/       # Command Pattern
│   │   │   ├── __init__.py
│   │   │   ├── base.py     # Базовый класс Command
│   │   │   ├── actions.py  # Команды действий
│   │   │   └── registry.py # Реестр команд
│   │   └── interfaces/     # Protocol-интерфейсы
│   │       ├── __init__.py
│   │       └── protocols.py
│   │
│   ├── entities/           # Сущности
│   │   ├── __init__.py
│   │   ├── player.py       # Игрок
│   │   ├── resources.py    # Хранение ресурсов
│   │   ├── crafting.py     # Система крафта
│   │   ├── trading.py      # Система торговли
│   │   └── npc/            # NPC система
│   │       ├── __init__.py
│   │       ├── base.py     # Базовый класс NPC
│   │       ├── merchant.py # NPC Торговец
│   │       └── states/     # Состояния NPC
│   │           ├── __init__.py
│   │           ├── sleep.py
│   │           └── walk.py
│   │
│   ├── world/              # Мир
│   │   ├── __init__.py
│   │   └── world.py        # Карта, клетки, растения
│   │
│   ├── ui/                 # Интерфейс
│   │   ├── __init__.py
│   │   ├── renderers/      # Рендереры
│   │   │   ├── __init__.py
│   │   │   ├── renderer.py     # Фасад Renderer
│   │   │   ├── textures.py     # TextureManager
│   │   │   ├── world.py        # WorldRenderer
│   │   │   └── entities.py     # PlayerRenderer, NPCRenderer, HUDRenderer
│   │   └── menus/          # Меню
│   │       ├── __init__.py
│   │       ├── base.py     # BaseMenu
│   │       ├── craft.py    # CraftMenu
│   │       └── shop.py     # ShopMenu
│   │
│   ├── config/             # Конфигурация
│   │   ├── __init__.py
│   │   ├── recipes.py      # Рецепты, магазин, строительство
│   │   └── input_handler.py # Обработка ввода
│   │
│   └── assets/             # Ресурсы
│       ├── images/         # Текстуры
│       └── sounds/         # Звуки
```

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

## Управление

| Клавиша | Действие |
|---------|----------|
| ← → ↑ ↓ | Перемещение |
| SPACE   | Рубить дерево / Собирать урожай |
| B       | Вскопать грядку |
| S       | Посадить семя |
| TAB     | Переключение: игра → крафт → магазин |

## Архитектура

| Компонент | Описание |
|-----------|----------|
| **Game** | Управляет игровым циклом, состояниями и обработкой событий |
| **World** | Хранит сетку мира, генерирует и обновляет объекты |
| **Player** | Позиция и действия игрока (композиция: ресурсы, крафт, торговля) |
| **Merchant (NPC)** | NPC-торговец с FSM (SLEEP/WALK), A* pathfinding |
| **FSM** | Универсальный конечный автомат для управления состояниями |
| **PathFinder (A\*)** | Поиск кратчайшего пути с обходом препятствий |
| **Command Pattern** | Реестр команд для обработки ввода |
| **Renderer** | Фасад для всех рендереров (мир, игрок, NPC, HUD, события) |
| **CraftMenu/ShopMenu** | UI меню крафта и магазина |
| **InputHandler** | Обработка ввода через Command Pattern |

## Технологии

- Python 3.10+
- Pygame 2.x

## Паттерны и принципы

- **SOLID** — SRP, Dependency Inversion через Protocol-интерфейсы
- **Composition over Inheritance** — Player делегирует ResourceStorage, CraftingSystem, TradingSystem
- **Command Pattern** — обработка ввода через реестр команд
- **FSM (Finite State Machine)** — управление состояниями NPC
- **A\* Pathfinding** — поиск пути с обходом препятствий
- **Facade** — Renderer объединяет все рендереры
- **Strategy** — разные состояния NPC (SleepState, WalkState)

## Планы

- [ ] NPC-вредитель (птица, портит урожай)
- [ ] Процедурная генерация карты (Perlin Noise / клеточные автоматы)
- [ ] Система строительства
- [ ] Новые предметы и рецепты
- [ ] Управление мышкой
