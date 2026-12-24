"""Главное окно игры и основной игровой экран (View)."""

import arcade

from src import config
from src.entities.player import Player
from src.world.level_loader import LevelData, LevelLoader


class GameView(arcade.View):
    """Основной игровой экран с базовым циклом обновления и отрисовки."""

    def __init__(self) -> None:
        """Инициализирует состояние игрового экрана."""
        super().__init__()
        self.background_color = config.BACKGROUND_COLOR
        self.camera: arcade.Camera2D | None = None
        self.level_loader: LevelLoader = LevelLoader()
        self.level_data: LevelData | None = None
        self.scene: arcade.Scene = arcade.Scene()
        self.player: Player | None = None

    def setup(self) -> None:
        """Настраивает камеру, загружает уровень и создаёт игрока."""
        self.camera = arcade.Camera2D()
        self.level_data = self.level_loader.load_level()
        self.scene = self.level_data.scene

        if config.LAYER_ENEMIES not in self.scene:
            self.scene.add_sprite_list(config.LAYER_ENEMIES)
        if config.LAYER_PLAYER not in self.scene:
            self.scene.add_sprite_list(config.LAYER_PLAYER)

        default_spawn = (config.SCREEN_WIDTH / 2, config.SCREEN_HEIGHT / 2)
        spawn_x, spawn_y = self.level_data.get_player_spawn(default=default_spawn)

        self.player = Player(center_x=spawn_x, center_y=spawn_y)
        self.scene.add_sprite(config.LAYER_PLAYER, self.player)

    def on_draw(self) -> None:
        """Очищает экран и отрисовывает игровую сцену через камеру."""
        self.clear()
        if self.camera is not None:
            self.camera.use()
        self.scene.draw()

    def on_update(self, delta_time: float) -> None:
        """Обновляет все спрайты сцены и позицию камеры."""
        self.scene.update(delta_time)

        # Камера следует за игроком при загруженной карте; на пустом фоне
        # остаётся неподвижной, чтобы движение квадрата по окну было заметно.
        if (
            self.level_data is not None
            and self.level_data.tilemap is not None
            and self.player is not None
            and self.camera is not None
        ):
            self.camera.position = self.player.position

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Передаёт нажатие клавиш игроку."""
        if self.player is not None:
            self.player.on_key_press(key)

    def on_key_release(self, key: int, modifiers: int) -> None:
        """Передаёт отпускание клавиш игроку."""
        if self.player is not None:
            self.player.on_key_release(key)


class GameWindow(arcade.Window):
    """Главное окно приложения Silent Slayer."""

    def __init__(self) -> None:
        """Создаёт окно с размерами и заголовком из конфигурации."""
        super().__init__(
            width=config.SCREEN_WIDTH,
            height=config.SCREEN_HEIGHT,
            title=config.SCREEN_TITLE,
        )

    def setup(self) -> None:
        """Создаёт и показывает основной игровой экран."""
        game_view = GameView()
        game_view.setup()
        self.show_view(game_view)
