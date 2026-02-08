from manim import *

class TwinklingStar(Scene):
    def construct(self):
        # Title
        title = Text("Twinkling Star", font_size=40).to_edge(UP, buff=0.5)
        self.play(Write(title))

        # Star
        star = Star(n=5, outer_radius=1, inner_radius=0.4, color=YELLOW).shift(DOWN)

        # Twinkling animation
        def twinkle(star, scale_factor):
            return Succession(
                star.animate.scale(scale_factor),
                star.animate.scale(1/scale_factor),
                run_time=0.5
            )

        # Group the star and title
        group = VGroup(title, star)

        # Play the animation
        self.play(Create(star))
        self.play(
            AnimationGroup(
                twinkle(star, 1.2),
                twinkle(star, 0.8),
                lag_ratio=0.5
            ).set_run_time(3)
        )
        self.wait(1)
        self.play(FadeOut(group))
        self.wait(1)