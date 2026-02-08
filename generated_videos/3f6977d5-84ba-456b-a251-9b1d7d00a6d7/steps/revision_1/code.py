from manim import *

class GrowingCircle(Scene):
    def construct(self):
        # Title
        title = Text("Growing Circle Animation", font_size=36)
        title.to_edge(UP, buff=0.5)
        # Option 1: Scale In
        title.scale(0)
        self.play(title.animate.scale(1), run_time=0.75)
        # Option 2: Fade In From Below (choose one)
        # title.move_to(title.get_center() + DOWN * 0.5) # Move below
        # self.play(FadeIn(title, shift=UP), run_time=0.75)

        # Circle
        circle = Circle(radius=0.5, color=BLUE, fill_opacity=0.5, stroke_width=2)
        circle.move_to(ORIGIN)
        self.add(circle)

        # Pulse Effect
        self.play(circle.animate.scale(1.1), run_time=0.2)
        self.play(circle.animate.scale(1/1.1), run_time=0.2)

        # Animation: Grow the circle with easing and color change
        final_circle = Circle(radius=3, color=BLUE, fill_opacity=0.5, stroke_width=5).move_to(ORIGIN)
        self.play(circle.animate.become(final_circle), run_time=3, rate_func=rate_functions.ease_in_out)
        self.wait(1)

        # Fade out (simultaneous and shrinking)
        self.play(
            FadeOut(title),
            circle.animate.scale(0.1).set_opacity(0), # Shrink and fade
            run_time=1
        )
        self.wait(1)