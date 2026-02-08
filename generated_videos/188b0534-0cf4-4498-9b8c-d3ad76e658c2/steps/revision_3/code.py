from manim import *

class Intro(Scene):
    def construct(self):
        title = Tex("Pythagorean Theorem", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_color=BLACK, fill_opacity=0.3).move_to(title.get_center())
        self.add(title_bg)
        self.play(Write(title, run_time=1.5))

        intro_text = VGroup(
            Tex("In a right-angled triangle,").scale(0.6),
            Tex("the square of the hypotenuse").scale(0.6),
            Tex("is equal to the sum of the squares").scale(0.6),
            Tex("of the other two sides.").scale(0.6)
        ).arrange(DOWN, buff=0.4)
        
        for i, line in enumerate(intro_text):
            self.play(Write(line), run_time=1)
            if i == 0:
                self.play(Indicate(line[3:17], color=YELLOW, scale_factor=1.2, run_time=0.5))
            elif i == 1:
                self.play(Indicate(line[3:21], color=YELLOW, scale_factor=1.2, run_time=0.5))
            elif i == 2:
                self.play(Indicate(line[0:16], color=YELLOW, scale_factor=1.2, run_time=0.5))
            self.wait(0.5)
        self.wait(1)
        self.play(FadeOut(intro_text, title, title_bg))
        self.wait(0.5)

class RightAngledTriangle(Scene):
    def construct(self):
        title = Tex("Right-Angled Triangle", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_color=BLACK, fill_opacity=0.3).move_to(title.get_center())
        self.add(title_bg)
        self.play(Write(title, run_time=1.5))

        triangle = Polygon([0, 0, 0], [4, 0, 0], [4, 3, 0], fill_color=GREEN, fill_opacity=0.5, stroke_color=WHITE)

        # Animate triangle creation
        a_line = Line([0, 0, 0], [4, 0, 0])
        b_line = Line([4, 0, 0], [4, 3, 0])
        c_line = Line([4, 3, 0], [0, 0, 0])

        self.play(GrowFromPoint(a_line, a_line.get_start()), Rotate(triangle, angle=0.1*DEGREES), run_time=0.7) # Add rotation
        self.play(GrowFromPoint(b_line, b_line.get_start()), Rotate(triangle, angle=-0.1*DEGREES), run_time=0.7) # Add rotation
        self.play(GrowFromPoint(c_line, c_line.get_start()), Rotate(triangle, angle=0.1*DEGREES), run_time=0.7) # Add rotation
        self.play(triangle.animate.set_fill(GREEN, opacity=0.5), run_time=0.5)

        # Corrected RightAngle initialization
        line1 = Line(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(DOWN + LEFT))
        line2 = Line(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(UP + RIGHT))
        right_angle = RightAngle(line1, line2, quadrant=(-1, 1), color=YELLOW)

        self.play(Create(right_angle), run_time=0.7)
        self.play(right_angle.animate.scale(1.1).scale(1/1.1), run_time=0.3)
        self.play(right_angle.animate.scale(1.2).scale(1/1.2), run_time=0.3)

        labels = VGroup(
            Tex("a", color=RED).scale(0.6).next_to(a_line, DOWN),
            Tex("b", color=ORANGE).scale(0.6).next_to(b_line, RIGHT),
            Tex("c", color=PURPLE).scale(0.6).next_to(c_line, UP)
        )

        a_arrow = Arrow(a_line.get_start(), a_line.get_end(), buff=0.2, color=RED) # Increased buff
        b_arrow = Arrow(b_line.get_start(), b_line.get_end(), buff=0.2, color=ORANGE) # Increased buff
        c_arrow = Arrow(c_line.get_start(), c_line.get_end(), buff=0.2, color=PURPLE) # Increased buff

        self.play(Write(labels[0]), Create(a_arrow), run_time=0.5)
        self.play(Write(labels[1]), Create(b_arrow), run_time=0.5)
        self.play(Write(labels[2]), Create(c_arrow), run_time=0.5)
        self.wait(1)

        sides_text = VGroup(
            Tex("a = Base", color=RED).scale(0.6),
            Tex("b = Height", color=ORANGE).scale(0.6),
            Tex("c = Hypotenuse", color=PURPLE).scale(0.6)
        ).arrange(DOWN, buff=0.4).to_edge(LEFT, buff=1)

        self.play(Transform(labels[0].copy(), sides_text[0]), run_time=0.7)
        self.play(Indicate(a_line, color=RED, scale_factor=1.2, run_time=0.5)) # Highlight base
        self.play(Transform(labels[1].copy(), sides_text[1]), run_time=0.7)
        self.play(Indicate(b_line, color=ORANGE, scale_factor=1.2, run_time=0.5)) # Highlight height
        self.play(Transform(labels[2].copy(), sides_text[2]), run_time=0.7)
        self.play(Indicate(c_line, color=PURPLE, scale_factor=1.2, run_time=0.5)) # Highlight hypotenuse

        self.wait(2)
        self.play(FadeOut(triangle, right_angle, labels, a_arrow, b_arrow, c_arrow, sides_text, title, title_bg))
        self.wait(0.5)

class TheoremExplanation(Scene):
    def construct(self):
        title = Tex("Pythagorean Theorem: $a^2 + b^2 = c^2$", color=BLUE).to_edge(UP, buff=0.5).scale(0.8)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_color=BLACK, fill_opacity=0.3).move_to(title.get_center())
        self.add(title_bg)
        self.play(Write(title, run_time=1.5))

        equation = MathTex("a^2", "+", "b^2", "=", "c^2").scale(0.7).move_to([0, 2, 0])
        equation[0].set_color(RED)
        equation[2].set_color(ORANGE)
        equation[4].set_color(PURPLE)

        a_square = Square(side_length=2, color=RED, fill_color=RED, fill_opacity=0.5).move_to([-3, -1.5, 0])
        b_square = Square(side_length=1.5, color=ORANGE, fill_color=ORANGE, fill_opacity=0.5).move_to([-3 + 2/2 + 1.5/2, 1.5/2 - 2/2, 0])
        c_square = Square(side_length=2.5, color=PURPLE, fill_color=PURPLE, fill_opacity=0.5).move_to([3, 0, 0])

        a_label = Tex("$a^2$", color=RED).scale(0.6).move_to(a_square.get_center())
        b_label = Tex("$b^2$", color=ORANGE).scale(0.6).move_to(b_square.get_center())
        c_label = Tex("$c^2$", color=PURPLE).scale(0.6).move_to(c_square.get_center())

        self.play(GrowFromCenter(a_square), Write(a_label), Write(equation[0]), run_time=1)
        self.play(GrowFromCenter(b_square), Write(b_label), Write(equation[2]), run_time=1)
        self.play(GrowFromCenter(c_square), Write(c_label), Write(equation[4]), run_time=1)
        self.play(Write(equation[1]), Write(equation[3]), run_time=0.5)
        self.wait(1)

        # Visual Proof Animation - Dissection and Rearrangement
        group_a = VGroup(*[Square(side_length=a_square.side_length/2, fill_color=RED, fill_opacity=0.5, color=RED) for _ in range(4)]).arrange_in_grid(2, 2, buff=0)
        group_a.move_to(a_square.get_center())

        group_b = VGroup(*[Square(side_length=b_square.side_length, fill_color=ORANGE, fill_opacity=0.5, color=ORANGE)])
        group_b.move_to(b_square.get_center())

        self.play(Transform(a_square, group_a), Transform(b_square, group_b), run_time=1.5)
        self.wait(1)

        target_positions_a = [
            c_square.get_center() + 0.7*UP + 0.7*LEFT,
            c_square.get_center() + 0.7*UP + 0.7*RIGHT,
            c_square.get_center() + 0.7*DOWN + 0.7*LEFT,
            c_square.get_center() + 0.7*DOWN + 0.7*RIGHT
        ]

        target_positions_b = [c_square.get_center()]

        animations = [group_a[i].animate.move_to(target_positions_a[i]).rotate(0.2*DEGREES) for i in range(4)] # Added rotation
        animations += [group_b.animate.move_to(target_positions_b[0]).rotate(-0.2*DEGREES)] # Added rotation

        self.play(*animations, run_time=2)
        self.wait(2)

        self.play(FadeOut(group_a, group_b, c_square, a_label, b_label, c_label, equation, title, title_bg))
        self.wait(0.5)

class Example(Scene):
    def construct(self):
        title = Tex("Example", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_color=BLACK, fill_opacity=0.3).move_to(title.get_center())
        self.add(title_bg)
        self.play(Write(title, run_time=1.5))

        triangle = Polygon([0, 0, 0], [4, 0, 0], [4, 3, 0], fill_color=GREEN, fill_opacity=0.5, stroke_color=WHITE)

        # Animate triangle creation
        a_line = Line([0, 0, 0], [4, 0, 0])
        b_line = Line([4, 0, 0], [4, 3, 0])
        c_line = Line([4, 3, 0], [0, 0, 0])

        self.play(Create(a_line), run_time=0.7)
        self.play(Create(b_line), run_time=0.7)
        self.play(Create(c_line), run_time=0.7)
        self.play(triangle.animate.set_fill(GREEN, opacity=0.5), run_time=0.5)

        # Corrected RightAngle initialization
        line1 = Line(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(DOWN + LEFT))
        line2 = Line(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(UP + RIGHT))
        right_angle = RightAngle(line1, line2, quadrant=(-1, 1), color=YELLOW)

        self.play(Create(right_angle), run_time=0.7)
        self.play(right_angle.animate.scale(1.1).scale(1/1.1), run_time=0.3)

        a_val = 4
        b_val = 3
        c_val = 5

        labels = VGroup(
            Tex("a", color=RED).scale(0.6).next_to(a_line, DOWN),
            Tex("b", color=ORANGE).scale(0.6).next_to(b_line, RIGHT),
            Tex("c", color=PURPLE).scale(0.6).next_to(c_line, UP)
        )

        a_val_label = Tex(str(a_val), color=RED).scale(0.6).next_to(a_line, DOWN)
        b_val_label = Tex(str(b_val), color=ORANGE).scale(0.6).next_to(b_line, RIGHT)
        c_val_label = Tex(str(c_val), color=PURPLE).scale(0.6).next_to(c_line, UP)
        labels_values = VGroup(a_val_label, b_val_label, c_val_label)

        a_text = Tex("a = " + str(a_val), color=RED).scale(0.6)
        b_text = Tex("b = " + str(b_val), color=ORANGE).scale(0.6)
        c_text = Tex("c = ?", color=PURPLE).scale(0.6)

        values = VGroup(a_text, b_text, c_text).arrange(DOWN, buff=0.4).to_edge(LEFT, buff=1)

        a_arrow = Arrow(a_line.get_start(), a_line.get_end(), buff=0.1, color=RED)
        b_arrow = Arrow(b_line.get_start(), b_line.get_end(), buff=0.1, color=ORANGE)
        c_arrow = Arrow(c_line.get_start(), c_line.get_end(), buff=0.1, color=PURPLE)

        self.play(Write(labels[0]), Create(a_arrow), run_time=0.5)
        self.play(Write(labels[1]), Create(b_arrow), run_time=0.5)
        self.play(Write(labels[2]), Create(c_arrow), run_time=0.5)
        self.wait(0.5)

        self.play(TransformMatchingTex(labels, labels_values), run_time=1)

        self.play(Write(values[0]), run_time=0.7)
        self.play(Write(values[1]), run_time=0.7)
        self.play(Write(values[2]), run_time=0.7)
        self.wait(1)

        equation = MathTex("a^2", "+", "b^2", "=", "c^2").scale(0.7).move_to([0, 2, 0])
        equation[0].set_color(RED)
        equation[2].set_color(ORANGE)
        equation[4].set_color(PURPLE)
        self.play(Write(equation), run_time=1)
        self.wait(0.5)

        substitute = MathTex(str(a_val) + "^2", "+", str(b_val) + "^2", "=", "c^2").scale(0.7).next_to(equation, DOWN, buff=0.5)
        substitute[0].set_color(RED)
        substitute[2].set_color(ORANGE)
        substitute[4].set_color(PURPLE)
        self.play(TransformMatchingTex(equation.copy(), substitute), run_time=1)
        self.wait(0.5)

        # Highlight a and b during calculation
        self.play(
            Indicate(substitute[0], color=RED),
            Indicate(substitute[2], color=ORANGE)
        )

        calculate = MathTex(str(a_val**2), "+", str(b_val**2), "=", "c^2").scale(0.7).next_to(substitute, DOWN, buff=0.5)
        calculate[0].set_color(RED)
        calculate[2].set_color(ORANGE)
        calculate[4].set_color(PURPLE)
        self.play(TransformMatchingTex(substitute.copy(), calculate), run_time=1)
        self.wait(0.5)

        add = MathTex(str(a_val**2 + b_val**2), "=", "c^2").scale(0.7).next_to(calculate, DOWN, buff=0.5)
        add[0].set_color(YELLOW)
        add[2].set_color(PURPLE)
        self.play(TransformMatchingTex(calculate.copy(), add), run_time=1)
        self.wait(0.5)

        sqrt = MathTex("c", "=", "\\sqrt{" + str(a_val**2 + b_val**2) + "}").scale(0.7).next_to(add, DOWN, buff=0.5)
        sqrt[0].set_color(PURPLE)
        self.play(TransformMatchingTex(add.copy(), sqrt), run_time=1)
        self.wait(0.5)

        answer = MathTex("c", "=", str(c_val)).scale(0.7).next_to(sqrt, DOWN, buff=0.5)
        answer[0].set_color(PURPLE)
        self.play(TransformMatchingTex(sqrt.copy(), answer), run_time=1)
        self.wait(1)

        c_text_final = Tex("c = " + str(c_val), color=PURPLE).scale(0.6)
        c_text_final.move_to(c_text.get_center())
        self.play(Transform(c_text, c_text_final), run_time=1)
        self.play(Indicate(labels_values[2], color=PURPLE, scale_factor=1.2, run_time=0.5))

        c_val_label_final = Tex(str(c_val), color=PURPLE).scale(0.6).next_to(c_line, UP)
        self.play(Transform(labels_values[2], c_val_label_final), run_time=1)
        self.wait(2)

        self.play(FadeOut(triangle, right_angle, labels_values, a_arrow, b_arrow, c_arrow, values, equation, substitute, calculate, add, sqrt, answer, title, title_bg))
        self.wait(0.5)

class Conclusion(Scene):
    def construct(self):
        title = Tex("Conclusion", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.2, color=BLACK, fill_color=BLACK, fill_opacity=0.3).move_to(title.get_center())
        self.add(title_bg)
        self.play(Write(title, run_time=1.5))

        conclusion_text = VGroup(
            Tex("The Pythagorean Theorem is a fundamental concept").scale(0.6),
            Tex("in geometry and has numerous applications").scale(0.6),
            Tex("in various fields such as engineering,").scale(0.6),
            Tex("navigation, and computer graphics.").scale(0.6)
        ).arrange(DOWN, buff=0.4)

        rect = SurroundingRectangle(conclusion_text, color=GRAY, fill_color=BLACK, fill_opacity=0.3)
        self.play(Create(rect))

        for i, line in enumerate(conclusion_text):
            self.play(Write(line), run_time=1)
            self.wait(0.5)

        self.wait(3)
        self.play(FadeOut(conclusion_text, rect, title, title_bg))
        self.wait(0.5)

class Outro(Scene):
    def construct(self):
        text = Tex("Thanks for watching!", color=GREEN).scale(0.8)
        self.play(Write(text))
        self.wait(1)
        self.play(FadeOut(text))

        name = Tex("Made by: Your Name/Channel", color=YELLOW).scale(0.6)
        self.play(Write(name))
        self.wait(1)

        cta = Tex("Like and subscribe for more!", color=BLUE).scale(0.7)
        self.play(Write(cta))
        self.wait(2)
        self.play(FadeOut(name, cta))