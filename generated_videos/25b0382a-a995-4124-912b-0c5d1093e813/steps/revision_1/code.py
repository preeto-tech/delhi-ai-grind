from manim import *

# Set a consistent background color for all scenes
config.background_color = "#222222"

# Scene 1: Introduction - What are Calculus and its Branches?
class Introduction(Scene):
    def construct(self):
        title = Text("Calculus: Differentiation vs. Integration", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        intro_text = Text(
            "Calculus is the mathematical study of continuous change.",
            font_size=36, color=WHITE
        ).next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(intro_text, shift=UP))
        self.wait(2)

        branches_title = Text("It has two main branches:", font_size=32, color=BLUE).next_to(intro_text, DOWN, buff=0.8)
        self.play(Write(branches_title))
        self.wait(1)

        # Group differentiation elements
        diff_text = Text("1. Differentiation", font_size=40, color=GREEN)
        diff_desc = Text(
            "Focuses on rates of change and slopes of curves.",
            font_size=28, color=WHITE
        )
        diff_group = VGroup(diff_text, diff_desc).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        # Group integration elements
        int_text = Text("2. Integration", font_size=40, color=RED)
        int_desc = Text(
            "Focuses on accumulation and areas under curves.",
            font_size=28, color=WHITE
        )
        int_group = VGroup(int_text, int_desc).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        # Arrange both groups horizontally
        branches_content = VGroup(diff_group, int_group).arrange(RIGHT, buff=2.0)
        branches_content.next_to(branches_title, DOWN, buff=0.8)

        self.play(
            FadeIn(diff_text, shift=LEFT),
            FadeIn(int_text, shift=RIGHT)
        )
        self.wait(1)
        self.play(
            FadeIn(diff_desc, shift=UP),
            FadeIn(int_desc, shift=UP)
        )
        self.wait(3)

        summary_text = Text(
            "Essentially, they are inverse operations of each other.",
            font_size=32, color=YELLOW
        ).next_to(branches_content, DOWN, buff=1.0)
        self.play(FadeIn(summary_text, shift=DOWN))
        self.wait(3)
        self.play(FadeOut(VGroup(title, intro_text, branches_title, branches_content, summary_text)))

# Scene 2: Differentiation - The Idea of Change
class DifferentiationBasics(Scene):
    def construct(self):
        title = Text("Differentiation: Measuring Change", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        explanation = Text(
            "Differentiation helps us find the instantaneous rate of change of a function.",
            font_size=32, color=WHITE
        ).next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP))
        self.wait(2)

        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[0, 9, 1],
            x_length=6,
            y_length=5, # Reduced y_length to make space for text below
            axis_config={"color": BLUE_GRAY, "include_numbers": True}, # Fixed BLUE_GREY to BLUE_GRAY
        ).shift(UP * 0.5) # Shifted UP instead of DOWN
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        self.play(Create(axes), Create(labels))
        self.wait(1)

        # Define the function f(x) = x^2
        def func(x):
            return x**2

        graph = axes.plot(func, color=GREEN)
        func_label = MathTex("f(x) = x^2", color=GREEN).next_to(graph, UP, buff=0.5).shift(RIGHT*2)
        self.play(Create(graph), FadeIn(func_label))
        self.wait(1)

        # Pick a point on the curve
        x_val = 1.5
        point = Dot(axes.coords_to_point(x_val, func(x_val)), color=RED)
        self.play(FadeIn(point))
        self.wait(0.5)

        # Explain slope of tangent - Grouping text for better positioning
        tangent_line_explanation_part1 = Text("The slope of the tangent line at this point", font_size=28, color=WHITE)
        tangent_line_explanation_part2 = Text("gives the instantaneous rate of change.", font_size=28, color=WHITE)
        tangent_line_explanation = VGroup(tangent_line_explanation_part1, tangent_line_explanation_part2).arrange(RIGHT, buff=0.2)
        tangent_line_explanation.next_to(axes, DOWN, buff=0.5)

        self.play(FadeIn(tangent_line_explanation_part1, shift=UP))
        self.wait(1)

        # Draw tangent line
        tangent_line = axes.get_tangent_line(x_val, graph, length=4, color=YELLOW)
        self.play(Create(tangent_line))
        self.wait(2)

        self.play(FadeIn(tangent_line_explanation_part2, shift=UP))
        self.wait(2)

        # Show derivative notation
        derivative_notation = MathTex(
            r"\frac{dy}{dx} \quad \text{or} \quad f'(x)",
            font_size=48, color=ORANGE
        ).next_to(tangent_line_explanation, DOWN, buff=0.8) # Position below the explanation group
        self.play(Write(derivative_notation))
        self.wait(3)

        self.play(FadeOut(VGroup(title, explanation, axes, labels, graph, func_label, point, tangent_line, tangent_line_explanation, derivative_notation)))


# Scene 3: Differentiation - A Practical Example
class DifferentiationExample(Scene):
    def construct(self):
        title = Text("Differentiation: Speed from Position", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        explanation = Text(
            "If we know an object's position over time, differentiation tells us its instantaneous speed.",
            font_size=32, color=WHITE
        ).next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP))
        self.wait(2)

        # Create axes for position vs time
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 25, 5],
            x_length=7,
            y_length=5, # Reduced y_length
            axis_config={"color": BLUE_GRAY, "include_numbers": True}, # Fixed BLUE_GREY to BLUE_GRAY
            x_axis_config={"numbers_to_include": [1, 2, 3, 4, 5]},
            y_axis_config={"numbers_to_include": [5, 10, 15, 20, 25]},
        ).shift(UP * 0.5 + LEFT * 1.5) # Shifted UP instead of DOWN
        labels = axes.get_axis_labels(x_label="Time (t)", y_label="Position (s)")
        self.play(Create(axes), Create(labels))
        self.wait(1)

        # Define position function s(t) = t^2
        def position_func(t):
            return t**2

        position_graph = axes.plot(position_func, x_range=[0, 4.5], color=GREEN)
        func_label = MathTex("s(t) = t^2", color=GREEN).next_to(position_graph, UP, buff=0.5).shift(RIGHT*1.5)
        self.play(Create(position_graph), FadeIn(func_label))
        self.wait(1)

        # Animate a point (representing an object) moving along the curve and its tangent
        car = Square(side_length=0.5, color=BLUE, fill_opacity=1).set_z_index(2)
        car_label = Text("Object", font_size=20, color=WHITE).next_to(car, DOWN, buff=0.1)
        car_group = VGroup(car, car_label)

        # Initialize tangent line
        self.current_tangent = Line(start=axes.coords_to_point(0,0), end=axes.coords_to_point(0,0), color=YELLOW)
        self.add(self.current_tangent)

        def update_car_and_tangent(mob, alpha):
            t = 4 * alpha # Animate from t=0 to t=4
            point_on_graph = axes.coords_to_point(t, position_func(t))
            mob.move_to(point_on_graph)
            
            # Update tangent line
            if t > 0.1: # Avoid division by zero or very steep tangent at t=0
                tangent_line = axes.get_tangent_line(t, position_graph, length=3, color=YELLOW)
                self.current_tangent.become(tangent_line) # Transform the existing Mobject
            else:
                self.current_tangent.set_points_as_corners([point_on_graph, point_on_graph]) # Make it a point

        self.play(
            MoveAlongPath(car_group, position_graph, run_time=4, rate_func=linear),
            UpdateFromAlphaFunc(car_group, update_car_and_tangent, run_time=4, rate_func=linear)
        )
        self.wait(1)

        velocity_text = Text(
            "The slope of this tangent line represents the instantaneous velocity (speed)\nof the object.", # Split long text for better fit
            font_size=28, color=WHITE
        ).next_to(axes, DOWN, buff=0.8) # Position below axes
        self.play(FadeIn(velocity_text, shift=UP))
        self.wait(3)

        derivative_relation = MathTex(
            r"\text{Velocity} = \frac{d}{dt} (\text{Position})",
            font_size=40, color=ORANGE
        ).next_to(velocity_text, DOWN, buff=0.5) # Reduced buff to fit on screen
        self.play(Write(derivative_relation))
        self.wait(3)

        self.play(FadeOut(VGroup(title, explanation, axes, labels, position_graph, func_label, car_group, self.current_tangent, velocity_text, derivative_relation)))


# Scene 4: Integration - The Idea of Accumulation
class IntegrationBasics(Scene):
    def construct(self):
        title = Text("Integration: Measuring Accumulation", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        explanation = Text(
            "Integration helps us find the total accumulation or the 'area under the curve'.",
            font_size=32, color=WHITE
        ).next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP))
        self.wait(2)

        # Create axes
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 4, 1],
            x_length=6,
            y_length=4, # Further reduced y_length to accommodate more text
            axis_config={"color": BLUE_GRAY, "include_numbers": True}, # Fixed BLUE_GREY to BLUE_GRAY
        ).shift(UP * 0.5) # Shifted UP instead of DOWN
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        self.play(Create(axes), Create(labels))
        self.wait(1)

        # Define the function f(x) = x
        def func(x):
            return x

        graph = axes.plot(func, color=RED)
        func_label = MathTex("f(x) = x", color=RED).next_to(graph, UP, buff=0.5).shift(RIGHT*1)
        self.play(Create(graph), FadeIn(func_label))
        self.wait(1)

        # Group initial area explanation
        area_explanation_part1 = Text("We want to find the area under this curve", font_size=28, color=WHITE)
        approx_text1 = Text("Approximation with a few rectangles.", font_size=24, color=WHITE)
        initial_area_explanation = VGroup(area_explanation_part1, approx_text1).arrange(RIGHT, buff=0.2)
        initial_area_explanation.next_to(axes, DOWN, buff=0.5)

        self.play(FadeIn(area_explanation_part1, shift=UP))
        self.wait(1)

        # Approximate with rectangles (Riemann sum)
        rects1 = axes.get_riemann_rectangles(graph, x_range=[0, 3], dx=1, color=BLUE, fill_opacity=0.6)
        self.play(Create(rects1))
        self.wait(1)

        self.play(FadeIn(approx_text1))
        self.wait(2)

        # Increase number of rectangles
        rects2 = axes.get_riemann_rectangles(graph, x_range=[0, 3], dx=0.5, color=BLUE, fill_opacity=0.6)
        self.play(Transform(rects1, rects2))
        self.wait(1)

        rects3 = axes.get_riemann_rectangles(graph, x_range=[0, 3], dx=0.2, color=BLUE, fill_opacity=0.6)
        self.play(Transform(rects1, rects3))
        self.wait(1)

        more_rects_text = Text("More rectangles give a better approximation.", font_size=24, color=WHITE).next_to(initial_area_explanation, DOWN, buff=0.2).align_to(initial_area_explanation, LEFT)
        self.play(FadeIn(more_rects_text))
        self.wait(2)

        # Show the actual area
        area = axes.get_area(graph, x_range=[0, 3], color=BLUE, opacity=0.8)
        self.play(Transform(rects1, area))
        self.wait(2)

        # Group total accumulation and integral notation
        total_accum_text = Text("This represents the total accumulation.", font_size=28, color=WHITE)
        integral_notation = MathTex(
            r"\int f(x) \, dx \quad \text{or} \quad \int_a^b f(x) \, dx",
            font_size=48, color=ORANGE
        )
        integral_group = VGroup(total_accum_text, integral_notation).arrange(DOWN, buff=0.5)
        integral_group.next_to(more_rects_text, DOWN, buff=0.5) # Position below more_rects_text

        self.play(FadeIn(total_accum_text, shift=UP))
        self.wait(2)
        self.play(Write(integral_notation))
        self.wait(3)

        self.play(FadeOut(VGroup(title, explanation, axes, labels, graph, func_label, rects1, initial_area_explanation, more_rects_text, integral_group)))


# Scene 5: Integration - A Practical Example
class IntegrationExample(Scene):
    def construct(self):
        title = Text("Integration: Position from Speed", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        explanation = Text(
            "If we know an object's speed over time, integration tells us its total displacement.",
            font_size=32, color=WHITE
        ).next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP))
        self.wait(2)

        # Create axes for velocity vs time
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 5, 1],
            x_length=7,
            y_length=5, # Reduced y_length
            axis_config={"color": BLUE_GRAY, "include_numbers": True}, # Fixed BLUE_GREY to BLUE_GRAY
            x_axis_config={"numbers_to_include": [1, 2, 3, 4, 5]},
            y_axis_config={"numbers_to_include": [1, 2, 3, 4, 5]},
        ).shift(UP * 0.5 + LEFT * 1.5) # Shifted UP instead of DOWN
        labels = axes.get_axis_labels(x_label="Time (t)", y_label="Velocity (v)")
        self.play(Create(axes), Create(labels))
        self.wait(1)

        # Define velocity function v(t) = t
        def velocity_func(t):
            return t

        velocity_graph = axes.plot(velocity_func, x_range=[0, 4.5], color=RED)
        func_label = MathTex("v(t) = t", color=RED).next_to(velocity_graph, UP, buff=0.5).shift(RIGHT*1)
        self.play(Create(velocity_graph), FadeIn(func_label))
        self.wait(1)

        # Group area explanation, splitting the long text
        area_explanation_part1 = Text("The area under this velocity-time graph", font_size=28, color=WHITE)
        displacement_text = Text(
            "represents the total displacement (change in position)\nof the object.", # Split into two lines
            font_size=28, color=WHITE
        )
        area_explanation_group = VGroup(area_explanation_part1, displacement_text).arrange(DOWN, buff=0.2)
        area_explanation_group.next_to(axes, DOWN, buff=0.8)

        self.play(FadeIn(area_explanation_part1, shift=UP))
        self.wait(1)

        # Animate the area filling up
        area_fill = axes.get_area(velocity_graph, x_range=[0, 0], color=BLUE, opacity=0.6)
        self.add(area_fill)

        def update_area(mob, alpha):
            t_end = 4 * alpha
            new_area = axes.get_area(velocity_graph, x_range=[0, t_end], color=BLUE, opacity=0.6)
            mob.become(new_area)

        self.play(UpdateFromAlphaFunc(area_fill, update_area, run_time=4, rate_func=linear))
        self.wait(1)

        self.play(FadeIn(displacement_text, shift=UP))
        self.wait(3)

        integral_relation = MathTex(
            r"\text{Displacement} = \int \text{Velocity} \, dt",
            font_size=40, color=ORANGE
        ).next_to(area_explanation_group, DOWN, buff=0.5) # Position below the explanation group, reduced buff
        self.play(Write(integral_relation))
        self.wait(3)

        self.play(FadeOut(VGroup(title, explanation, axes, labels, velocity_graph, func_label, area_fill, area_explanation_group, integral_relation)))


# Scene 6: The Fundamental Theorem of Calculus - The Connection
class FundamentalTheorem(Scene):
    def construct(self):
        title = Text("The Fundamental Theorem: The Inverse Relationship", font_size=50, color=YELLOW).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        summary_diff_title = Text("Differentiation:", font_size=36, color=GREEN).shift(UP * 1.5 + LEFT * 3)
        summary_diff_points = VGroup(
            Text("• Breaks down a function", font_size=28, color=WHITE),
            Text("• Finds instantaneous rate of change", font_size=28, color=WHITE),
            Text("• Slope of tangent line", font_size=28, color=WHITE)
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(summary_diff_title, DOWN, buff=0.5).align_to(summary_diff_title, LEFT)

        summary_int_title = Text("Integration:", font_size=36, color=RED).shift(UP * 1.5 + RIGHT * 3)
        summary_int_points = VGroup(
            Text("• Builds up a function", font_size=28, color=WHITE),
            Text("• Finds total accumulation", font_size=28, color=WHITE),
            Text("• Area under the curve", font_size=28, color=WHITE)
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(summary_int_title, DOWN, buff=0.5).align_to(summary_int_title, LEFT)

        self.play(
            FadeIn(summary_diff_title, shift=LEFT),
            FadeIn(summary_int_title, shift=RIGHT)
        )
        self.wait(1)
        self.play(
            LaggedStart(*[FadeIn(point, shift=UP) for point in summary_diff_points], lag_ratio=0.5),
            LaggedStart(*[FadeIn(point, shift=UP) for point in summary_int_points], lag_ratio=0.5)
        )
        self.wait(3)

        arrow = CurvedArrow(
            summary_diff_points[-1].get_right() + RIGHT * 0.5,
            summary_int_points[-1].get_left() + LEFT * 0.5,
            color=BLUE,
            tip_length=0.2
        ).shift(DOWN*0.5)
        arrow_label = Text("Inverse Operations", font_size=32, color=ORANGE).next_to(arrow, UP, buff=0.5)

        self.play(Create(arrow), FadeIn(arrow_label))
        self.wait(2)

        final_message = Text(
            "The Fundamental Theorem of Calculus states that differentiation and integration are inverse processes.",
            font_size=32, color=YELLOW
        ).to_edge(DOWN, buff=0.5) # Fixed cramped text by using to_edge
        self.play(FadeIn(final_message, shift=DOWN))
        self.wait(4)

        self.play(FadeOut(VGroup(title, summary_diff_title, summary_diff_points, summary_int_title, summary_int_points, arrow, arrow_label, final_message)))