from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Button:
    """为游戏《外星人入侵》显示按钮的类"""

    def __init__(self, ai_game: "AlienInvasion", msg: str) -> None:
        """初始化按钮的属性"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.width, self.height = 210, 70
        self.button_color = (0, 82, 217)
        self.border_color = (217, 217, 217)
        self.text_color = (232, 251, 255)
        self.font_file = ai_game.base_dir / "fonts/slkscr.ttf"
        self.font = pygame.font.Font(self.font_file, 50)
        self.button_rect = pygame.Rect(0, 0, self.width - 10, self.height - 10)
        self.button_rect.center = self.screen_rect.center
        self.border_rect = pygame.Rect(0, 0, self.width, self.height)
        self.border_rect.center = self.screen_rect.center
        self._prep_image(msg)

    def _prep_image(self, msg: str) -> None:
        """将 msg 渲染为图像"""
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.button_rect.center

    def set_centery(self, y_pos: float) -> None:
        """重新设置按钮的中央 y 值"""
        self.border_rect.centery = y_pos
        self.button_rect.centery = y_pos
        self.msg_image_rect.centery = y_pos

    def draw(self) -> None:
        """在屏幕上绘制按钮"""
        self.screen.fill(self.border_color, self.border_rect)
        self.screen.fill(self.button_color, self.button_rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)