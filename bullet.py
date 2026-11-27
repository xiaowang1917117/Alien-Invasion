from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Bullet(pygame.sprite.Sprite):
    """管理游戏《外星人入侵》中飞船所发射的子弹的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化子弹的属性"""
        super().__init__()
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.color = self.settings.bullet_color
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)
        self.rect.midbottom = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self) -> None:
        """向上移动子弹"""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw(self) -> None:
        """在屏幕上绘制子弹"""
        self.screen.fill(self.color, self.rect)