from manim import *

class RotatingSquare(Scene):
    def construct(self):
        # Background Gradient
        background = Rectangle(width=config.frame_width, height=config.frame_height, fill_color=BLACK, fill_opacity=1)
        background.set_gradient(GRAY, DARK_GRAY)
        self.add(background)

        # Title
        title = Text("Rotating Red Square", font_size=36, font="Roboto", color=LIGHT_GRAY)
        title.to_edge(UP, buff=0.5)
        self.play(FadeIn(title))

        # Square
        square = Square(side_length=2, color=RED, fill_color=DARK_RED, fill_opacity=0.8, stroke_width=3, corner_radius=0.2)

        self.play(Create(square))

        # Rotation Animation with Pulse and Trails
        def create_trail(square, n=5):
            trails = []
            for i in range(1, n + 1):
                trail_square = Square(side_length=2, color=RED, fill_color=DARK_RED, fill_opacity=0.8, stroke_width=3, corner_radius=0.2)
                trail_square.move_to(square.get_center())
                trail_square.scale(1 - i * 0.1)  # Scale down each trail
                trail_square.set_opacity(1 - i / n)  # Fade out each trail
                trails.append(trail_square)
            return trails

        trails = create_trail(square)
        self.add(*trails)

        self.play(
            Rotate(square, angle=2*PI, about_point=square.get_center(), run_time=5),
            UpdateFromFunc(square, lambda mob: mob.scale(1 + 0.05*np.sin(mob.get_angle()*2))), # Pulse effect
            Rotate(VGroup(*trails), angle=2*PI, about_point=square.get_center(), run_time=5), # Rotate trails
        )

        self.wait(1)
        self.play(FadeOut(square, *trails), FadeOut(title))
        self.wait(1)