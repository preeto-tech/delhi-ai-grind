from manim import *

class IntroScene(Scene):
    def construct(self):
        # Title
        title = Text("Hello Manim", font_size=48)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Circle
        circle = Circle(radius=2, color=BLUE, fill_opacity=0.5)
        self.play(Create(circle))

        self.wait(2)
        self.play(FadeOut(title, circle))
        self.wait(1)