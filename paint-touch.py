from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
class PaintWidget(Widget):
    def on_touch_down(self, touch):
        with self.canvas:
            Color(0, 0, 1, 1)  # اللون أحمر
            touch.ud['line'] = Line(points=(touch.x, touch.y), width=1)

    def on_touch_move(self, touch):
        touch.ud['line'].points += [touch.x, touch.y]


class PaintApp(App):

    def build(self):
        parent = BoxLayout(orientation='vertical')

        self.painter = PaintWidget()

        clear_btn = Button(text='Clear Screen', size_hint=(1, 0.1))
        clear_btn.bind(on_release=self.clear_canvas)

        parent.add_widget(self.painter)
        parent.add_widget(clear_btn)

        return parent

    def clear_canvas(self, obj):
        self.painter.canvas.clear()


if __name__ == '__main__':
    PaintApp().run()