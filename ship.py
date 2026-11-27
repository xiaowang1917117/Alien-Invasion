from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Ship(pygame.sprite.Sprite):
    """管理游戏《外星人入侵》中飞船的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化飞船的属性"""
        super().__init__()
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.img_file = ai_game.base_dir / "images/ship.png"
        self.image = pygame.image.load(self.img_file).convert_alpha()
        self.rect = self.image.get_rect()
        self.center_ship()
        self.moving_right = False
        self.moving_left = False

    def center_ship(self) -> None:
        """将飞船放在屏幕底部的中央"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self) -> None:
        """根据移动标志向左或向右移动飞船"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self) -> None:
        """在屏幕上绘制飞船"""
        self.screen.blit(self.image, self.rect)