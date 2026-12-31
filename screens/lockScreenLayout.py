from datetime import datetime

from kivy.clock import Clock as KivyClock
from kivy.metrics import dp, sp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle


class LockLayout(FloatLayout):

    def __init__(self, on_tap=None, **kwargs):
        super().__init__(**kwargs)

        self.on_tap = on_tap

        # Background
        with self.canvas.before:
            Color(0.025, 0.03, 0.045, 1)
            self.background = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.bind(
            pos=self.update_background,
            size=self.update_background
        )

        # Central clock and date container
        self.clock_container = BoxLayout(
            orientation="vertical",
            size_hint=(None, None),
            size=(dp(500), dp(180)),
            spacing=dp(8),
            pos_hint={"center_x": 0.5, "center_y": 0.53}
        )

        # Clock
        self.clock_label = Label(
            text="00:00",
            font_size=sp(76),
            color=(0.94, 0.95, 0.97, 1),
            bold=False,
            halign="center",
            valign="middle"
        )

        # Date
        self.date_label = Label(
            text="Loading date...",
            font_size=sp(19),
            color=(0.55, 0.58, 0.64, 1),
            halign="center",
            valign="middle"
        )

        self.clock_container.add_widget(self.clock_label)
        self.clock_container.add_widget(self.date_label)

        self.add_widget(self.clock_container)

        # Tap prompt
        self.prompt_label = Label(
            text="TAP ANYWHERE TO CONTINUE",
            font_size=sp(11),
            color=(0.42, 0.45, 0.51, 1),
            size_hint=(None, None),
            size=(dp(300), dp(35)),
            pos_hint={"center_x": 0.5, "y": 0.07}
        )

        self.add_widget(self.prompt_label)

        # Start clock updates
        self.update_time()
        self.clock_event = KivyClock.schedule_interval(
            self.update_time, 1
        )

    def update_background(self, *args):
        self.background.pos = self.pos
        self.background.size = self.size

    def update_time(self, *args):
        now = datetime.now()

        self.clock_label.text = now.strftime("%H:%M")

        self.date_label.text = now.strftime(
            "%A, %B %d"
        ).replace(" 0", " ")

    def on_touch_down(self, touch):
        # Any tap inside the lock screen opens the dashboard
        if self.collide_point(*touch.pos):
            if self.on_tap:
                self.on_tap()

            return True

        return super().on_touch_down(touch)

    def stop_clock(self):
        if self.clock_event:
            self.clock_event.cancel()
            self.clock_event = None
