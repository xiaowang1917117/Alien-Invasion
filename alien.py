from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Alien(pygame.sprite.Sprite):
    """管理游戏《外星人入侵》中外星人的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化外星人的属性"""
        super().__init__()
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.img_file = ai_game.base_dir / "images/alien.png"
        self.image = pygame.image.load(self.img_file).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def check_edges(self) -> bool:
        """检查外星人是否位于屏幕的左右边缘"""
        return (self.rect.right >= self.screen_rect.right) or (self.rect.left <= 0)

    def update(self) -> None:
        """向左或向右移动外星人"""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x