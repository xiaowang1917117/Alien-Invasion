from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameInfo:
    """为游戏《外星人入侵》显示版本等信息的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化版本等信息的属性"""
        self.game_version = "1.0"
        self.game_creator = "Xiaowang-1917-"
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.text_color = (232, 251, 255)
        self.font_file = ai_game.base_dir / "fonts/slkscr.ttf"
        self.font = pygame.font.Font(self.font_file, 25)
        self._prep_image(f"v{self.game_version}  Made By {self.game_creator}")

    def _prep_image(self, msg: str) -> None:
        """将 msg 渲染为图像"""
        self.msg_image = self.font.render(msg, True, self.text_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.left = 13
        self.msg_image_rect.bottom = self.screen_rect.bottom - 13

    def draw(self) -> None:
        """在屏幕上绘制版本和作者"""
        self.screen.blit(self.msg_image, self.msg_image_rect)