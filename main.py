# main.py
import pygame
import random
from config import *
from world import World
from player import Player
from interface import Renderer, CraftMenu


def handle_game_event(event, player, world):
    """Обработка событий в режиме игры."""
    # Движение
    if event.key == pygame.K_LEFT:
        player.move(-1, 0, world)
    elif event.key == pygame.K_RIGHT:
        player.move(1, 0, world)
    elif event.key == pygame.K_UP:
        player.move(0, -1, world)
    elif event.key == pygame.K_DOWN:
        player.move(0, 1, world)

    # Действия
    current_cell = world.get_cell(player.x, player.y)

    if event.key == pygame.K_SPACE:
        # Рубить дерево
        if current_cell == TREE:
            world.set_cell(player.x, player.y, EMPTY)
            player.wood += 1
            if random.random() < 0.5:
                player.seeds += 1

        # Собирать урожай
        elif current_cell in (PLANTED, STAGE_3):
            if world.plant_age[player.y][player.x] >= GROWTH_TIME:
                world.set_cell(player.x, player.y, FARM_PLOT)
                world.plant_age[player.y][player.x] = -1
                player.seeds += random.randint(1, 3)

    # Копать грядку (B)
    if event.key == pygame.K_b:
        if current_cell == EMPTY:
            if player.tools.get("hoe"):
                world.set_cell(player.x, player.y, FARM_PLOT)
                print("Вскопана грядка!")
            else:
                print("Нужна мотыга! Нажми TAB для крафта.")

    # Сажать (S)
    if event.key == pygame.K_s:
        if current_cell == FARM_PLOT and player.seeds > 0:
            world.set_cell(player.x, player.y, STAGE_1)
            world.plant_age[player.y][player.x] = 0
            player.seeds -= 1


def handle_craft_event(event, craft_menu, player):
    """Обработка событий в режиме крафта."""
    if event.key == pygame.K_DOWN:
        craft_menu.move_selection(1)
    elif event.key == pygame.K_UP:
        craft_menu.move_selection(-1)
    elif event.key == pygame.K_SPACE:
        recipe = craft_menu.get_selected_recipe()
        success, msg = player.craft(recipe)
        print(msg)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sberma Farm")
    clock = pygame.time.Clock()

    # Инициализация звука
    pygame.mixer.init()
    try:
        pygame.mixer.music.load(f"{SOUND_DIR}/{BGMUSIC_FILE}")
        pygame.mixer.music.play(-1)  # -1 = бесконечный повтор
        pygame.mixer.music.set_volume(0.5)
    except pygame.error as e:
        print(f"Не удалось загрузить музыку: {e}")

    # Инициализация объектов
    world = World()
    player = Player(5, 5)
    renderer = Renderer(screen)
    craft_menu = CraftMenu(renderer)

    game_state = STATE_GAME
    running = True
    tick = 0

    while running:
        clock.tick(FPS)
        tick += 1

        # --- ОБРАБОТКА СОБЫТИЙ ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                # Переключение режимов
                if event.key == pygame.K_TAB:
                    game_state = STATE_CRAFT if game_state == STATE_GAME else STATE_GAME

                # Логика по режимам
                elif game_state == STATE_GAME:
                    handle_game_event(event, player, world)
                elif game_state == STATE_CRAFT:
                    handle_craft_event(event, craft_menu, player)

        # --- ОБНОВЛЕНИЕ МИРА ---
        world.update_plants()

        if tick % 480 == 0:  # Каждые 8 секунд при 60 FPS
            world.spread_forest(0.003)

        world.random_spawn()

        # --- ОТРИСОВКА ---
        renderer.draw_world(world)
        renderer.draw_player(player)
        renderer.draw_hud(player)

        if game_state == STATE_CRAFT:
            craft_menu.draw(player)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()