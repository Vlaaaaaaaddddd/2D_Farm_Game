import pygame

from game.config import SFX_MAPPING, SFX_VOLUME


class SoundManager:
    """Менеджер звуковых эффектов"""
    def __init__(self):
        self.sounds = {}
        self._load_sounds()

    def _load_sounds(self) -> None:
        for name, path in SFX_MAPPING.items():
            try:
                sound = pygame.mixer.Sound(path)
                sound.set_volume(SFX_VOLUME)
                self.sounds[name] = sound
            except pygame.error:
                print(f"Не удалось загрузить звук {name}")

    def play(self, name: str) -> None:
        sound = self.sounds.get(name)
        if sound is not None:
            sound.play()
