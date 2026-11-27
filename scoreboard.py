from typing import TYPE_CHECKING

import pygame

from ship import Ship

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Scoreboard:
    """为游戏《外星人入侵》显示得分等信息的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化得分等信息的属性"""
        self.ai_game = ai_game
        self.base_dir = ai_game.base_dir
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.stats = ai_game.stats
        self.text_color = (232, 251, 255)
        self.font = pygame.font.Font(self.base_dir / "fonts/slkscr.ttf", 34)
        self.prep_images()

    def prep_images(self) -> None:
        """渲染所有图像"""
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self) -> None:
        """将得分渲染为图像"""
        rounded_score = round(self.stats.score, -1)
        score_str = f"{rounded_score:,}"
        self.score_image = self.font.render(score_str, True, self.text_color)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 13
        self.score_rect.top = 13

    def prep_high_score(self) -> None:
        """将最高分渲染为图像"""
        rounded_high_score = round(self.stats.high_score, -1)
        high_score_str = f"Hi-Score: {rounded_high_score:,}"
        self.high_score_image = self.font.render(high_score_str, True, self.text_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.left = 13
        self.high_score_rect.top = self.score_rect.top

    def prep_level(self) -> None:
        """将等级渲染为图像"""
        level_str = f"level {self.stats.level}"
        self.level_image = self.font.render(level_str, True, self.text_color)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right
        self.level_rect.top = self.score_rect.bottom

    def prep_ships(self) -> None:
        """将余下的飞船数渲染为图像"""
        self.ships = pygame.sprite.Group()
        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)
            ship.image = pygame.image.load(self.base_dir / "images/ship_smaller.png").convert_alpha()
            ship.rect = ship.image.get_rect()
            ship.rect.x = self.high_score_rect.left + ship_number * (ship.rect.width + 5)
            ship.rect.y = self.high_score_rect.bottom + 5
            self.ships.add(ship)

    def check_high_score(self) -> None:
        """在新的最高分诞生时重新渲染"""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def show_score(self) -> None:
        """在屏幕上绘制得分、历史最高分、等级和余下的飞船数"""
        if self.ai_game.game_active:
            self.screen.blit(self.score_image, self.score_rect)
            self.screen.blit(self.level_image, self.level_rect)
            self.ships.draw(self.screen)
        self.screen.blit(self.high_score_image, self.high_score_rect)