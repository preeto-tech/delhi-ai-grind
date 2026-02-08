from manim import *
import numpy as np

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

        # Definition - Visual Improvement: Grouping and Positioning
        definition_line1 = Text(
            "The motion of an object thrown or projected into the air,",
            font_size=32, color=BLACK
        )
        definition_line2 = Text(
            "subject only to the acceleration of gravity.",
            font_size=32, color=BLACK
        )
        definition_group = VGroup(definition_line1, definition_line2).arrange(DOWN, buff=0.2)
        definition_group.next_to(title, DOWN, buff=0.8)
        
        self.play(Write(definition_line1))
        self.play(Write(definition_line2))
        self.wait(1)

        # Ground (Enhanced)
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=6)
        ground.shift(DOWN * 3.5)
        self.play(Create(ground))

        # Cannon (simple representation)
        cannon_base = Circle(radius=0.3, color=GRAY_D, fill_opacity=1).move_to(ground.get_left() + RIGHT * 0.5 + UP * 0.3)
        cannon_barrel = Rectangle(width=1.2, height=0.3, color=GRAY_D, fill_opacity=1).next_to(cannon_base, RIGHT, buff=0)
        cannon_barrel.rotate(PI/6, about_point=cannon_base.get_center())
        cannon = VGroup(cannon_base, cannon_barrel)
        self.play(Create(cannon))

        # Projectile (ball)
        ball = Dot(color=RED_E, radius=0.15) # Position will be set by path

        # Define physics parameters for the path
        g = 9.8 # m/s^2
        initial_v_mag_path = 15 # m/s (adjust for desired trajectory size)
        angle_path = PI/4 # 45 degrees
        
        initial_vx_path = initial_v_mag_path * np.cos(angle_path)
        initial_vy_path = initial_v_mag_path * np.sin(angle_path)
        
        # Scale factor for Manim coordinates
        path_scale_factor = 0.35 # Adjust to fit screen
        
        # Calculate flight time for the parabola
        flight_time_path = 2 * initial_vy_path / g
        
        # Adjust launch point to ensure landing on ground and fitting screen
        start_point = cannon_barrel.get_right()
        
        def parabolic_path_func(t):
            x = initial_vx_path * t * path_scale_factor
            y = (initial_vy_path * t - 0.5 * g * t**2) * path_scale_factor
            return start_point + RIGHT * x + UP * y

        path = ParametricFunction(parabolic_path_func, t_range=[0, flight_time_path], color=ORANGE, stroke_width=4)
        
        # Ensure the ball starts exactly at the cannon barrel's end
        ball.move_to(start_point)
        self.play(FadeIn(ball, shift=LEFT*0.5))

        # Cannon firing effect
        blast_effect = Dot(ball.get_center(), radius=0.1, color=YELLOW_E, fill_opacity=0.8)
        
        # Animate the ball moving along the path
        self.play(
            FadeIn(blast_effect, scale_factor=1.5),
            MoveAlongPath(ball, path),
            ShowPassingFlash(path.copy().set_stroke(width=3), time_width=0.5),
            run_time=4, # Increased run_time for better visibility
            rate_func=rate_functions.ease_out_sine
        )
        self.remove(blast_effect) # Remove after the initial flash
        self.wait(1)

        # Emphasize "only to gravity"
        gravity_emphasis = Text("Subject ONLY to gravity", font_size=30, color=RED_E).next_to(definition_line2, DOWN, buff=0.5)
        self.play(FadeIn(gravity_emphasis, shift=UP))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(definition_line1),
            FadeOut(definition_line2),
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

        # Ground line
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=6)
        ground.shift(DOWN * 3.5)
        self.add(ground)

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
        fall_path = Line(ball.get_center(), ground.get_center() + UP * ball.radius) # Lands on ground
        
        # Create multiple gravity arrows along the path
        gravity_arrows_group = VGroup()
        num_arrows = 5
        for i in range(num_arrows):
            pos = fall_path.point_from_proportion((i+0.5)/num_arrows)
            arrow = Arrow(start=pos, end=pos + DOWN * 0.8, color=MAROON_E, buff=0, max_stroke_width_to_length_ratio=0.08)
            gravity_arrows_group.add(arrow)

        # Velocity vector to show acceleration
        velocity_vector = Arrow(ball.get_center(), ball.get_center(), color=BLUE_E, buff=0, max_stroke_width_to_length_ratio=0.08)
        v_label = MathTex("v", font_size=30, color=BLUE_E).next_to(velocity_vector, LEFT, buff=0.1)
        
        # Initial velocity is 0
        initial_v_y = 0
        g_val = 9.8 # m/s^2
        
        # Fix: Use ValueTracker for time
        time_tracker = ValueTracker(0)

        def update_velocity_vector(mob):
            t = time_tracker.get_value() # Get time from tracker
            current_v_y = initial_v_y - g_val * t # v = u + at
            
            # Scale for Manim arrow length (adjust factor as needed)
            arrow_length = abs(current_v_y) * 0.15 
            
            # Ensure arrow points downwards
            mob.set_points_by_ends(ball.get_center(), ball.get_center() + DOWN * arrow_length)
            v_label.next_to(mob, LEFT, buff=0.1)

        # Add ball and velocity vector to scene before animation
        self.add(ball, velocity_vector, v_label)
        velocity_vector.add_updater(update_velocity_vector)
        
        animation_duration = 2.5 # Match run_time
        self.play(
            ball.animate.move_to(fall_path.get_end()),
            LaggedStart(*[GrowArrow(arrow) for arrow in gravity_arrows_group]),
            time_tracker.animate.set_value(animation_duration), # Animate the time tracker
            run_time=animation_duration, rate_func=rate_functions.ease_in_sine
        )
        velocity_vector.remove_updater(update_velocity_vector)
        self.remove(velocity_vector, v_label) # Remove after animation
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
            FadeOut(constant_accel_text),
            FadeOut(ground) # Fade out the ground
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

        # Ground line (Consistent style)
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=6)
        ground.shift(DOWN * 3.5)
        self.add(ground)

        # Add faint vertical reference lines
        num_ref_lines = 10
        ref_lines = VGroup(*[
            DashedLine(
                np.array([x, -config.frame_height/2 + 0.5, 0]), 
                np.array([x, config.frame_height/2 - 0.5, 0]), 
                color=GRAY_C, stroke_width=1, dash_length=0.1
            )
            for x in np.linspace(-config.frame_width/2 + 1, config.frame_width/2 - 1, num_ref_lines)
        ])
        self.add(ref_lines)

        # Ball
        ball = Dot(color=RED_E, radius=0.15).move_to(LEFT * 5 + UP * 0.5)
        self.play(FadeIn(ball))

        # Horizontal velocity vector
        v_x_arrow = Arrow(start=ball.get_center(), end=ball.get_center() + RIGHT * 1.5, color=GREEN_E, buff=0)
        v_x_label = MathTex("v_x", font_size=40, color=GREEN_E).next_to(v_x_arrow, UP, buff=0.1)
        self.play(GrowArrow(v_x_arrow), Write(v_x_label))
        self.wait(0.5)

        # Make v_x_arrow an updater that stays with the ball
        def update_v_x_arrow_pos(mob):
            mob.set_points_by_ends(ball.get_center(), ball.get_center() + RIGHT * 1.5)
        
        v_x_arrow.add_updater(update_v_x_arrow_pos)
        v_x_label.add_updater(lambda m: m.next_to(v_x_arrow, UP, buff=0.1)) # Ensure label follows
        
        self.add(v_x_arrow, v_x_label) # Add updaters to scene
        
        self.play(
            ball.animate.shift(RIGHT * 10),
            run_time=5, rate_func=rate_functions.linear
        )
        
        v_x_arrow.remove_updater(update_v_x_arrow_pos)
        v_x_label.remove_updater(lambda m: m.next_to(v_x_arrow, UP, buff=0.1))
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
            FadeOut(no_force_text),
            FadeOut(ground),
            FadeOut(ref_lines) # Fade out reference lines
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

        # Ground/Reference Line
        ground_ref = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=2, stroke_opacity=0.5)
        ground_ref.shift(DOWN * 3) # Align with ball's initial y-position
        self.add(ground_ref)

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
        
        # Scale for Manim coordinates
        scale_factor = 0.3 # Adjust to fit screen

        # Path tracer
        path_tracer = TracedPath(ball.get_center, stroke_color=ORANGE, stroke_width=4)
        self.add(path_tracer)

        # Constant gravity indicator
        gravity_indicator = Arrow(start=ball.get_center() + RIGHT * 0.5, end=ball.get_center() + RIGHT * 0.5 + DOWN * 0.5, color=MAROON_E, buff=0, max_stroke_width_to_length_ratio=0.08)
        g_label_indicator = MathTex("g", font_size=25, color=MAROON_E).next_to(gravity_indicator, RIGHT, buff=0.1)
        
        # Max height marker - Fix: Use set_opacity()
        max_height_y_offset = (initial_v_y_mag**2 / (2*g)) * scale_factor
        max_height_marker_point = LEFT * 4 + DOWN * 3 + UP * max_height_y_offset
        max_height_marker = Dot(color=YELLOW_E, radius=0.08).set_opacity(0).move_to(max_height_marker_point)
        
        def update_ball_pos(mob):
            t = time_tracker.get_value()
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
            v_y_label.next_to(mob, LEFT, buff=0.1) # Keep label next to arrow

        def update_gravity_indicator(mob):
            mob.set_points_by_ends(ball.get_center() + RIGHT * 0.5, ball.get_center() + RIGHT * 0.5 + DOWN * 0.5)
            g_label_indicator.next_to(mob, RIGHT, buff=0.1)

        def update_max_height_marker(mob):
            t = time_tracker.get_value()
            # Check if current time is close to time to peak
            time_to_peak = initial_v_y_mag / g
            if abs(t - time_to_peak) < 0.1: # Close to peak (v_y approx 0)
                mob.set_opacity(1)
            else:
                mob.set_opacity(0)

        ball.add_updater(update_ball_pos)
        initial_v_y_arrow.add_updater(update_v_y_arrow)
        gravity_indicator.add_updater(update_gravity_indicator)
        g_label_indicator.add_updater(lambda m: m.next_to(gravity_indicator, RIGHT, buff=0.1))
        max_height_marker.add_updater(update_max_height_marker)

        self.add(ball, initial_v_y_arrow, gravity_indicator, g_label_indicator, max_height_marker) # Add updaters to scene
        self.play(time_tracker.animate.set_value(2 * initial_v_y_mag / g), run_time=4, rate_func=rate_functions.linear)
        
        ball.remove_updater(update_ball_pos)
        initial_v_y_arrow.remove_updater(update_v_y_arrow)
        gravity_indicator.remove_updater(update_gravity_indicator)
        g_label_indicator.remove_updater(lambda m: m.next_to(gravity_indicator, RIGHT, buff=0.1))
        max_height_marker.remove_updater(update_max_height_marker)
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
            FadeOut(gravity_effect_text),
            FadeOut(ground_ref),
            FadeOut(path_tracer),
            FadeOut(gravity_indicator),
            FadeOut(g_label_indicator),
            FadeOut(max_height_marker)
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

        # Ground (Consistent style)
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=6)
        ground.shift(DOWN * 3.5)
        self.add(ground)

        # Reference Grid
        grid = NumberPlane(
            x_range=[-8, 8, 1], y_range=[-4, 4, 1],
            x_length=config.frame_width, y_length=config.frame_height,
            background_line_style={"stroke_color": GRAY_C, "stroke_width": 1, "stroke_opacity": 0.4}
        ).add_coordinates()
        self.add(grid)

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

        # Parallelogram to show vector addition
        parallelogram_lines = VGroup(
            DashedLine(launch_point + RIGHT * initial_vx * scale_factor, launch_point + RIGHT * initial_vx * scale_factor + UP * initial_vy * scale_factor, color=GRAY_A, stroke_width=2),
            DashedLine(launch_point + UP * initial_vy * scale_factor, launch_point + RIGHT * initial_vx * scale_factor + UP * initial_vy * scale_factor, color=GRAY_A, stroke_width=2)
        )
        
        self.play(
            TransformFromCopy(v_total_arrow, v_x_arrow),
            TransformFromCopy(v_total_arrow, v_y_arrow),
            Write(v_x_label),
            Write(v_y_label),
            Create(parallelogram_lines) # Create the parallelogram
        )
        self.wait(0.5)
        self.play(FadeOut(parallelogram_lines)) # Fade out the parallelogram
        self.wait(0.5)

        # Time tracker for animation
        time_tracker = ValueTracker(0)
        g = 9.8 # m/s^2

        # Path tracer
        path_tracer = TracedPath(ball.get_center, stroke_color=ORANGE, stroke_width=4)
        self.add(path_tracer)

        # Calculate peak height and position
        max_height_y = (initial_vy**2 / (2*g)) * scale_factor
        time_to_peak = initial_vy / g
        peak_x_pos = launch_point[0] + initial_vx * time_to_peak * scale_factor
        peak_point_coords = np.array([peak_x_pos, launch_point[1] + max_height_y, 0])
        
        peak_marker = Dot(peak_point_coords, color=YELLOW_E, radius=0.08)
        peak_dashed_line = DashedLine(peak_point_coords, peak_point_coords[0] * RIGHT + ground.get_y() * UP, color=YELLOW_E, stroke_width=2)
        self.add(peak_marker, peak_dashed_line) # Add these to the scene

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
            # Visual Improvement: Adjust label positioning
            mob.next_to(v_total_arrow, UP, buff=0.1) # Generally above the arrow
            # Or, for more dynamic:
            # mob.next_to(v_total_arrow.get_tip(), v_total_arrow.get_vector(), buff=0.1)

        ball.add_updater(update_projectile)
        v_x_arrow.add_updater(update_v_x_arrow)
        v_y_arrow.add_updater(update_v_y_arrow)
        v_total_arrow.add_updater(update_v_total_arrow)
        v_x_label.add_updater(update_v_x_label)
        v_y_label.add_updater(update_v_y_label)
        v_total_label.add_updater(update_v_total_label)
        
        self.add(ball, v_x_arrow, v_y_arrow, v_total_arrow, v_x_label, v_y_label, v_total_label)

        # Determine total flight time
        flight_time = 2 * initial_vy / g
        
        # Camera movement updater
        initial_camera_center = self.camera.frame.get_center()
        def update_camera_frame(frame):
            target_x = ball.get_center()[0]
            # Limit camera movement to prevent going off-screen
            new_x = np.clip(target_x, initial_camera_center[0] - 2, initial_camera_center[0] + 2)
            frame.move_to(np.array([new_x, initial_camera_center[1], 0]))
            
        self.camera.frame.add_updater(update_camera_frame)
        # Fix: Removed self.add(self.camera.frame) as it's not needed
        # self.add(self.camera.frame) # Add camera frame to scene for updater to work

        self.play(time_tracker.animate.set_value(flight_time), run_time=5, rate_func=rate_functions.linear)
        
        ball.remove_updater(update_projectile)
        v_x_arrow.remove_updater(update_v_x_arrow)
        v_y_arrow.remove_updater(update_v_y_arrow)
        v_total_arrow.remove_updater(update_v_total_arrow)
        v_x_label.remove_updater(update_v_x_label)
        v_y_label.remove_updater(update_v_y_label)
        v_total_label.remove_updater(update_v_total_label)
        self.camera.frame.remove_updater(update_camera_frame)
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
            FadeOut(ground),
            FadeOut(grid),
            FadeOut(peak_marker),
            FadeOut(peak_dashed_line)
        )

class KeyConcepts(Scene):
    def construct(self):
        # Title
        title = Text("Key Concepts of Projectile Motion", font_size=50, color=BLUE_D).to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Ground (Consistent style)
        ground = Line(LEFT * config.frame_width / 2, RIGHT * config.frame_width / 2, color=GRAY_D, stroke_width=6)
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

        # Peak point dot
        peak_dot = Dot(peak_point, color=RED_E, radius=0.1)
        self.play(FadeIn(peak_dot))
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
        
        # Key concepts text - Corrected for layout and line breaking
        initial_velocity_text = Text("1. Initial Velocity (v₀) & Launch Angle (θ)", font_size=32, color=BLACK)
        max_height_text = Text("2. Maximum Height (H)", font_size=32, color=BLACK)
        range_text = Text("3. Range (R)", font_size=32, color=BLACK)
        conclusion_text = Text(
            "Understanding these components helps\npredict projectile trajectories.", # Visual Improvement: Added line break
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

        self.play(
            Write(initial_velocity_text),
            Flash(initial_velocity_group, flash_radius=0.8, line_stroke_width=3, color=YELLOW_E)
        )
        self.wait(1)

        # Maximum Height (H)
        max_height_line = DashedLine(peak_point, peak_point[0] * RIGHT + ground.get_y() * UP, color=RED_E)
        max_height_label = MathTex("H", font_size=40, color=RED_E).next_to(max_height_line, LEFT, buff=0.1)
        
        self.play(Create(max_height_line), Write(max_height_label))
        self.wait(1)

        self.play(
            Write(max_height_text),
            Flash(VGroup(max_height_line, max_height_label, peak_dot), flash_radius=0.8, line_stroke_width=3, color=YELLOW_E)
        )
        self.wait(1)

        # Range (R)
        range_line = DashedLine(launch_point, end_point, color=GREEN_E)
        range_label = MathTex("R", font_size=40, color=GREEN_E).next_to(range_line, DOWN, buff=0.1)
        
        self.play(Create(range_line), Write(range_label))
        self.wait(1)

        self.play(
            Write(range_text),
            Flash(VGroup(range_line, range_label), flash_radius=0.8, line_stroke_width=3, color=YELLOW_E)
        )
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
            FadeOut(conclusion_text),
            FadeOut(peak_dot) # Fade out peak dot
        )