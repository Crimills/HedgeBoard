from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label


class HomeScreen(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"

        self.add_widget(
            Label(
                text="HedgeBoard",
                font_size=36,
                color=(1, 1, 1, 1)
            )
        )

        self.add_widget(
            Label(
                text="Touchscreen Dashboard Simulation",
                font_size=18,
                color=(0.7, 0.7, 0.7, 1)
            )
        )
