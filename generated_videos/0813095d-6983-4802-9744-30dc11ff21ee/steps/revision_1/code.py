from manim import *

class Intro(Scene):
    def construct(self):
        title = Text("Understanding the Sine Curve", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        intro_text = VGroup(
            Text("Let's explore the sine curve step-by-step.", font_size=24),
            Text("We'll start with the unit circle...", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7)
        
        self.play(Write(intro_text))
        self.wait(2)
        self.play(FadeOut(intro_text))
        self.wait(1)

        self.play(FadeOut(title))
        self.wait(0.5)

class UnitCircleDefinition(Scene):
    def construct(self):
        title = Text("The Unit Circle", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))

        circle = Circle(radius=2, color=BLUE)
        self.play(Create(circle))

        center_dot = Dot(color=RED)
        self.play(Create(center_dot))

        radius_line = Line(start=circle.get_center(), end=circle.get_right(), color=GREEN)
        self.play(Create(radius_line))

        radius_label = Tex("Radius = 1", font_size=24).next_to(radius_line, UP, buff=0.1)
        self.play(Write(radius_label))

        unit_circle_def = VGroup(
            Text("Unit circle: Radius = 1", font_size=24),
            Text("Center at the origin (0, 0)", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7).to_edge(DOWN, buff=1)
        self.play(Write(unit_circle_def))

        self.wait(3)
        self.play(FadeOut(circle, center_dot, radius_line, radius_label, unit_circle_def))
        self.play(FadeOut(title))
        self.wait(0.5)

class AngleAndSine(Scene):
    def construct(self):
        title = Text("Angle and Sine", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))

        circle = Circle(radius=2, color=BLUE)
        self.play(Create(circle))

        center_dot = Dot(color=RED)
        self.play(Create(center_dot))

        # Initial angle
        angle = 30 * DEGREES
        radius_line = Line(start=circle.get_center(), end=circle.point_at_angle(angle), color=GREEN)
        self.play(Create(radius_line))

        # Sine line
        sine_line = Line(start=circle.point_at_angle(angle), end=[circle.point_at_angle(angle)[0], 0, 0], color=YELLOW)
        self.play(Create(sine_line))

        angle_arc = Arc(radius=0.5, start_angle=0, angle=angle, color=ORANGE)
        angle_label = Tex(r"$\theta$", font_size=24).move_to(angle_arc.point_from_proportion(0.5)).shift(0.1*UP+0.1*RIGHT)
        self.play(Create(angle_arc), Write(angle_label))

        sine_label = Tex("sin(\\theta)", font_size=24).next_to(sine_line, RIGHT, buff=0.1)
        self.play(Write(sine_label))

        explanation = VGroup(
            Text("Sine (sin θ) is the y-coordinate", font_size=24),
            Text("of the point on the unit circle.", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7).to_edge(DOWN, buff=1)
        self.play(Write(explanation))

        self.wait(3)

        # Animate the angle
        def update_sine(obj):
            new_angle = obj.get_value() * DEGREES
            new_radius_line = Line(start=circle.get_center(), end=circle.point_at_angle(new_angle), color=GREEN)
            new_sine_line = Line(start=circle.point_at_angle(new_angle), end=[circle.point_at_angle(new_angle)[0], 0, 0], color=YELLOW)
            obj.radius_line.become(new_radius_line)
            obj.sine_line.become(new_sine_line)

        angle_tracker = ValueTracker(30)
        angle_tracker.radius_line = radius_line
        angle_tracker.sine_line = sine_line

        self.play(angle_arc.animate.become(Arc(radius=0.5, start_angle=0, angle=60*DEGREES, color=ORANGE)),
                  angle_label.animate.move_to(Arc(radius=0.5, start_angle=0, angle=60*DEGREES, color=ORANGE).point_from_proportion(0.5)).shift(0.1*UP+0.1*RIGHT),
                  UpdateFromFunc(angle_tracker, update_sine),
                  angle_tracker.animate.set_value(60), run_time=2)
        self.play(angle_arc.animate.become(Arc(radius=0.5, start_angle=0, angle=90*DEGREES, color=ORANGE)),
                  angle_label.animate.move_to(Arc(radius=0.5, start_angle=0, angle=90*DEGREES, color=ORANGE).point_from_proportion(0.5)).shift(0.1*UP+0.1*RIGHT),
                  UpdateFromFunc(angle_tracker, update_sine),
                  angle_tracker.animate.set_value(90), run_time=2)
        self.play(angle_arc.animate.become(Arc(radius=0.5, start_angle=0, angle=120*DEGREES, color=ORANGE)),
                  angle_label.animate.move_to(Arc(radius=0.5, start_angle=0, angle=120*DEGREES, color=ORANGE).point_from_proportion(0.5)).shift(0.1*UP+0.1*RIGHT),
                  UpdateFromFunc(angle_tracker, update_sine),
                  angle_tracker.animate.set_value(120), run_time=2)

        self.wait(3)
        self.play(FadeOut(circle, center_dot, radius_line, sine_line, angle_arc, angle_label, sine_label, explanation))
        self.play(FadeOut(title))
        self.wait(0.5)

class GraphingTheSine(Scene):
    def construct(self):
        title = Text("Graphing the Sine Function", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))

        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.5, 1.5, 0.5],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [0, PI/2, PI, 3*PI/2, 2*PI]},
            y_axis_config={"numbers_to_include": [-1, 1]}
        )
        axes.x_axis.numbers.set_color(GREEN)
        axes.y_axis.numbers.set_color(GREEN)
        x_label = axes.get_x_axis_label("\\theta", edge=RIGHT, direction=DR, buff=0.5)
        y_label = axes.get_y_axis_label("sin(\\theta)", edge=UP, direction=UR, buff=0.5)
        self.play(Create(axes), Write(x_label), Write(y_label))

        sine_graph = axes.plot(lambda x: np.sin(x), x_range=[0, 2 * PI], color=YELLOW)
        self.play(Create(sine_graph))

        self.wait(3)

        explanation = VGroup(
            Text("The sine curve repeats every 2π.", font_size=24),
            Text("It oscillates between -1 and 1.", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7).to_edge(DOWN, buff=1)
        self.play(Write(explanation))

        self.wait(3)
        self.play(FadeOut(axes, sine_graph, x_label, y_label, explanation))
        self.play(FadeOut(title))
        self.wait(0.5)

class SineWaveProperties(Scene):
    def construct(self):
        title = Text("Properties of the Sine Wave", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))

        axes = Axes(
            x_range=[0, 4 * PI, PI / 2],
            y_range=[-1.5, 1.5, 0.5],
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [0, PI/2, PI, 3*PI/2, 2*PI, 5*PI/2, 3*PI, 7*PI/2, 4*PI]},
            y_axis_config={"numbers_to_include": [-1, 1]}
        )
        axes.x_axis.numbers.set_color(GREEN)
        axes.y_axis.numbers.set_color(GREEN)
        x_label = axes.get_x_axis_label("\\theta", edge=RIGHT, direction=DR, buff=0.5)
        y_label = axes.get_y_axis_label("sin(\\theta)", edge=UP, direction=UR, buff=0.5)
        self.play(Create(axes), Write(x_label), Write(y_label))

        sine_graph = axes.plot(lambda x: np.sin(x), x_range=[0, 4 * PI], color=YELLOW)
        self.play(Create(sine_graph))

        period_line = Line(start=axes.c2p(0, 0), end=axes.c2p(2*PI, 0), color=RED)
        period_label = Tex("Period = 2π", font_size=24).next_to(period_line, DOWN, buff=0.1)
        self.play(Create(period_line), Write(period_label))

        amplitude_line = Line(start=axes.c2p(0, 0), end=axes.c2p(0, 1), color=PURPLE)
        amplitude_label = Tex("Amplitude = 1", font_size=24).next_to(amplitude_line, LEFT, buff=0.1)
        self.play(Create(amplitude_line), Write(amplitude_label))

        properties = VGroup(
            Text("Period: 2π", font_size=24),
            Text("Amplitude: 1", font_size=24),
            Text("Range: [-1, 1]", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7).to_edge(DOWN, buff=1)
        self.play(Write(properties))

        self.wait(5)
        self.play(FadeOut(axes, sine_graph, x_label, y_label, period_line, period_label, amplitude_line, amplitude_label, properties))
        self.play(FadeOut(title))
        self.wait(0.5)

class Conclusion(Scene):
    def construct(self):
        title = Text("Conclusion", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))

        conclusion_text = VGroup(
            Text("We explored the sine curve using the unit circle.", font_size=24),
            Text("Understanding its properties is key in many fields.", font_size=24),
            Text("Thank you for watching!", font_size=24),
        ).arrange(DOWN, buff=0.5).scale(0.7)
        self.play(Write(conclusion_text))

        self.wait(5)
        self.play(FadeOut(conclusion_text))
        self.play(FadeOut(title))
        self.wait(0.5)