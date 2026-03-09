# main.py
import pygame
import random
from config import *
from world import World
from player import Player
from interface import Renderer, CraftMenu

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("8-bit farm: Refactored")
    clock = pygame.time.Clock()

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

                # ЛОГИКА В РЕЖИМЕ ИГРЫ
                elif game_state == STATE_GAME:
                    if event.key == pygame.K_LEFT: player.move(-1, 0, world)
                    if event.key == pygame.K_RIGHT: player.move(1, 0, world)
                    if event.key == pygame.K_UP: player.move(0, -1, world)
                    if event.key == pygame.K_DOWN: player.move(0, 1, world)

                    # Действия
                    current_cell = world.get_cell(player.x, player.y)

                    if event.key == pygame.K_SPACE:
                        # Рубить дерево
                        if current_cell == TREE:
                            world.set_cell(player.x, player.y, EMPTY)
                            player.wood += 1
                            if random.random() < 0.5: player.seeds += 1
                        
                        # Собирать урожай
                        elif current_cell in (PLANTED, STAGE_3): # Упростил проверку сбора
                             # Проверка зрелости через world.plant_age
                             # Но для простоты используем визуальную стадию,
                             # или читаем возраст напрямую:
                             if world.plant_age[player.y][player.x] >= GROWTH_TIME:
                                world.set_cell(player.x, player.y, FARM_PLOT)
                                world.plant_age[player.y][player.x] = -1
                                player.seeds += random.randint(1, 3)

                    # Копать (B)
                    if event.key == pygame.K_b:
                        if current_cell == EMPTY:
                            if player.tools["hoe"]:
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

                # ЛОГИКА В РЕЖИМЕ КРАФТА
                elif game_state == STATE_CRAFT:
                    if event.key == pygame.K_DOWN:
                        craft_menu.move_selection(1)
                    if event.key == pygame.K_UP:
                        craft_menu.move_selection(-1)
                    
                    if event.key == pygame.K_SPACE:
                        recipe = craft_menu.get_selected_recipe()
                        success, msg = player.craft(recipe)
                        print(msg)

        # --- ОБНОВЛЕНИЕ МИРА ---
        world.update_plants()
        
        if tick % 80 == 0:
            world.spread_forest(0.02)
        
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