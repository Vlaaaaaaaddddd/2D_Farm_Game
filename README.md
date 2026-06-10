# SberMA Farm

2D-ферма на Pygame — учебный инди-проект по программированию.

## Описание

Игрок исследует сеточное поле: рубит деревья, строит грядки и пугала, сажает семена и собирает урожай. Ресурсы можно покупать и продавать у NPC-торговца. Погода влияет на рост культур и скорость NPC. Вредительная птица ищет незащищённые грядки и портит урожай — от неё спасают пугало и близость игрока.

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

Требования: Python 3.10+, Pygame 2.5+.

Фоновая музыка (опционально): положите `background.mp3` в `game/assets/sounds/`. Если файла нет, игра запустится без звука.

## Управление

Привязки в режиме поля — `game/config/keybinds.py`. Меню — `game/ui/menus/`.

### Поле (`GameState.GAME`)

| Клавиша | Действие |
|---------|----------|
| ← → ↑ ↓ | Перемещение (можно толкать NPC) |
| SPACE | Срубить дерево или собрать урожай (по типу клетки под игроком) |
| S | Посадить семя на грядке |
| B | Меню строительства |
| F | Поставить выбранную постройку на пустой клетке |
| D | Снести постройку / объект на клетке |
| TAB | Магазин торговца (только рядом с ним и пока он не спит) |

### Магазин торговца (`GameState.SHOP`)

| Клавиша | Действие |
|---------|----------|
| ↑ ↓ | Выбор позиции в списке |
| SPACE | Купить или продать выбранный товар |
| TAB / ESC | Вернуться в игру |

### Меню строительства (`GameState.BUILD_MENU`)

| Клавиша | Действие |
|---------|----------|
| ↑ ↓ | Выбор чертежа |
| SPACE | Выбрать чертеж (затем поставить его клавишей F на поле) |
| ESC | Закрыть меню |

Для грядки нужна **мотыга**, для пугала — **молоток** (покупаются у торговца). Стоимость чертежей — в `game/config/recipes.py`.

## Игровой цикл

1. Рубите деревья → дерево и с шансом семена.
2. В меню **B** выберите грядку → **F** на пустой клетке (нужна мотыга и ресурсы).
3. **S** на грядке — посадка; растение проходит стадии роста до зрелости (скорость зависит от погоды).
4. **SPACE** на зрелой культуре — сбор урожая.
5. **TAB** у торговца — покупка инструментов и продажа лишнего.
6. Постройте **пугало**, чтобы птица не атаковала грядки в радиусе защиты.

Баланс, спавны и погода настраиваются в `game/config/settings.py`.

## Структура проекта

```
SberMA_game/
├── main.py                 # Точка входа
├── requirements.txt
├── pytest.ini
├── README.md
│
├── game/
│   ├── __init__.py         # Реэкспорт Game
│   ├── main_game.py        # Класс Game: pygame, окно, ввод, отрисовка
│   ├── bootstrap.py        # Сборка GameSession (composition root)
│   ├── game_loop.py        # Тик симуляции (мир, погода, NPC)
│   │
│   ├── core/
│   │   ├── input_handler/  # Обработка клавиатурного ввода
│   │   ├── fsm/            # Конечный автомат для NPC
│   │   ├── pathfinding/    # A* по сетке
│   │   ├── perlin_noise/   # Генерация шума Перлина
│   │   ├── commands/       # Command + Registry для ввода в поле
│   │   ├── interfaces/     # Protocol-интерфейсы (IWorld, IProtector, …)
│   │   └── weather/        # WeatherSystem
│   │
│   ├── entities/
│   │   ├── player/
│   │   ├── systems/        # ResourceStorage, TradingSystem
│   │   ├── buildings/      # Scarecrow
│   │   └── npc/            # NPC, Merchant, PestBird + states/
│   │
│   ├── world/
│   │   └── world.py        # Сетка, рост, лес, защита грядок
│   │
│   ├── ui/
│   │   ├── renderers/      # Renderer, world, entities, weather
│   │   ├── menus/          # MerchantMenu, BuildMenu
│   │   └── camera.py       # Камера и deadzone
│   │
│   ├── config/
│   │   ├── settings.py     # Сетка, FPS, баланс, погода, спавны
│   │   ├── enums.py        # CellType, GameState, WeatherType, ResourceType
│   │   ├── events.py       # EventManager — всплывающие сообщения
│   │   ├── errors.py       # Тексты ошибок и успеха
│   │   ├── constants.py    # UI, цвета, пути к ассетам
│   │   ├── keybinds.py
│   │   └── recipes.py      # Магазин, строительство, посадка
│   │
│   ├── assets/
│   │   ├── images/
│   │   └── sounds/         # background.mp3 (опционально)
│   │
│   └── tests/
│       ├── conftest.py
│       ├── test_game_loop.py
│       ├── test_markov_engine.py
│       ├── test_merchant.py
│       ├── test_npc_push.py
│       ├── test_pathfinder.py
│       ├── test_perlin_noise.py
│       ├── test_trading_system.py
│       ├── test_world_generation.py
│       └── test_world_plants.py
```

## Архитектура

| Компонент | Описание |
|-----------|----------|
| **Game** | Обёртка pygame: окно, clock, события, вызов `GameLoop` и `Renderer` |
| **bootstrap** | Composition root: сборка `GameSession` (мир, игрок, UI, NPC, ввод) |
| **GameLoop** | Симуляция по тикам; пауза в SHOP / BUILD_MENU |
| **World** | Сетка клеток, рост растений, распространение леса, реестр `active_crops`, `protectors` |
| **Player** | Позиция, действия; композиция: `ResourceStorage`, `TradingSystem`; игрок — защитник грядок |
| **Merchant** | NPC с FSM (sleep / walk / idle), A*, открытие магазина по TAB |
| **PestBird** | NPC-вредитель, FSM (walk / attack / idle), атакует незащищённые грядки |
| **Scarecrow** | Защитник грядок с радиусом (создаётся при установке пугала) |
| **FSM** | Состояния NPC (паттерн «Состояние») |
| **PathFinder (A\*)** | Путь по сетке; непроходимы камни и границы |
| **Command + Registry** | Ввод в поле через команды (`MoveCommand`, `ActionPrimaryCommand`, …) |
| **Renderer** | Фасад: мир, сущности, HUD, события, погода |
| **MerchantMenu** | Покупка и продажа у торговца |
| **BuildMenu** | Выбор чертежа постройки |
| **InputHandler** | Клавиатура, TAB/B/ESC, делегирование в реестр и меню |
| **EventManager** | Краткоживущие сообщения об успехе и ошибках |
| **WeatherSystem** | Смена погоды (марковские переходы), модификаторы роста и скорости NPC |
| **ResourceStorage** | Дерево, семена, монеты, флаги инструментов |
| **TradingSystem** | Логика сделок в магазине |

## Тесты

```bash
pip install pytest
pytest
```

34 теста: pathfinder, погода (Markov), торговля, торговец, мир, game loop, толкание NPC и др. (`game/tests/`).

## Технологии

- Python 3.10+
- Pygame ≥ 2.5
- pytest (разработка)

## Паттерны и принципы

- **SRP / композиция** — ресурсы и торговля вынесены в `entities/systems/`
- **Command** — реестр команд для ввода на поле
- **FSM** — поведение NPC (торговец и птица)
- **Facade** — `Renderer`
- **Protocol** — абстракции в `core/interfaces/`
- **Dependency Injection** — зависимости собираются в `bootstrap.build_game_session()`
- **Model / View** — логика в `world` / `entities` / `core`, отрисовка в `ui/`
