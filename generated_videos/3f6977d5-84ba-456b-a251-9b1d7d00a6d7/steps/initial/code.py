from manim import *

class GrowingCircle(Scene):
    def construct(self):
        # Title
        title = Text("Growing Circle Animation", font_size=36)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Circle
        circle = Circle(radius=0.5, color=BLUE, fill_opacity=0.5)
        circle.move_to(ORIGIN)
        self.add(circle)

        # Animation: Grow the circle
        self.play(circle.animate.become(Circle(radius=3, color=BLUE, fill_opacity=0.5).move_to(ORIGIN)), run_time=3)
        self.wait(1)

        # Fade out
        self.play(FadeOut(circle, title))
        self.wait(1)