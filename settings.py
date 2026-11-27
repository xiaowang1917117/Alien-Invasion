import sys
from pathlib import Path
import json

class Settings:
    """存储游戏《外星人入侵》中所有设置的类"""

    def __init__(self) -> None:
        """初始化游戏的所有设置"""
        self.bg_color = (10, 14, 35)
        self.bullet_width = 3
        self.bullet_height = 16
        self.bullet_color = (255, 20, 40)
        self.bullets_allowed = 3
        self.score_scale = 1.5
        if getattr(sys, "frozen", False):
            self.settings_file = Path(sys.executable).resolve().parent / "data/settings.json"
        else:
            self.settings_file = Path(__file__).resolve().parent / "data/settings.json"
        with open(self.settings_file, encoding="utf-8") as f:
            self.settings = json.load(f)
        self._init_static_settings()
        self.reset_dynamic_settings()

    def _init_static_settings(self) -> None:
        """初始化所有从 data/settings.json 中读取的静态设置"""
        self.screen_width = self.settings["screen_width"]
        self.screen_height = self.settings["screen_height"]
        self.full_screen = self.settings["full_screen"]
        self.fps = self.settings["fps"]
        self.music_on = self.settings["music_on"]
        self.music_volume = round(self.settings["music_volume"] / 100, 2)
        self.sound_on = self.settings["sound_on"]
        self.sound_volume = round(self.settings["sound_volume"] / 100, 2)
        if self.settings["difficulty"] == "easy":
            self.difficulty_level = 1
        elif self.settings["difficulty"] == "medium":
            self.difficulty_level = 2
        elif self.settings["difficulty"] == "hard":
            self.difficulty_level = 3

    def reset_dynamic_settings(self) -> None:
        """根据难度重新设置所有会随游戏进行而变化的动态设置"""
        if self.difficulty_level == 1:
            self.ship_speed = 2.0
            self.ship_limit = 5
            self.bullet_speed = 3.0
            self.super_bullet = True
            self.alien_speed = 1.0
            self.fleet_drop_speed = 10
            self.alien_points = 25
            self.speedup_scale = 1.05
        elif self.difficulty_level == 2:
            self.ship_speed = 1.5
            self.ship_limit = 3
            self.bullet_speed = 2.5
            self.super_bullet = False
            self.alien_speed = 1.0
            self.fleet_drop_speed = 10
            self.alien_points = 50
            self.speedup_scale = 1.1
        elif self.difficulty_level == 3:
            self.ship_speed = 1.5
            self.ship_limit = 2
            self.bullet_speed = 2.5
            self.super_bullet = False
            self.alien_speed = 1.5
            self.fleet_drop_speed = 15
            self.alien_points = 75
            self.speedup_scale = 1.15
        self.fleet_direction = 1

    def increase_speed(self) -> None:
        """提高所有速度以及每个外星人的分数"""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)

    def save_static_settings(self) -> None:
        """保存可能发生改变的静态设置，并写入 data/settings.json """
        self.settings["full_screen"] = self.full_screen
        self.settings["music_on"] = self.music_on
        self.settings["sound_on"] = self.sound_on
        if self.difficulty_level == 1:
            self.settings["difficulty"] = "easy"
        elif self.difficulty_level == 2:
            self.settings["difficulty"] = "medium"
        elif self.difficulty_level == 3:
            self.settings["difficulty"] = "hard"
        with open(self.settings_file, "w", encoding="utf-8") as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=4)