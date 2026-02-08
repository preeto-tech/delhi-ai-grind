from manim import *

class CircleAnimation(Scene):
    def construct(self):
        # Title
        title = Text("A Simple Circle Animation", font_size=36)
        title.to_edge(UP, buff=0.5)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_opacity=0.3)
        title_group = VGroup(title_bg, title).arrange(DOWN)
        title_group.to_edge(UP, buff=0.5)

        self.play(FadeInFrom(title_group, direction=UP))
        self.wait(0.5)

        # Create a circle
        circle = Circle(radius=0, color=BLUE, stroke_width=3)
        circle.shift(DOWN)
        self.play(circle.animate.become(Circle(radius=2, color=BLUE, stroke_width=3).shift(DOWN)), run_time=1.5, rate_func=smooth)
        self.wait(0.5)

        # Animation 2: Change the color
        self.play(
            circle.animate.set_color(RED),
            circle.animate.set_fill(color=RED, opacity=0.8),
            run_time=1
        )
        self.wait(0.5)

        # Animation 3: Move the circle with shadow
        shadow = Circle(radius=2, color=BLACK, fill_opacity=0.3).shift(DOWN * 2)
        self.add(shadow)
        self.play(
            circle.animate.shift(UP*2, rate_func=smooth),
            shadow.animate.shift(UP*2, rate_func=smooth),
            run_time=1
        )
        self.wait(0.5)
        self.remove(shadow)

        # Animation 4: Scale the circle with pulse
        self.play(circle.animate.scale(1.2), run_time=0.2)
        self.play(circle.animate.scale(0.5, rate_func=there_and_back), run_time=1)
        self.wait(0.5)

        # Animation 5: Rotate the circle
        self.play(Rotate(circle, angle=TAU, rate_func=smooth), run_time=1.5)
        self.wait(0.5)

        # Fade out everything
        self.play(Uncreate(circle), FadeOut(title_group))
        self.wait(0.5)