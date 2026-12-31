
from kivy.uix.screenmanager import Screen

from screens.lockScreenLayout import LockLayout
from controllers.lockScreenController import LockController


class LockScreen(Screen):

    def __init__(self, on_unlock, **kwargs):
        super().__init__(**kwargs)

        # Initialize controller
        self.controller = LockController(
            on_unlock=on_unlock
        )

        # Initialize visual layout
        self.layout = LockLayout(
            on_tap=self.controller.unlock
        )

        self.add_widget(self.layout)

    def on_leave(self, *args):
        # Stop unnecessary clock updates after leaving
        self.layout.stop_clock()
