from manim import *

class RotatingSquare(Scene):
    def construct(self):
        # Title
        title = Text("Rotating Red Square", font_size=36)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Square
        square = Square(side_length=2, color=RED)
        self.play(Create(square))

        # Animation
        self.play(Rotate(square, angle=2*PI, about_point=square.get_center(), run_time=5))

        self.wait(1)
        self.play(FadeOut(square), FadeOut(title))
        self.wait(1)