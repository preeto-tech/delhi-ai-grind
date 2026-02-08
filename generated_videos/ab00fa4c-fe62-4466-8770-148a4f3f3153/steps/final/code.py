from manim import *
import numpy as np # Required for np.linalg.norm if used, or for general numerical operations

# Set default Manim configurations for better aesthetics
config.background_color = WHITE
config.frame_width = 16
config.frame_height = 9
config.pixel_width = 1920
config.pixel_height = 1080
config.text_color = BLACK

class IntroProjectileMotion(Scene):
    def construct(self):
        # Title
        title = Text("What is Projectile Motion?", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Definition
        definition_text = Text(
            "The motion of an object thrown or projected into the air,",
            font_size=32, color=BLACK
        ).next_to(title, DOWN, buff=0.8)
        definition_text_2 = Text(
            "subject only to the acceleration of gravity.",
            font_size=32, color=BLACK
        ).next_to(definition_text, DOWN, buff=0.2)
        self.play(Write(definition_text), Write(definition_text_2))
        self.wait(1)

        # Ground
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_B, stroke_width=4)
        ground.shift(DOWN * 3.5)
        self.play(Create(ground))

        # Cannon (simple representation)
        cannon_base = Circle(radius=0.3, color=GRAY_D, fill_opacity=1).move_to(ground.get_left() + RIGHT * 0.5 + UP * 0.3)
        cannon_barrel = Rectangle(width=1.2, height=0.3, color=GRAY_D, fill_opacity=1).next_to(cannon_base, RIGHT, buff=0)
        cannon_barrel.rotate(PI/6, about_point=cannon_base.get_center())
        cannon = VGroup(cannon_base, cannon_barrel)
        self.play(Create(cannon))

        # Projectile (ball)
        ball = Dot(color=RED_E, radius=0.15).move_to(cannon_barrel.get_right())
        self.play(FadeIn(ball, shift=LEFT*0.5))

        # Projectile path
        # Define a parabolic path for the ball
        start_point = ball.get_center()
        end_point = ground.get_right() + LEFT * 0.5
        
        # Calculate control points for a cubic Bezier curve to approximate a parabola
        # For visual representation, this is sufficient.
        control_point1 = start_point + UP * 3 + RIGHT * 2
        control_point2 = end_point + UP * 3 + LEFT * 2

        path = CubicBezier(start_point, control_point1, control_point2, end_point)
        
        # Animate the ball moving along the path
        self.play(
            MoveAlongPath(ball, path),
            ShowPassingFlash(path.copy().set_color(ORANGE).set_stroke(width=3), time_width=0.5),
            run_time=3, rate_func=rate_functions.ease_out_sine # Corrected RateFunctions
        )
        self.wait(1)

        # Emphasize "only to gravity"
        gravity_emphasis = Text("Subject ONLY to gravity", font_size=30, color=RED_E).next_to(definition_text_2, DOWN, buff=0.5)
        self.play(FadeIn(gravity_emphasis, shift=UP))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(definition_text),
            FadeOut(definition_text_2),
            FadeOut(gravity_emphasis),
            FadeOut(cannon),
            FadeOut(ball),
            FadeOut(ground)
        )

class GravitysRole(Scene):
    def construct(self):
        # Title
        title = Text("The Constant Pull of Gravity", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Explanation text
        explanation = Text(
            "Gravity acts downwards, constantly accelerating objects.",
            font_size=32, color=BLACK
        ).next_to(title, DOWN, buff=0.8)
        self.play(Write(explanation))
        self.wait(1)

        # Ball at rest
        ball = Dot(color=RED_E, radius=0.15).move_to(UP * 2)
        self.play(FadeIn(ball))
        self.wait(0.5)

        # Gravity vector
        gravity_arrow = Arrow(start=ball.get_center(), end=ball.get_center() + DOWN * 1.5, color=MAROON_E, buff=0)
        g_label = MathTex("g", font_size=40, color=MAROON_E).next_to(gravity_arrow, RIGHT, buff=0.1)
        g_value = MathTex("= 9.8 \\text{ m/s}^2", font_size=40, color=MAROON_E).next_to(g_label, RIGHT, buff=0.1)
        
        self.play(GrowArrow(gravity_arrow), Write(g_label))
        self.wait(0.5)
        self.play(Write(g_value))
        self.wait(1)

        # Animate the ball falling straight down
        fall_path = Line(ball.get_center(), ball.get_center() + DOWN * 4)
        
        # Create multiple gravity arrows along the path
        gravity_arrows_group = VGroup()
        num_arrows = 5
        for i in range(num_arrows):
            pos = fall_path.point_from_proportion((i+0.5)/num_arrows)
            arrow = Arrow(start=pos, end=pos + DOWN * 0.8, color=MAROON_E, buff=0, max_stroke_width_to_length_ratio=0.08)
            gravity_arrows_group.add(arrow)

        self.play(
            ball.animate.move_to(fall_path.get_end()),
            LaggedStart(*[GrowArrow(arrow) for arrow in gravity_arrows_group]),
            run_time=2.5, rate_func=rate_functions.ease_in_sine # Corrected RateFunctions
        )
        self.wait(1)

        # Text about constant acceleration
        constant_accel_text = Text(
            "This acceleration is constant, always pointing downwards.",
            font_size=32, color=BLACK
        ).next_to(explanation, DOWN, buff=0.5)
        self.play(Write(constant_accel_text))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(explanation),
            FadeOut(ball),
            FadeOut(gravity_arrow),
            FadeOut(g_label),
            FadeOut(g_value),
            FadeOut(gravity_arrows_group),
            FadeOut(constant_accel_text)
        )

class HorizontalMotion(Scene):
    def construct(self):
        # Title
        title = Text("Horizontal Motion: Unaffected", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Explanation text
        explanation = Text(
            "Without air resistance, horizontal velocity remains constant.",
            font_size=32, color=BLACK
        ).next_to(title, DOWN, buff=0.8)
        self.play(Write(explanation))
        self.wait(1)

        # Ground line
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_B, stroke_width=4)
        ground.shift(DOWN * 3.5)
        self.add(ground)

        # Ball
        ball = Dot(color=RED_E, radius=0.15).move_to(LEFT * 5 + UP * 0.5)
        self.play(FadeIn(ball))

        # Horizontal velocity vector
        v_x_arrow = Arrow(start=ball.get_center(), end=ball.get_center() + RIGHT * 1.5, color=GREEN_E, buff=0)
        v_x_label = MathTex("v_x", font_size=40, color=GREEN_E).next_to(v_x_arrow, UP, buff=0.1)
        self.play(GrowArrow(v_x_arrow), Write(v_x_label))
        self.wait(0.5)

        # Animate ball moving horizontally
        num_steps = 5
        step_distance = 10 / num_steps # Corrected: (RIGHT * 10) is a numpy array, its length is 10
        
        velocity_arrows = VGroup()
        for i in range(num_steps):
            new_pos = ball.get_center() + RIGHT * step_distance * (i+1)
            arrow = Arrow(start=new_pos, end=new_pos + RIGHT * 1.5, color=GREEN_E, buff=0)
            velocity_arrows.add(arrow)

        self.play(
            ball.animate.shift(RIGHT * 10),
            AnimationGroup(
                *[
                    Transform(v_x_arrow, arrow, run_time=0.5)
                    for arrow in velocity_arrows
                ],
                lag_ratio=0.5
            ),
            v_x_label.animate.shift(RIGHT * 10),
            run_time=5, rate_func=rate_functions.linear # Corrected RateFunctions
        )
        self.wait(1)

        # Text about no horizontal force
        no_force_text = Text(
            "No horizontal forces mean no horizontal acceleration.",
            font_size=32, color=BLACK
        ).next_to(explanation, DOWN, buff=0.5)
        self.play(Write(no_force_text))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(explanation),
            FadeOut(ball),
            FadeOut(v_x_arrow),
            FadeOut(v_x_label),
            FadeOut(velocity_arrows),
            FadeOut(no_force_text),
            FadeOut(ground)
        )

class VerticalMotion(Scene):
    def construct(self):
        # Title
        title = Text("Vertical Motion: Gravity's Influence", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Explanation text
        explanation = Text(
            "Vertical velocity changes due to constant downward gravity.",
            font_size=32, color=BLACK
        ).next_to(title, DOWN, buff=0.8)
        self.play(Write(explanation))
        self.wait(1)

        # Ball
        ball = Dot(color=RED_E, radius=0.15).move_to(LEFT * 4 + DOWN * 3)
        self.play(FadeIn(ball))

        # Initial upward velocity
        initial_v_y_arrow = Arrow(start=ball.get_center(), end=ball.get_center() + UP * 2, color=PURPLE_E, buff=0)
        v_y_label = MathTex("v_y", font_size=40, color=PURPLE_E).next_to(initial_v_y_arrow, LEFT, buff=0.1)
        self.play(GrowArrow(initial_v_y_arrow), Write(v_y_label))
        self.wait(0.5)

        # Simulate vertical motion
        time_tracker = ValueTracker(0)
        g = 9.8 # m/s^2
        initial_v_y_mag = 10 # m/s (arbitrary for animation)
        
        def update_ball_pos(mob):
            t = time_tracker.get_value()
            # Scale for Manim coordinates
            scale_factor = 0.3 # Adjust to fit screen
            y_offset = initial_v_y_mag * t * scale_factor - 0.5 * g * t**2 * scale_factor
            
            mob.move_to(LEFT * 4 + DOWN * 3 + UP * y_offset)
            
        def update_v_y_arrow(mob):
            t = time_tracker.get_value()
            current_v_y = initial_v_y_mag - g * t
            
            # Scale for Manim arrow length
            arrow_length = current_v_y * 0.2
            
            if arrow_length > 0:
                mob.set_points_by_ends(ball.get_center(), ball.get_center() + UP * arrow_length)
            else:
                mob.set_points_by_ends(ball.get_center(), ball.get_center() + DOWN * abs(arrow_length))
            
            mob.set_color(PURPLE_E) # Ensure color consistency
            
        ball.add_updater(update_ball_pos)
        initial_v_y_arrow.add_updater(update_v_y_arrow)

        self.add(ball, initial_v_y_arrow) # Add updaters to scene
        self.play(time_tracker.animate.set_value(2 * initial_v_y_mag / g), run_time=4, rate_func=rate_functions.linear) # Corrected RateFunctions
        
        ball.remove_updater(update_ball_pos)
        initial_v_y_arrow.remove_updater(update_v_y_arrow)
        self.wait(1)

        # Text about gravity's effect
        gravity_effect_text = Text(
            "Gravity slows it down going up, and speeds it up going down.",
            font_size=32, color=BLACK
        ).next_to(explanation, DOWN, buff=0.5)
        self.play(Write(gravity_effect_text))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(explanation),
            FadeOut(ball),
            FadeOut(initial_v_y_arrow),
            FadeOut(v_y_label),
            FadeOut(gravity_effect_text)
        )

class CombiningMotions(Scene):
    def construct(self):
        # Title
        title = Text("Putting It Together: The Parabolic Path", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Explanation text
        explanation = Text(
            "Horizontal and vertical motions combine to form a parabola.",
            font_size=32, color=BLACK
        ).next_to(title, DOWN, buff=0.8)
        self.play(Write(explanation))
        self.wait(1)

        # Ground
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_B, stroke_width=4)
        ground.shift(DOWN * 3.5)
        self.add(ground)

        # Launch point
        launch_point = LEFT * 6 + DOWN * 3.5
        ball = Dot(color=RED_E, radius=0.15).move_to(launch_point)
        self.play(FadeIn(ball))

        # Initial velocity vector (resultant)
        initial_v_mag = 25 # Increased magnitude for a larger path
        angle = 45 * DEGREES
        
        initial_vx = initial_v_mag * np.cos(angle)
        initial_vy = initial_v_mag * np.sin(angle)
        
        # Scale for Manim coordinates - adjusted to fit screen
        scale_factor = 0.4 # Increased scale factor

        v_total_arrow = Arrow(
            start=launch_point,
            end=launch_point + RIGHT * initial_vx * scale_factor + UP * initial_vy * scale_factor,
            color=BLUE_E, buff=0
        )
        v_total_label = MathTex("v", font_size=40, color=BLUE_E).next_to(v_total_arrow, UP + RIGHT, buff=0.1)
        self.play(GrowArrow(v_total_arrow), Write(v_total_label))
        self.wait(0.5)

        # Component vectors
        v_x_arrow = Arrow(
            start=launch_point,
            end=launch_point + RIGHT * initial_vx * scale_factor,
            color=GREEN_E, buff=0
        )
        v_x_label = MathTex("v_x", font_size=35, color=GREEN_E).next_to(v_x_arrow, DOWN, buff=0.1)

        v_y_arrow = Arrow(
            start=launch_point,
            end=launch_point + UP * initial_vy * scale_factor,
            color=PURPLE_E, buff=0
        )
        v_y_label = MathTex("v_y", font_size=35, color=PURPLE_E).next_to(v_y_arrow, LEFT, buff=0.1)

        self.play(
            TransformFromCopy(v_total_arrow, v_x_arrow),
            TransformFromCopy(v_total_arrow, v_y_arrow),
            Write(v_x_label),
            Write(v_y_label)
        )
        self.wait(1)

        # Time tracker for animation
        time_tracker = ValueTracker(0)
        g = 9.8 # m/s^2

        # Path tracer
        path_tracer = TracedPath(ball.get_center, stroke_color=ORANGE, stroke_width=4)
        self.add(path_tracer)

        def update_projectile(mob):
            t = time_tracker.get_value()
            x_pos = launch_point[0] + initial_vx * t * scale_factor
            y_pos = launch_point[1] + (initial_vy * t - 0.5 * g * t**2) * scale_factor
            mob.move_to(np.array([x_pos, y_pos, 0]))

        def update_v_x_arrow(mob):
            mob.set_points_by_ends(ball.get_center(), ball.get_center() + RIGHT * initial_vx * scale_factor)
            
        def update_v_x_label(mob):
            mob.next_to(v_x_arrow, DOWN, buff=0.1)

        def update_v_y_arrow(mob):
            t = time_tracker.get_value()
            current_vy = initial_vy - g * t
            arrow_end = ball.get_center() + UP * current_vy * scale_factor
            mob.set_points_by_ends(ball.get_center(), arrow_end)

        def update_v_y_label(mob):
            mob.next_to(v_y_arrow, LEFT, buff=0.1)
            
        def update_v_total_arrow(mob):
            t = time_tracker.get_value()
            current_vy = initial_vy - g * t
            mob.set_points_by_ends(
                ball.get_center(),
                ball.get_center() + RIGHT * initial_vx * scale_factor + UP * current_vy * scale_factor
            )

        def update_v_total_label(mob):
            mob.next_to(v_total_arrow, UP + RIGHT, buff=0.1)


        ball.add_updater(update_projectile)
        v_x_arrow.add_updater(update_v_x_arrow)
        v_y_arrow.add_updater(update_v_y_arrow)
        v_total_arrow.add_updater(update_v_total_arrow)
        v_x_label.add_updater(update_v_x_label) # Added label updater
        v_y_label.add_updater(update_v_y_label) # Added label updater
        v_total_label.add_updater(update_v_total_label) # Added label updater
        
        self.add(ball, v_x_arrow, v_y_arrow, v_total_arrow, v_x_label, v_y_label, v_total_label) # Add all updaters to scene

        # Determine total flight time
        flight_time = 2 * initial_vy / g
        
        self.play(time_tracker.animate.set_value(flight_time), run_time=5, rate_func=rate_functions.linear) # Increased run_time, corrected RateFunctions
        
        ball.remove_updater(update_projectile)
        v_x_arrow.remove_updater(update_v_x_arrow)
        v_y_arrow.remove_updater(update_v_y_arrow)
        v_total_arrow.remove_updater(update_v_total_arrow)
        v_x_label.remove_updater(update_v_x_label) # Removed label updater
        v_y_label.remove_updater(update_v_y_label) # Removed label updater
        v_total_label.remove_updater(update_v_total_label) # Removed label updater
        self.wait(1)

        # Text about parabola
        parabola_text = Text(
            "The combination results in a parabolic trajectory.",
            font_size=32, color=BLACK
        ).next_to(explanation, DOWN, buff=0.5)
        self.play(Write(parabola_text))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(explanation),
            FadeOut(ball),
            FadeOut(v_total_arrow),
            FadeOut(v_total_label),
            FadeOut(v_x_arrow),
            FadeOut(v_x_label),
            FadeOut(v_y_arrow),
            FadeOut(v_y_label),
            FadeOut(path_tracer),
            FadeOut(parabola_text),
            FadeOut(ground)
        )

class KeyConcepts(Scene):
    def construct(self):
        # Title
        title = Text("Key Concepts of Projectile Motion", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Ground
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_B, stroke_width=4)
        ground.shift(DOWN * 3.5)
        self.add(ground)

        # Projectile path
        launch_point = LEFT * 6 + DOWN * 3.5
        end_point = RIGHT * 6 + DOWN * 3.5
        peak_point = UP * 1.5 + RIGHT * 0
        
        path = ArcBetweenPoints(launch_point, end_point, angle=-PI/2) # Approximates a parabola
        path.set_color(ORANGE).set_stroke(width=4)
        self.play(Create(path))
        self.wait(0.5)

        # Initial Velocity and Angle
        v0_arrow = Arrow(launch_point, launch_point + UP * 2 + RIGHT * 2, color=BLUE_E, buff=0)
        v0_label = MathTex("v_0", font_size=40, color=BLUE_E).next_to(v0_arrow, UP + LEFT, buff=0.1)
        angle_arc = Arc(radius=0.7, start_angle=0, angle=v0_arrow.get_angle(), arc_center=launch_point, color=BLUE_E)
        theta_label = MathTex("\\theta", font_size=35, color=BLUE_E).next_to(angle_arc, DOWN + RIGHT * 0.5, buff=0.1)
        
        initial_velocity_group = VGroup(v0_arrow, v0_label, angle_arc, theta_label)
        self.play(
            GrowArrow(v0_arrow),
            Create(angle_arc),
            Write(v0_label),
            Write(theta_label)
        )
        self.wait(1)
        
        # Key concepts text - Corrected for layout
        initial_velocity_text = Text("1. Initial Velocity (v₀) & Launch Angle (θ)", font_size=32, color=BLACK)
        max_height_text = Text("2. Maximum Height (H)", font_size=32, color=BLACK)
        range_text = Text("3. Range (R)", font_size=32, color=BLACK)
        conclusion_text = Text(
            "Understanding these components helps predict projectile trajectories.",
            font_size=35, color=BLUE_D,
        )

        # Group the texts for consistent left alignment and vertical spacing
        key_concepts_texts_group = VGroup(
            initial_velocity_text,
            max_height_text,
            range_text,
            conclusion_text
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT)

        # Position the entire group to the left edge, with a buffer, and shift up
        key_concepts_texts_group.to_edge(LEFT, buff=0.5).shift(UP*2.5)

        self.play(Write(initial_velocity_text))
        self.wait(1)

        # Maximum Height (H)
        max_height_line = DashedLine(peak_point, peak_point[0] * RIGHT + ground.get_y() * UP, color=RED_E)
        max_height_label = MathTex("H", font_size=40, color=RED_E).next_to(max_height_line, LEFT, buff=0.1)
        
        self.play(Create(max_height_line), Write(max_height_label))
        self.wait(1)

        self.play(Write(max_height_text))
        self.wait(1)

        # Range (R)
        range_line = DashedLine(launch_point, end_point, color=GREEN_E)
        range_label = MathTex("R", font_size=40, color=GREEN_E).next_to(range_line, DOWN, buff=0.1)
        
        self.play(Create(range_line), Write(range_label))
        self.wait(1)

        self.play(Write(range_text))
        self.wait(1)
        
        # Concluding remark
        self.play(Write(conclusion_text))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(ground),
            FadeOut(path),
            FadeOut(initial_velocity_group),
            FadeOut(initial_velocity_text),
            FadeOut(max_height_line),
            FadeOut(max_height_label),
            FadeOut(max_height_text),
            FadeOut(range_line),
            FadeOut(range_label),
            FadeOut(range_text),
            FadeOut(conclusion_text)
        )