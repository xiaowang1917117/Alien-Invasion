from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class DifficultyOption:
    """为游戏《外星人入侵》显示难度选项的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化难度选项的属性"""
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.width, self.height = 120, 30
        self.text_color = (232, 251, 255)
        self.easy_color = (0, 180, 42)
        self.medium_color = (0, 82, 217)
        self.hard_color = (255, 20, 40)
        self.font_file = ai_game.base_dir / "fonts/slkscr.ttf"
        self.font = pygame.font.Font(self.font_file, 25)
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.right = self.screen_rect.right - 15
        self.rect.bottom = self.screen_rect.bottom - 15
        self._prep_images()

    def _prep_images(self) -> None:
        """渲染所有图像"""
        self.msg_images = [
            self.font.render("Easy", True, self.text_color),
            self.font.render("Medium", True, self.text_color),
            self.font.render("Hard", True, self.text_color),
        ]
        self.msg_image_rects = [image.get_rect() for image in self.msg_images]
        for rect in self.msg_image_rects:
            rect.center = self.rect.center

    def show_difficulty(self) -> None:
        """在屏幕上绘制难度选项"""
        if self.settings.difficulty_level == 1:
            self.screen.fill(self.easy_color, self.rect)
        elif self.settings.difficulty_level == 2:
            self.screen.fill(self.medium_color, self.rect)
        elif self.settings.difficulty_level == 3:
            self.screen.fill(self.hard_color, self.rect)
        self.screen.blit(
            self.msg_images[self.settings.difficulty_level - 1],
            self.msg_image_rects[self.settings.difficulty_level - 1],
        )