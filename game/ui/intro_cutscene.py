import pygame
from game.config import COLORS

class IntroCutscene:
    def __init__(self, screen: pygame.Surface, slide_paths: list):
        self.screen = screen
        self.current_slide_idx = 0
        self.hint_font = pygame.font.SysFont(None, 24)

        # Предзагрузка всех слайдов в память
        self.slides = []
        for path in slide_paths:
            img = pygame.image.load(path).convert()
            scaled_img = pygame.transform.scale(img, self.screen.get_size())
            self.slides.append(scaled_img)

    def reset(self) -> None:
        """Сброс к первому слайду"""
        self.current_slide_idx = 0

    def advance(self) -> bool:
            """
            Перелистывает на следующий слайд
            """
            self.current_slide_idx += 1
            return self.current_slide_idx >= len(self.slides)
    
    def draw(self) -> None:
        if self.current_slide_idx >= len(self.slides):
            return

        current_img = self.slides[self.current_slide_idx]
        
        self.screen.blit(current_img, (0, 0))


        hint = self.hint_font.render("[ Нажмите Space чтобы продолженить ]", True, COLORS['TEXT'])
        hint_rect = hint.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() - 30))
        
        hint_bg = hint_rect.inflate(20, 10)
        pygame.draw.rect(self.screen, COLORS['MENU_BG'], hint_bg)
        pygame.draw.rect(self.screen, COLORS['MENU_BORDER'], hint_bg, 1)
        self.screen.blit(hint, hint_rect)