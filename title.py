from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from pathlib import Path
    from alien_invasion import AlienInvasion

class Title:
    """为游戏《外星人入侵》显示标题的类"""

    def __init__(self, ai_game: "AlienInvasion", img_file: "str | Path") -> None:
        """初始化标题的属性"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.image = pygame.image.load(img_file).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = self.screen_rect.center

    def set_centery(self, y_pos: float) -> None:
        """重新设置标题的中央 y 值"""
        self.rect.centery = y_pos

    def draw(self) -> None:
        """在屏幕上绘制标题"""
        self.screen.blit(self.image, self.rect)