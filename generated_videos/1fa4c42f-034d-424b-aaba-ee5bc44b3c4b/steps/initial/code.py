from manim import *

class CircleAnimation(Scene):
    def construct(self):
        # Title
        title = Text("A Simple Circle Animation", font_size=36)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        # Create a circle
        circle = Circle(radius=2, color=BLUE)
        circle.shift(DOWN)

        # Animation 1: Draw the circle
        self.play(Create(circle))
        self.wait(1)

        # Animation 2: Change the color
        self.play(circle.animate.set_fill(color=BLUE, opacity=0.5))
        self.wait(1)

        # Animation 3: Move the circle
        self.play(circle.animate.shift(UP*2))
        self.wait(1)

        # Animation 4: Scale the circle
        self.play(circle.animate.scale(0.5))
        self.wait(1)

        # Animation 5: Rotate the circle
        self.play(Rotate(circle, angle=PI))
        self.wait(1)

        # Fade out everything
        self.play(FadeOut(circle, title))
        self.wait(1)