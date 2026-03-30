"""Менеджер текстур."""
from __future__ import annotations
from typing import Optional
import pygame

from game.core.enums import ASSETS_DIR, TEXTURE_FILES, CELL


class TextureManager:
    """
    Менеджер текстур.
    
    Отвечает ТОЛЬКО за загрузку и предоставление текстур.
    """

    def __init__(self):
        self.textures: dict[str, Optional[pygame.Surface]] = {}
        self._load()

    def _load(self) -> None:
        """Загрузить все текстуры."""
        for name, filename in TEXTURE_FILES.items():
            try:
                path = f"{ASSETS_DIR}/{filename}"
                image = pygame.image.load(path).convert_alpha()
                self.textures[name] = pygame.transform.scale(image, (CELL, CELL))
            except pygame.error as e:
                print(f"Не удалось загрузить {path}: {e}")
                self.textures[name] = None

    def get(self, name: str) -> Optional[pygame.Surface]:
        """Получить текстуру по имени."""
        return self.textures.get(name)

    def has(self, name: str) -> bool:
        """Проверить наличие текстуры."""
        return name in self.textures and self.textures[name] is not None
