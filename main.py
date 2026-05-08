from kivy.lang import Builder
from kivy.clock import Clock
from kivy.app import App
from datetime import datetime
from android_api import AndroidAPI

class MainApp(App):
    def build(self):
        self.api = AndroidAPI()
        return Builder.load_file("ui.kv")

    def on_start(self):
        Clock.schedule_interval(self.update_status, 1)

    def update_status(self, dt):
        now = datetime.now()
        self.root.ids.time_label.text = now.strftime("%H:%M:%S")
        self.root.ids.date_label.text = now.strftime("%Y-%m-%d")

        battery = self.api.get_battery_level()
        signal = self.api.get_signal_strength()

        self.root.ids.battery_label.text = f"Battery: {battery}%"
        self.root.ids.signal_label.text = f"Signal: {signal} dBm"

MainApp().run()
