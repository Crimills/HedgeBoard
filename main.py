from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.label import Label

from config import (
    APP_NAME,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BACKGROUND_COLOR
)

from screens.lockScreen import LockScreen
from screens.home import HomeScreen

class HedgeBoardApp(App):

    def build(self):

        Window.size = (SCREEN_WIDTH, SCREEN_HEIGHT)
        Window.clearcolor = BACKGROUND_COLOR

        self.title = APP_NAME

        # Central screen manager
        self.manager = ScreenManager(
            transition=FadeTransition(duration=0.5)
        )

        # Temporary home screen for testing
        home_screen = Screen(name="home")
        home_screen.add_widget(HomeScreen())

        self.manager.add_widget(home_screen)

        # Navigation callback
        def show_home():
            self.manager.current = "home"

        # Lock screen
        lock = LockScreen(
            name="lock",
            on_unlock=show_home
        )

        self.manager.add_widget(lock)

        # Start on lock screen
        self.manager.current = "lock"

        return self.manager


if __name__ == "__main__":
    HedgeBoardApp().run()
