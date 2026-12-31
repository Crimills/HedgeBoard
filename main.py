from kivy.app import App
from kivy.core.window import Window

from config import (
    APP_NAME,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BACKGROUND_COLOR,
    FULLSCREEN
)

from screens.home import HomeScreen


class HedgeBoardApp(App):

    def build(self):

        # Set simulated touchscreen dimensions
        Window.size = (SCREEN_WIDTH, SCREEN_HEIGHT)

        # Set window background
        Window.clearcolor = BACKGROUND_COLOR

        # Set window title
        self.title = APP_NAME

        # Start in windowed mode during development
        Window.fullscreen = FULLSCREEN

        # Load home screen
        return HomeScreen()


if __name__ == "__main__":
    HedgeBoardApp().run()

