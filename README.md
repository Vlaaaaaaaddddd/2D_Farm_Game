# SberMA Farm

Игра, симулятор фермы с видом сверху. Учебный проект

## Описание

Игрок исследует сеточное поле: рубит деревья, строит грядки и пугала, сажает семена и собирает урожай. Ресурсы можно покупать и продавать у **NPC-торговцев** на карте. Погода влияет на рост культур и скорость NPC.

**Стая вредительных птиц** бродит по карте, ищет незащищённые грядки и портит урожай.

## Запуск

```bash
pip install -r requirements.txt
python main.py
```
Требования: Python 3.10+, Pygame 2.5+.


## Управление

### Поле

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
2. В меню **B** выберите грядку → **F** на пустой клетке (нужна мотыга или молоток и ресурсы).
3. **S** на грядке — посадка; растение проходит стадии роста до зрелости (скорость зависит от погоды).
4. **SPACE** на зрелой культуре — сбор урожая.
5. **TAB** у торговца — покупка инструментов и продажа лишнего.
6. Постройте **пугало**, чтобы птицы не атаковали грядки в радиусе защиты.

Баланс, спавны, Boids и погода настраиваются в `game/config/settings.py`.

## Архитектура

Проект построен по принципу **слоистой архитектуры** с явным разделением модели, логики и представления.

### Поведение NPC (FSM)

Каждый NPC наследует `NPC` и получает свой **конечный автомат** (`core/fsm/`):

| NPC | Состояния | Алгоритмы внутри состояний |
|-----|-----------|---------------------------|
| **Merchant** | sleep → walk → idle | A* к точкам маршрута, Boids через `MerchantGroup` |
| **PestBird** | walk → attack → idle | A* к грядкам, Boids через `PestBirdFlock` |


### Ввод игрока
Действия на поле оформлены как **команды** (`core/commands/`):


### Абстракции (Protocol)

`core/interfaces/protocols.py` задаёт контракты для слабой связанности:

| Protocol | Реализации | Зачем |
|----------|-----------|-------|
| `IWorld` | `World` | Pathfinding, команды, NPC не зависят от конкретного мира |
| `IPlayer` / `IStorage` | `Player` / `ResourceStorage` | UI и торговля читают инвентарь через интерфейс |
| `IProtector` | `Player`, `Scarecrow` | Защита грядок от птиц |
| `IPushable` | `NPC` | Цепочка толкания при движении игрока |
| `IEventManager` | `EventManager` | Обратная связь без привязки к Pygame |
| `IStateHandler` | `Game._set_state` | Смена `GameState` из ввода |

## Алгоритмы
| Алгоритм | Сложность | Где | Назначение |
|----------|-----------|-----|------------|
| **A\*** | лёгкий | `core/pathfinding/astar.py` | Путь торговца и птиц по сетке |
| **deltaTime** | лёгкий | `main_game.py`, `game_loop.py` | Время кадра для FPS-счётчика |
| **Circular buffer (FPS)** | лёгкий | `core/debug/fps_counter.py` | Сглаженный FPS в HUD |
| **Markov chain** | средний | `core/weather/markov_engine.py` | Переходы между типами погоды |
| **L-system** | средний | `core/weather/crack_graph.py` | Трещины на экране в засуху |
| **Boids** | средний | `core/boids/` | Стая птиц и группа торговцев |
| **Perlin noise** | сложный | `core/perlin_noise/perlin_noise.py` | Генерация ландшафта (камень, деревья) |



## Структура проекта

```
SberMA_game/
├── main.py                 # Точка входа → Game().run()
├── requirements.txt
├── pytest.ini
├── README.md
│
├── game/
│   ├── __init__.py         # Реэкспорт Game
│   ├── main_game.py        # Game: Pygame, главный цикл, сохранение, музыка
│   ├── bootstrap.py        # Composition root → GameSession
│   ├── game_loop.py        # Тик симуляции (мир, погода, NPC, Boids)
│   ├── save_system.py      # JSON-сериализация сессии (savegame.json)
│   │
│   ├── core/               # Инфраструктура без UI
│   │   ├── input_handler/  # Маршрутизация ввода по GameState
│   │   ├── fsm/            # Конечный автомат для NPC
│   │   ├── pathfinding/    # A* по сетке
│   │   ├── perlin_noise/   # Генерация шума Перлина
│   │   ├── boids/          # BoidSteering, BirdFlock
│   │   ├── commands/       # Command + Registry для действий на поле
│   │   ├── debug/          # FpsCounter (кольцевой буфер)
│   │   ├── interfaces/     # Protocol-интерфейсы (IWorld, IProtector, …)
│   │   ├── audio.py        # SoundManager — SFX
│   │   └── weather/        # WeatherSystem, Markov, crack_graph (L-system)
│   │
│   ├── entities/           # Доменные объекты
│   │   ├── player/         # Player + действия на клетках
│   │   ├── systems/        # ResourceStorage, TradingSystem
│   │   ├── buildings/      # Scarecrow (IProtector)
│   │   └── npc/            # NPC, Merchant, MerchantGroup, PestBird, PestBirdFlock
│   │       └── states/     # sleep, walk, idle, bird_states, base_move_state
│   │
│   ├── world/
│   │   └── world.py        # Сетка, рост, лес, active_crops, protectors
│   │
│   ├── ui/                 # Представление
│   │   ├── renderers/      # Renderer (фасад), world, entities, weather, textures
│   │   ├── menus/          # MainMenu, PauseMenu, BuildMenu, MerchantMenu
│   │   ├── camera.py       # Камера и deadzone
│   │   └── intro_cutscene.py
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
│       ├── test_player_save.py
│       ├── test_trading_system.py
│       ├── test_world_generation.py
│       └── test_world_plants.py
```

## Ключевые компоненты
| Компонент | Роль |
|-----------|------|
| **Game** | Обёртка Pygame: окно, clock, `dt`, FPS, события, делегирование в `GameLoop` и `Renderer` |
| **bootstrap / GameSession** |единая сборка всех зависимостей сессии |
| **GameLoop** | Симуляция по тикам|
| **World** | Сетка клеток, рост растений, распространение леса |
| **Player** | Позиция, действия; системы игрока; защитник грядок |
| **MerchantGroup** | Четыре торговца + `BirdFlock`; TAB к ближайшему |
| **PestBirdFlock** | Сборка стаи: список птиц + `BirdFlock` |
| **InputHandler** | Маршрутизация ввода: меню, пауза, команды на поле |
| **CommandRegistry** | Реестр команд игрока |
| **Renderer** | Фасад: мир, сущности, HUD, события, погода, меню |
| **WeatherSystem** | Смена погоды (Markov), модификаторы роста и скорости NPC, трещины |
| **SaveSystem** | Сохранение/загрузка |

## Тесты

```bash
pip install pytest
pytest
```

50 тестов: pathfinder, Perlin, Markov, L-system (трещины), торговля, торговец, мир, game loop, толкание NPC, сериализация игрока и др. (`game/tests/`).

## Технологии

- Python 3.10+
- Pygame ≥ 2.5
- pytest (разработка)
