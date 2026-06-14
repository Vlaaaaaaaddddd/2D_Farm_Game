# SberMA Farm

2D-ферма на Pygame — учебный инди-проект по программированию.

## Описание

Игрок исследует сеточное поле: рубит деревья, строит грядки и пугала, сажает семена и собирает урожай. Ресурсы можно покупать и продавать у **трёх NPC-торговцев** на карте (**TAB** открывает магазин у ближайшего). Погода влияет на рост культур и скорость NPC; в засуху на экране появляются трещины (L-system).

**Стая вредительных птиц** (3 NPC) бродит по карте, ищет незащищённые грядки и портит урожай. Поведение стаи строится на **Boids** (separation, cohesion, alignment). Торговцы при прогулке используют Boids с **отдельными настройками** — в основном separation, чтобы не сбиваться в одну точку. От птиц спасают пугало и близость игрока.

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
| TAB | Магазин **ближайшего** торговца (рядом и не спит); повторный TAB закрывает |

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
6. Постройте **пугало**, чтобы птицы не атаковали грядки в радиусе защиты.

Баланс, спавны, Boids и погода настраиваются в `game/config/settings.py`.

## Алгоритмы

| Алгоритм | Сложность | Где | Назначение |
|----------|-----------|-----|------------|
| **A\*** | лёгкий | `core/pathfinding/astar.py` | Путь торговца и птиц по сетке |
| **Markov chain** | средний | `core/weather/markov_engine.py` | Переходы между типами погоды |
| **Perlin noise** | сложный | `core/perlin_noise/perlin_noise.py` | Генерация ландшафта (камень, деревья) |
| **L-system** | средний | `core/weather/crack_graph.py` | Трещины на экране в засуху |
| **Boids** | сложный | `core/boids/` | Стая птиц и группа торговцев (разные параметры в `settings.py`) |
| **deltaTime** | лёгкий | `main_game.py`, `game_loop.py` | Время кадра для FPS-счётчика |
| **Circular buffer (FPS)** | лёгкий | `core/debug/fps_counter.py` | Сглаженный FPS в HUD |

### Boids — как подключено

**Птицы** (`BIRD_BOID_*` в `settings.py`):
- **Сборка** — `entities/npc/pest_bird_flock.py`
- **Выбор цели** — `entities/npc/states/bird_states.py`
- **Развод** — `BirdFlock.apply()` в `game_loop.py`

**Торговцы** (`MERCHANT_BOID_*` — сильнее separation, без cohesion):
- **Сборка** — `entities/npc/merchant_group.py`
- **Точки маршрута** — `entities/npc/states/walk.py` (`MerchantWalkState`)
- **Развод** — `merchant_group.boids.apply()` в `game_loop.py`

**Общее:** alignment через `last_dx` / `last_dy` в `base_move_state.py`; `clamp_boid_offset()` в `core/boids/steering.py`.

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
│   ├── main_game.py        # Класс Game: pygame, окно, dt, FPS, ввод, отрисовка
│   ├── bootstrap.py        # Сборка GameSession (composition root)
│   ├── game_loop.py        # Тик симуляции (мир, погода, NPC, стая)
│   │
│   ├── core/
│   │   ├── input_handler/  # Обработка клавиатурного ввода
│   │   ├── fsm/            # Конечный автомат для NPC
│   │   ├── pathfinding/    # A* по сетке
│   │   ├── perlin_noise/   # Генерация шума Перлина
│   │   ├── boids/          # BoidSteering, BirdFlock
│   │   ├── commands/       # Command + Registry для ввода в поле
│   │   ├── debug/          # FpsCounter (кольцевой буфер)
│   │   ├── interfaces/     # Protocol-интерfaces (IWorld, IProtector, …)
│   │   └── weather/        # WeatherSystem, Markov, crack_graph (L-system)
│   │
│   ├── entities/
│   │   ├── player/
│   │   ├── systems/        # ResourceStorage, TradingSystem
│   │   ├── buildings/      # Scarecrow
│   │   └── npc/            # NPC, Merchant, MerchantGroup, PestBird, PestBirdFlock + states/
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
│   │   ├── settings.py     # Сетка, FPS, баланс, погода, спавны, Boids
│   │   ├── enums.py        # CellType, GameState, WeatherType, ResourceType
│   │   ├── events.py       # EventManager — всплывающие сообщения
│   │   ├── errors.py       # Тексты ошибок и успеха
│   │   ├── constants.py    # UI, цвета, пути к ассетам, L-system
│   │   ├── keybinds.py
│   │   └── recipes.py      # Магазин, строительство, посадка
│   │
│   ├── assets/
│   │   ├── images/
│   │   └── sounds/         # background.mp3 (опционально)
│   │
│   └── tests/
│       ├── conftest.py
│       ├── test_crack_graph.py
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
| **Game** | Обёртка pygame: окно, clock, `dt`, FPS-счётчик, события, `GameLoop`, `Renderer` |
| **bootstrap** | Composition root: сборка `GameSession` (мир, игрок, UI, NPC, стая, ввод) |
| **GameLoop** | Симуляция по тикам; обновление торговцев и птиц, `Boids.apply()` для обеих групп |
| **World** | Сетка клеток, рост растений, распространение леса, `active_crops`, `protectors` |
| **Player** | Позиция, действия; `ResourceStorage`, `TradingSystem`; защитник грядок |
| **MerchantGroup** | Три торговца + `BirdFlock`; TAB к ближайшему |
| **Merchant** | NPC с FSM (sleep / walk / idle), A*, Boids в маршруте |
| **PestBirdFlock** | Сборка стаи: список птиц + `BirdFlock`; каждая птица знает `flock` |
| **PestBird** | NPC-вредитель, FSM (walk / attack / idle), A*, Boids при выборе цели |
| **Scarecrow** | Защитник грядок с радиусом |
| **FSM** | Состояния NPC (паттерн «Состояние») |
| **PathFinder (A\*)** | Путь по сетке; непроходимы камни и границы |
| **Command + Registry** | Ввод в поле: `MoveCommand`, `PlaceBuildingCommand`, `ActionPrimaryCommand`, … |
| **Renderer** | Фасад: мир, сущности, HUD (ресурсы + FPS), события, погода |
| **WeatherSystem** | Смена погоды (Markov), модификаторы роста и скорости NPC, трещины |
| **FpsCounter** | Скользящее среднее FPS за последние 60 кадров |

## Тесты

```bash
pip install pytest
pytest
```

47 тестов: pathfinder, Perlin, Markov, L-system (трещины), торговля, торговец, мир, game loop, толкание NPC и др. (`game/tests/`).

## Технологии

- Python 3.10+
- Pygame ≥ 2.5
- pytest (разработка)

## Паттерны и принципы

- **SRP / композиция** — ресурсы и торговля в `entities/systems/`
- **Command** — команды для действий игрока на поле (`core/commands/`)
- **FSM** — поведение NPC (торговец и птицы)
- **Facade** — `Renderer`
- **Protocol** — абстракции в `core/interfaces/`
- **Dependency Injection** — зависимости собираются в `bootstrap.build_game_session()`
- **Model / View** — логика в `world` / `entities` / `core`, отрисовка в `ui/`
