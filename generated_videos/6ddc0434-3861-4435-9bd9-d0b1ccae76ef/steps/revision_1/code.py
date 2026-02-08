import random
from manim import *

class TwinklingStar(Scene):
    def construct(self):
        # Title
        title = Text("Twinkling Star", font_size=40, font="Baskerville", color=YELLOW).to_edge(UP, buff=0.5)
        self.play(FadeIn(title))

        # Star
        star = Star(n=5, outer_radius=1, inner_radius=0.4, color=YELLOW, fill_opacity=0.4, stroke_width=3).shift(DOWN)
        star.set_stroke(color=YELLOW, width=3) # Explicitly set stroke

        # Glow
        glow = Glow(star, color=YELLOW, width=1)
        self.add(glow, star) # Add glow behind the star

        # Background Stars
        bg_stars = VGroup(*[
            Star(n=5, outer_radius=0.1, inner_radius=0.04, color=WHITE, fill_opacity=0.5).move_to(
                [random.uniform(-config.frame_width/2 + 1, config.frame_width/2 - 1), random.uniform(-config.frame_height/2 + 0.5, config.frame_height/2 - 0.5), 0]
            ) for _ in range(20)
        ])
        self.add(bg_stars)

        # Twinkling animation
        def twinkle(star, scale_factor, rotation_angle):
            return Succession(
                star.animate.scale(scale_factor).set_opacity(0.7).set_color(color=YELLOW).rotate(rotation_angle),
                star.animate.scale(1/scale_factor).set_opacity(1.0).set_color(color=YELLOW).rotate(-rotation_angle),
                run_time=0.25
            )

        # Play the animation
        self.play(Create(star))
        self.play(
            AnimationGroup(
                *[twinkle(star, 1.1, angle) for _ in range(5) for angle in [0.1*PI, -0.1*PI]], # Repeat twinkle animation with slight rotations
                lag_ratio=0.1
            ).set_run_time(3)
        )
        self.wait(1)
        self.play(FadeOut(VGroup(title, star, glow, bg_stars)))
        self.wait(1)