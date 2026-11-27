from typing import TYPE_CHECKING
import sys
from pathlib import Path
import json

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class GameStats:
    """跟踪游戏《外星人入侵》的统计信息的类"""

    def __init__(self, ai_game: "AlienInvasion") -> None:
        """初始化游戏的所有统计信息"""
        self.ai_game = ai_game
        self.settings = ai_game.settings
        self.reset_stats()
        if getattr(sys, "frozen", False):
            self.high_scores_file = Path(sys.executable).resolve().parent / "data/high_scores.json"
        else:
            self.high_scores_file = ai_game.base_dir / "data/high_scores.json"
        with open(self.high_scores_file, encoding="utf-8") as f:
            self.high_scores = json.load(f)
        self.reset_high_score()

    def reset_stats(self) -> None:
        """重新设置所有会随游戏进行而变化的统计信息"""
        self.ships_left = self.settings.ship_limit
        self.game_time = 0.0
        self.level = 1
        self.score = 0

    def reset_high_score(self) -> None:
        """根据难度重新设置历史最高分"""
        if self.settings.difficulty_level == 1:
            self.high_score = self.high_scores["easy_high_score"]
        elif self.settings.difficulty_level == 2:
            self.high_score = self.high_scores["medium_high_score"]
        elif self.settings.difficulty_level == 3:
            self.high_score = self.high_scores["hard_high_score"]

    def save_high_scores(self) -> None:
        """保存可能发生改变的历史最高分，在退出游戏时则保存并写入 data/high_scores.json """
        if self.settings.difficulty_level == 1:
            self.high_scores["easy_high_score"] = self.high_score
        elif self.settings.difficulty_level == 2:
            self.high_scores["medium_high_score"] = self.high_score
        elif self.settings.difficulty_level == 3:
            self.high_scores["hard_high_score"] = self.high_score
        if not self.ai_game.running:
            with open(self.high_scores_file, "w", encoding="utf-8") as f:
                json.dump(self.high_scores, f, ensure_ascii=False, indent=4)