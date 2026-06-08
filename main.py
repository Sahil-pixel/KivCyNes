import os
import numpy as np

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.graphics import Rectangle
from kivy.graphics.texture import Texture

from cynes.emulator import NES




# INPUT CONSTANTS


NES_INPUT_RIGHT = 0x01
NES_INPUT_LEFT = 0x02
NES_INPUT_DOWN = 0x04
NES_INPUT_UP = 0x08
NES_INPUT_START = 0x10
NES_INPUT_SELECT = 0x20
NES_INPUT_B = 0x40
NES_INPUT_A = 0x80


ROM_PATH = os.path.abspath("Super Mario Bros. (Japan, USA).nes")




class NESWidget(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        #  NES CORE 
        self.nes = NES(ROM_PATH)
        self.keys = 0

        frame = self.nes.step()
        h, w, _ = frame.shape

        self.texture = Texture.create(size=(w, h), colorfmt="rgb")

        with self.canvas:
            self.rect = Rectangle(texture=self.texture, pos=self.pos, size=self.size)

        self.bind(pos=self.update_layout, size=self.update_layout)

        self.update_texture(frame)

        
        self.buttons = []

        
        self.build_buttons()
        Window.bind(size=self.layout_buttons)

        Clock.schedule_interval(self.update, 1 / 60)

    

    def update_layout(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


    def set_key(self, key, pressed):
        if pressed:
            self.keys |= key
        else:
            self.keys &= ~key

    def sync_controller(self):
        self.nes.controller = self.keys

   #rendering 

    def update_texture(self, frame):
        frame = np.flipud(frame)

        self.texture.blit_buffer(
            frame.tobytes(),
            colorfmt="rgb",
            bufferfmt="ubyte"
        )

        self.rect.texture = self.texture



    def update(self, dt):
        self.sync_controller()
        frame = self.nes.step()
        if frame is not None:
            self.update_texture(frame)


    def make_btn(self, text, key):
        btn = Button(
            text=text,
            size_hint=(None, None),
            size=(dp(70), dp(70)),
            background_color=(1, 1, 1, 0.2)
        )

        btn.bind(on_press=lambda *_: self.set_key(key, True))
        btn.bind(on_release=lambda *_: self.set_key(key, False))

        self.add_widget(btn)
        self.buttons.append((btn, text))



    def layout_buttons(self, *args):

        w = Window.width
        h = Window.height

        left_x = dp(30)
        base_y = h * 0.25

        for btn, name in self.buttons:

            if name == "<":
                btn.pos = (left_x, base_y + dp(70))

            elif name == ">":
                btn.pos = (left_x + dp(140), base_y + dp(70))

            elif name == "U":
                btn.pos = (left_x + dp(70), base_y + dp(140))

            elif name == "D":
                btn.pos = (left_x + dp(70), base_y)

            elif name == "A":
                btn.pos = (w - dp(100), base_y + dp(70))

            elif name == "B":
                btn.pos = (w - dp(200), base_y + dp(70))

            elif name == "START":
                btn.pos = (w / 2 + dp(60), dp(40))

            elif name == "SELECT":
                btn.pos = (w / 2 - dp(160), dp(40))

 

    def build_buttons(self):

        self.buttons = []

        self.make_btn("<", NES_INPUT_LEFT)
        self.make_btn(">", NES_INPUT_RIGHT)
        self.make_btn("U", NES_INPUT_UP)
        self.make_btn("D", NES_INPUT_DOWN)

        self.make_btn("A", NES_INPUT_A)
        self.make_btn("B", NES_INPUT_B)

        self.make_btn("START", NES_INPUT_START)
        self.make_btn("SELECT", NES_INPUT_SELECT)

        self.layout_buttons()




class NESApp(App):

    def build(self):
        Window.clearcolor = (0, 0, 0, 1)
        return NESWidget()


if __name__ == "__main__":
    NESApp().run()