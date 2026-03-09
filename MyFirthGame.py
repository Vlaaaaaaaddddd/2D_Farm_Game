import pygame
import random

pygame.init()

"""
------------------------------------------
Настройки
"""
CELL = 64
GROWTH_TIME = 200
WIDTH, HEIGHT = 64 * 16, 64 * 9
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("8-bit farm: Craft Menu Update")

player_x = 5
player_y = 5
size = CELL

# типы клеток
EMPTY = 0
TREE = 1
FARM_PLOT = 2
PLANTED = 3
STONE = 4
STAGE_1 = 5
STAGE_2 = 6
STAGE_3 = 7

cols = WIDTH // CELL
rows = HEIGHT // CELL

"""
------------------------------------------
Состояния игры и Рецепты (НОВОЕ)
"""
# Состояния
STATE_GAME = 0
STATE_CRAFT = 1
game_state = STATE_GAME

# Список рецептов. Чтобы добавить новый, просто добавь строчку сюда!
# 'key' нужен, чтобы мы знали, какую переменную менять у игрока
craft_recipes = [
    {"name": "Мотыга", "cost_wood": 3, "cost_seeds": 0, "key": "hoe"},
    {"name": "Супер-Семя", "cost_wood": 0, "cost_seeds": 5, "key": "super_seed"}, # Пример будущего предмета
    {"name": "Забор", "cost_wood": 2, "cost_seeds": 0, "key": "fence"}, # Пример
]

selected_recipe_index = 0 # Какой пункт меню сейчас выбран

"""
------------------------------------------
Генерация мира
"""
grid = []
for y_cell in range(rows):
    row = []
    for x_cell in range(cols):
        r = random.random()
        if r < 0.1:
            row.append(TREE)
        elif r < 0.2:
            row.append(STONE)
        else:
            row.append(EMPTY)
    grid.append(row)

plant_age = [[-1 for _ in range(cols)] for _ in range(rows)]

# Инвентарь
player_wood = 5 # Дадим немного дерева для теста
player_seeds = 0
player_tools = {
    "hoe": False,
    "fence": 0,
    "super_seed": 0
}

clock = pygame.time.Clock()
running = True

"""
------------------------------------------
Функции
"""
def draw_grid():
    colors = {
        EMPTY: (200, 200, 200),
        TREE: (0, 150, 0),
        FARM_PLOT: (150, 100, 50),
        PLANTED: (0, 255, 0),
        STONE: (100, 100, 100),
        STAGE_1: (180, 255, 180),
        STAGE_2: (140, 230, 140),
        STAGE_3: (100, 200, 100),
    }

    for y_cell, row in enumerate(grid):
        for x_cell, cell in enumerate(row):
            rect = pygame.Rect(x_cell * CELL, y_cell * CELL, CELL, CELL)
            pygame.draw.rect(screen, colors[cell], rect)
            pygame.draw.rect(screen, (230, 230, 230), rect, 1)

def draw_hud():
    font = pygame.font.SysFont(None, 24)
    
    hoe_status = "ЕСТЬ" if player_tools["hoe"] else "НЕТ"
    hud_text = f"Дерево: {player_wood} | Семена: {player_seeds} | Мотыга: {hoe_status} | Крафт: [TAB]"
    
    # Рисуем черную подложку под текст, чтобы было видно на любом фоне
    text_surf = font.render(hud_text, True, (255, 255, 255))
    pygame.draw.rect(screen, (0,0,0), (5, 5, text_surf.get_width()+10, 30))
    screen.blit(text_surf, (10, 10))

# --- НОВАЯ ФУНКЦИЯ: ОТРИСОВКА МЕНЮ КРАФТА ---
def draw_craft_menu():
    # 1. Полупрозрачный фон
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180) # Прозрачность (0-255)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # 2. Рамка меню
    menu_width, menu_height = 400, 300
    menu_x = (WIDTH - menu_width) // 2
    menu_y = (HEIGHT - menu_height) // 2
    
    pygame.draw.rect(screen, (50, 50, 50), (menu_x, menu_y, menu_width, menu_height))
    pygame.draw.rect(screen, (255, 255, 255), (menu_x, menu_y, menu_width, menu_height), 3)

    # 3. Заголовок
    title_font = pygame.font.SysFont(None, 40)
    title = title_font.render("КРАФТИНГ", True, (255, 255, 255))
    screen.blit(title, (menu_x + 120, menu_y + 20))

    # 4. Список рецептов
    font = pygame.font.SysFont(None, 30)
    
    for i, recipe in enumerate(craft_recipes):
        color = (200, 200, 200)
        prefix = "  "
        
        # Если этот пункт выбран
        if i == selected_recipe_index:
            color = (255, 255, 0) # Желтый
            prefix = "> "
        
        # Проверка: хватает ли ресурсов?
        can_afford = player_wood >= recipe["cost_wood"] and player_seeds >= recipe["cost_seeds"]
        
        # Формируем строку: Название (цена)
        cost_text = []
        if recipe["cost_wood"] > 0: cost_text.append(f"{recipe['cost_wood']} дер.")
        if recipe["cost_seeds"] > 0: cost_text.append(f"{recipe['cost_seeds']} сем.")
        full_cost_str = ", ".join(cost_text)

        text_str = f"{prefix}{recipe['name']} ({full_cost_str})"
        
        # Если ресурсов не хватает, делаем текст красным (если выбран) или серым
        if not can_afford and i == selected_recipe_index:
            color = (255, 100, 100)
        
        text_surf = font.render(text_str, True, color)
        screen.blit(text_surf, (menu_x + 40, menu_y + 80 + i * 40))

    # Подсказка
    hint_font = pygame.font.SysFont(None, 20)
    hint = hint_font.render("SPACE - создать | TAB - выход", True, (150, 150, 150))
    screen.blit(hint, (menu_x + 80, menu_y + menu_height - 30))


def move_player(dx, dy):
    global player_x, player_y
    new_x = player_x + dx
    new_y = player_y + dy
    if not (0 <= new_x < cols and 0 <= new_y < rows): return
    if grid[new_y][new_x] == STONE: return
    player_x = new_x
    player_y = new_y

def spread_forest(world, spread_chance=0.02):
    # (Код тот же, сократил для читаемости)
    width = len(world[0])
    height = len(world)
    new_trees = []
    for y in range(height):
        for x in range(width):
            if world[y][x] == TREE:
                if random.random() < spread_chance:
                    neighbors = [(x+2, y), (x-2, y), (x, y+2), (x, y-2)]
                    random.shuffle(neighbors)
                    for nx, ny in neighbors:
                        if 0 <= nx < width and 0 <= ny < height:
                            if world[ny][nx] == EMPTY:
                                new_trees.append((nx, ny))
                                break
    for (x, y) in new_trees: world[y][x] = TREE

"""
------------------------------------------
Основной цикл
"""
tick = 0

while running:
    clock.tick(10)
    tick += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- ЛОГИКА ПЕРЕКЛЮЧЕНИЯ РЕЖИМОВ ---
        if event.type == pygame.KEYDOWN:
            
            if event.key == pygame.K_TAB:
                # Переключаем состояние: Игра <-> Крафт
                if game_state == STATE_GAME:
                    game_state = STATE_CRAFT
                else:
                    game_state = STATE_GAME

            # --- УПРАВЛЕНИЕ В ЗАВИСИМОСТИ ОТ СОСТОЯНИЯ ---
            
            # 1. Если мы В ИГРЕ
            if game_state == STATE_GAME:
                if event.key == pygame.K_LEFT: move_player(-1, 0)
                if event.key == pygame.K_RIGHT: move_player(1, 0)
                if event.key == pygame.K_UP: move_player(0, -1)
                if event.key == pygame.K_DOWN: move_player(0, 1)

                current_cell = grid[player_y][player_x]

                # SPACE - действие в мире
                if event.key == pygame.K_SPACE:
                    if current_cell == TREE:
                        grid[player_y][player_x] = EMPTY
                        player_wood += 1
                        if random.random() < 0.5: player_seeds += 1
                    
                    elif current_cell in (PLANTED, STAGE_3):
                        if plant_age[player_y][player_x] >= GROWTH_TIME:
                            grid[player_y][player_x] = FARM_PLOT
                            plant_age[player_y][player_x] = -1
                            player_seeds += random.randint(1, 3)

                # B - копать грядку (нужна мотыга)
                if event.key == pygame.K_b:
                    if current_cell == EMPTY:
                        if player_tools["hoe"]:
                            grid[player_y][player_x] = FARM_PLOT
                            print("Вскопана грядка!")
                        else:
                            print("Нужна мотыга! Нажми TAB для крафта.")

                # S - сажать
                if event.key == pygame.K_s:
                    if current_cell == FARM_PLOT and player_seeds > 0:
                        grid[player_y][player_x] = STAGE_1
                        plant_age[player_y][player_x] = 0
                        player_seeds -= 1

            # 2. Если мы В МЕНЮ КРАФТА
            elif game_state == STATE_CRAFT:
                if event.key == pygame.K_DOWN:
                    selected_recipe_index = (selected_recipe_index + 1) % len(craft_recipes)
                
                if event.key == pygame.K_UP:
                    selected_recipe_index = (selected_recipe_index - 1) % len(craft_recipes)
                
                if event.key == pygame.K_SPACE:
                    # Пытаемся скрафтить
                    recipe = craft_recipes[selected_recipe_index]
                    
                    # Проверка ресурсов
                    if player_wood >= recipe["cost_wood"] and player_seeds >= recipe["cost_seeds"]:
                        
                        # Проверка: не крафтим ли мы инструмент повторно?
                        item_key = recipe["key"]
                        if item_key == "hoe" and player_tools["hoe"]:
                            print("У вас уже есть мотыга!")
                        else:
                            # Списываем ресурсы
                            player_wood -= recipe["cost_wood"]
                            player_seeds -= recipe["cost_seeds"]
                            
                            # Выдаем предмет
                            if item_key == "hoe":
                                player_tools["hoe"] = True
                            else:
                                player_tools[item_key] += 1
                                
                            print(f"Скрафчено: {recipe['name']}")
                    else:
                        print("Не хватает ресурсов!")


    # --- ОБНОВЛЕНИЕ МИРА (только если не в паузе/крафте, или можно оставить и так) ---
    # Если хочешь, чтобы мир замирал во время крафта, сделай отступ для этого блока под if game_state == STATE_GAME:
    
    for y in range(rows):
        for x in range(cols):
            cell = grid[y][x]
            if cell in (STAGE_1, STAGE_2, STAGE_3, PLANTED):
                plant_age[y][x] += 1
                age = plant_age[y][x]
                if age == 50: grid[y][x] = STAGE_2
                elif age == 100: grid[y][x] = STAGE_3
                elif age >= GROWTH_TIME: grid[y][x] = PLANTED

    if tick % 80 == 0: spread_forest(grid, 0.02)
    if random.random() < 0.001:
        ry, rx = random.randint(0, rows - 1), random.randint(0, cols - 1)
        if grid[ry][rx] == EMPTY: grid[ry][rx] = TREE

    """
    ------------------------------------------
    Отрисовка
    """
    screen.fill((21, 255, 0))
    draw_grid()
    pygame.draw.rect(screen, (255, 0, 0), (player_x * CELL, player_y * CELL, size, size))
    
    # Если есть мотыга, рисуем точку на игроке
    if player_tools["hoe"]:
        pygame.draw.circle(screen, (0,0,0), (player_x*CELL+32, player_y*CELL+32), 5)
    
    draw_hud()

    # Если открыто меню крафта, рисуем его поверх всего
    if game_state == STATE_CRAFT:
        draw_craft_menu()

    pygame.display.flip()

pygame.quit()