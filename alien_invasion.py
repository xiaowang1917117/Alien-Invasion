from pathlib import Path
import sys

import pygame

from settings import Settings
from game_stats import GameStats
from ship import Ship
from bullet import Bullet
from alien import Alien
from scoreboard import Scoreboard
from button import Button
from title import Title
from difficulty_option import DifficultyOption
from game_info import GameInfo

class AlienInvasion:
    """管理游戏《外星人入侵》的资源和行为的类"""

    def __init__(self) -> None:
        """初始化游戏，创建游戏的所有资源"""
        self.base_dir = Path(__file__).resolve().parent
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height),
            pygame.RESIZABLE | pygame.SCALED,
        )
        pygame.display.set_caption("Alien Invasion")
        pygame.display.set_icon(pygame.image.load(self.base_dir / "images/ship.png").convert_alpha())
        if self.settings.full_screen:
            try:
                pygame.display.toggle_fullscreen()
            except pygame.error:
                self.settings.full_screen = False
        self.running = True
        self.stats = GameStats(self)
        self._init_game_objects()
        self._init_game_values()
        if pygame.mixer.get_init():
            self._init_game_sounds()
        else:
            self.settings.music_on = False
            self.settings.sound_on = False
        self.game_active = False

    def _init_game_objects(self) -> None:
        """初始化游戏的所有元素"""
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.sb = Scoreboard(self)
        self.play_button = Button(self, "Play")
        self.play_button.set_centery(0.67 * self.screen.height)
        self.quit_button = Button(self, "Quit")
        self.quit_button.set_centery(0.84 * self.screen.height)
        self.difficulty_option = DifficultyOption(self)
        self.creator_info = GameInfo(self)
        imgs_dir = self.base_dir / "images"
        self.game_title = Title(self, imgs_dir / "alien_invasion.png")
        self.game_title.set_centery(0.3 * self.screen.height)
        self.pau_title = Title(self, imgs_dir / "paused.png")
        self.exc_title = Title(self, imgs_dir / "excellent.png")
        self.go_title = Title(self, imgs_dir / "game_over.png")

    def _init_game_values(self) -> None:
        """初始化所有会随游戏进行而变化的值"""
        self.last_time = 0.0
        self.wait_start = 0.0
        self.wait_time = 0.0
        self.paused = False
        self.waiting = False
        self.aliens_all_cleared = False
        self.ship_crashed = False
        self.game_over = False

    def _init_game_sounds(self) -> None:
        """初始化游戏的所有音效"""
        sounds_dir = self.base_dir / "sounds"
        self.sounds = {
            "alien_explosion": pygame.mixer.Sound(sounds_dir / "alien_explosion.wav"),
            "aliens_all_clear": pygame.mixer.Sound(sounds_dir / "aliens_all_clear.wav"),
            "aliens_appear": pygame.mixer.Sound(sounds_dir / "aliens_appear.wav"),
            "game_over": pygame.mixer.Sound(sounds_dir / "game_over.wav"),
            "ship_crash": pygame.mixer.Sound(sounds_dir / "ship_crash.wav"),
            "ship_laser_shoot": pygame.mixer.Sound(sounds_dir / "ship_laser_shoot.wav"),
            "ship_launch": pygame.mixer.Sound(sounds_dir / "ship_launch.wav"),
        }

    def run_game(self) -> None:
        """开始游戏的主循环"""
        while self.running:
            self._check_events()
            if self.game_active:
                now = pygame.time.get_ticks()
                dt = (now - self.last_time) / 1000
                self.last_time = now
                if not self.paused:
                    self.stats.game_time += dt
                    if not self.waiting:
                        self.ship.update()
                        self._update_bullets()
                        self._update_aliens()
                    elif (self.stats.game_time - self.wait_start) > self.wait_time:
                        self.waiting = False
                        if self.aliens_all_cleared:
                            self._start_new_level()
                        elif self.ship_crashed:
                            self._new_ship()
                        elif self.game_over:
                            self._end_game()
            self._update_screen()
            self.clock.tick(self.settings.fps)
        pygame.quit()
        sys.exit()

    def _check_events(self) -> None:
        """响应运行中的所有按键和鼠标等事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._quit_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.game_active:
                    if not self.paused and not self.waiting:
                        self._fire_bullet()
                else:
                    mouse_pos = pygame.mouse.get_pos()
                    self._check_button(mouse_pos)
            elif (event.type == pygame.WINDOWFOCUSLOST or event.type == pygame.WINDOWLEAVE) and self.game_active:
                self._pause()
            elif (event.type == pygame.WINDOWFOCUSGAINED or event.type == pygame.WINDOWENTER) and self.game_active:
                self._unpause()

    def _quit_game(self) -> None:
        """退出游戏"""
        self.running = False
        self.settings.save_static_settings()
        self.stats.save_high_scores()

    def _check_keydown_events(self, event: pygame.event.Event) -> None:
        """响应按键按下"""
        if event.key == pygame.K_q:
            self._quit_game()
        elif event.key == pygame.K_p:
            if self.game_active:
                if self.settings.music_on:
                    pygame.mixer.music.stop()
                if self.settings.sound_on:
                    pygame.mixer.stop()
                self._end_game()
            else:
                self._start_game()
        elif event.key == pygame.K_1 and not self.game_active:
            self._reset_difficulty_level(1)
        elif event.key == pygame.K_2 and not self.game_active:
            self._reset_difficulty_level(2)
        elif event.key == pygame.K_3 and not self.game_active:
            self._reset_difficulty_level(3)
        elif event.key == pygame.K_b and pygame.mixer.get_init() and self.game_active and not self.paused and not self.game_over:
            if pygame.mixer.music.get_busy():
                self.settings.music_on = False
                pygame.mixer.music.stop()
            else:
                self.settings.music_on = True
                self._play_music("in_space", self.settings.music_volume)
        elif event.key == pygame.K_n and pygame.mixer.get_init() and self.game_active and not self.paused and not self.game_over:
            if self.settings.sound_on:
                pygame.mixer.stop()
            self.settings.sound_on = not self.settings.sound_on
        elif event.key == pygame.K_m:
            try:
                pygame.display.toggle_fullscreen()
                self.settings.full_screen = not self.settings.full_screen
            except pygame.error:
                pass
        elif event.key == pygame.K_ESCAPE and self.game_active:
            if self.paused:
                self._unpause()
            else:
                self._pause()
        elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE and self.game_active:
            if not self.paused and not self.waiting:
                self._fire_bullet()

    def _end_game(self) -> None:
        """结束一局游戏"""
        self.game_active = False
        pygame.mouse.set_visible(True)

    def _start_game(self) -> None:
        """开始新一局游戏"""
        self.settings.reset_dynamic_settings()
        self.stats.reset_stats()
        self.sb.prep_images()
        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()
        self._init_game_values()
        self.last_time = pygame.time.get_ticks()
        self.game_active = True
        pygame.mouse.set_visible(False)
        self._play_music("in_space", self.settings.music_volume)
        self._play_sound("ship_launch", self.settings.sound_volume)

    def _create_fleet(self) -> None:
        """创建一个外星舰队"""
        self._play_sound("aliens_appear", self.settings.sound_volume)
        alien_width, alien_height = Alien(self).rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (0.5 * self.screen.height):
            while current_x < (self.screen.width - alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height
        self.settings.fleet_direction = 1

    def _create_alien(self, x_pos: int, y_pos: int) -> None:
        """创建一个外星人，并将其加入编组"""
        new_alien = Alien(self)
        new_alien.x = x_pos
        new_alien.rect.x = x_pos
        new_alien.rect.y = y_pos
        self.aliens.add(new_alien)

    def _play_music(self, music_name: str, volume: float) -> None:
        """播放指定音乐"""
        if self.settings.music_on:
            music_file = self.base_dir / f"music/{music_name}.ogg"
            pygame.mixer.music.load(music_file)
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1)

    def _play_sound(self, sound_name: str, volume: float) -> None:
        """播放指定音效"""
        if self.settings.sound_on:
            sound = self.sounds[sound_name]
            sound.set_volume(volume)
            sound.play()

    def _reset_difficulty_level(self, level: int | None = None) -> None:
        """重新设置游戏的难度等级"""
        self.stats.save_high_scores()
        if level:
            self.settings.difficulty_level = level
        else:
            if self.settings.difficulty_level == 1:
                self.settings.difficulty_level = 2
            elif self.settings.difficulty_level == 2:
                self.settings.difficulty_level = 3
            elif self.settings.difficulty_level == 3:
                self.settings.difficulty_level = 1
        self.stats.reset_high_score()
        self.sb.prep_high_score()

    def _pause(self) -> None:
        """暂停游戏"""
        self.paused = True
        if self.settings.music_on:
            pygame.mixer.music.pause()
        if self.settings.sound_on:
            pygame.mixer.stop()

    def _unpause(self) -> None:
        """取消暂停"""
        self.paused = False
        if self.settings.music_on:
            pygame.mixer.music.unpause()

    def _fire_bullet(self) -> None:
        """创建一颗子弹，并将其加入编组"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self._play_sound("ship_laser_shoot", self.settings.sound_volume)

    def _check_keyup_events(self, event: pygame.event.Event) -> None:
        """响应按键释放"""
        if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
            self.ship.moving_left = False

    def _check_button(self, mouse_pos: tuple[int, int]) -> None:
        """在鼠标左键点击指定按钮时做出响应"""
        if self.play_button.border_rect.collidepoint(mouse_pos):
            self._start_game()
        elif self.quit_button.border_rect.collidepoint(mouse_pos):
            self._quit_game()
        elif self.difficulty_option.rect.collidepoint(mouse_pos):
            self._reset_difficulty_level()

    def _update_bullets(self) -> None:
        """更新所有子弹"""
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self) -> None:
        """响应子弹和外星人的碰撞"""
        if self.settings.super_bullet:
            collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, False, True)
        else:
            collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                self._play_sound("alien_explosion", self.settings.sound_volume)
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            self._play_sound("aliens_all_clear", self.settings.sound_volume)
            self.aliens_all_cleared = True
            self._wait(1.5)

    def _wait(self, sec: float) -> None:
        """让游戏等待指定秒数"""
        self.waiting = True
        self.wait_start = self.stats.game_time
        self.wait_time = sec

    def _update_aliens(self) -> None:
        """更新所有外星人"""
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _check_fleet_edges(self) -> None:
        """在有外星人到达屏幕的左右边缘时做出响应"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self) -> None:
        """将整个外星舰队向下移动，并改变它们的左右移动方向"""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _ship_hit(self) -> None:
        """响应飞船和外星人的碰撞或外星人对屏幕的下边缘的到达"""
        self._play_sound("ship_crash", self.settings.sound_volume)
        self._wait(3)
        if self.stats.ships_left > 0:
            self.ship_crashed = True
        else:
            if self.settings.music_on:
                pygame.mixer.music.stop()
            self._play_sound("game_over", self.settings.sound_volume)
            self.game_over = True

    def _check_aliens_bottom(self) -> None:
        """在有外星人到达屏幕的下边缘时做出响应"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.screen.height:
                self._ship_hit()
                break

    def _start_new_level(self) -> None:
        """开始下一等级"""
        self.settings.increase_speed()
        self.bullets.empty()
        self._create_fleet()
        self.stats.level += 1
        self.sb.prep_level()
        self.aliens_all_cleared = False

    def _new_ship(self) -> None:
        """换用下一艘飞船，并重新开始本等级"""
        self.stats.ships_left -= 1
        self.sb.prep_ships()
        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()
        self._play_sound("ship_launch", self.settings.sound_volume)
        self.ship_crashed = False

    def _update_screen(self) -> None:
        """更新屏幕上的所有图像，并切换到新屏幕"""
        self.screen.fill(self.settings.bg_color)
        if self.game_active:
            for bullet in self.bullets.sprites():
                bullet.draw()
            self.aliens.draw(self.screen)
            self.ship.blitme()
            if self.paused:
                self.pau_title.draw()
            elif self.waiting:
                if self.aliens_all_cleared:
                    self.exc_title.draw()
                elif self.game_over:
                    self.go_title.draw()
        else:
            self.game_title.draw()
            self.play_button.draw()
            self.quit_button.draw()
            self.difficulty_option.show_difficulty()
            self.creator_info.draw()
        self.sb.show_score()
        pygame.display.flip()

if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()