from manim import *

class Intro(Scene):
    def construct(self):
        title = Tex("Pythagorean Theorem", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        self.play(Write(title))

        intro_text = VGroup(
            Tex("In a right-angled triangle,").scale(0.6),
            Tex("the square of the hypotenuse").scale(0.6),
            Tex("is equal to the sum of the squares").scale(0.6),
            Tex("of the other two sides.").scale(0.6)
        ).arrange(DOWN, buff=0.4)
        
        self.play(Write(intro_text))
        self.wait(3)
        self.play(FadeOut(intro_text))
        self.wait(1)

class RightAngledTriangle(Scene):
    def construct(self):
        title = Tex("Right-Angled Triangle", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        self.play(Write(title))

        triangle = Polygon([0, 0, 0], [4, 0, 0], [4, 3, 0], fill_color=GREEN, fill_opacity=0.5, stroke_color=WHITE)
        right_angle = RightAngle(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(DOWN + LEFT), triangle.get_corner(UP + RIGHT), quadrant=(-1, 1), color=YELLOW)

        labels = VGroup(
            Tex("a", color=RED).scale(0.6).next_to(Line([0, 0, 0], [4, 0, 0]), DOWN),
            Tex("b", color=ORANGE).scale(0.6).next_to(Line([4, 0, 0], [4, 3, 0]), RIGHT),
            Tex("c", color=PURPLE).scale(0.6).next_to(Line([0, 0, 0], [4, 3, 0]), UP)
        )

        self.play(Create(triangle), Create(right_angle))
        self.play(Write(labels))
        self.wait(2)

        sides_text = VGroup(
            Tex("a = Base", color=RED).scale(0.6),
            Tex("b = Height", color=ORANGE).scale(0.6),
            Tex("c = Hypotenuse", color=PURPLE).scale(0.6)
        ).arrange(DOWN, buff=0.4).to_edge(LEFT, buff=1)
        self.play(Write(sides_text))
        self.wait(3)
        self.play(FadeOut(triangle, right_angle, labels, sides_text))
        self.wait(1)

class TheoremExplanation(Scene):
    def construct(self):
        title = Tex("Pythagorean Theorem: $a^2 + b^2 = c^2$", color=BLUE).to_edge(UP, buff=0.5).scale(0.8)
        self.play(Write(title))

        a_square = Square(side_length=2, color=RED, fill_color=RED, fill_opacity=0.5).move_to([-3, -1.5, 0])
        b_square = Square(side_length=1.5, color=ORANGE, fill_color=ORANGE, fill_opacity=0.5).move_to([-3 + 2/2 + 1.5/2, 1.5/2 - 2/2, 0])
        c_square = Square(side_length=2.5, color=PURPLE, fill_color=PURPLE, fill_opacity=0.5).move_to([3, 0, 0])

        a_label = Tex("$a^2$", color=RED).scale(0.6).move_to(a_square.get_center())
        b_label = Tex("$b^2$", color=ORANGE).scale(0.6).move_to(b_square.get_center())
        c_label = Tex("$c^2$", color=PURPLE).scale(0.6).move_to(c_square.get_center())

        self.play(Create(a_square), Write(a_label))
        self.play(Create(b_square), Write(b_label))
        self.play(Create(c_square), Write(c_label))
        self.wait(2)

        equation = MathTex("a^2", "+", "b^2", "=", "c^2").scale(0.7).move_to([0, 2, 0])
        equation[0].set_color(RED)
        equation[2].set_color(ORANGE)
        equation[4].set_color(PURPLE)

        self.play(Write(equation))
        self.wait(3)

        # Animation to show a^2 + b^2 = c^2 visually (optional, can be complex)
        self.play(
            a_square.animate.move_to(c_square.get_center() + 0.7*UP + 0.7*LEFT),
            b_square.animate.move_to(c_square.get_center() + 0.7*DOWN + 0.7*RIGHT)
        )
        self.wait(3)

        self.play(FadeOut(a_square, b_square, c_square, a_label, b_label, c_label, equation))
        self.wait(1)

class Example(Scene):
    def construct(self):
        title = Tex("Example", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        self.play(Write(title))

        triangle = Polygon([0, 0, 0], [4, 0, 0], [4, 3, 0], fill_color=GREEN, fill_opacity=0.5, stroke_color=WHITE)
        right_angle = RightAngle(triangle.get_corner(DOWN + RIGHT), triangle.get_corner(DOWN + LEFT), triangle.get_corner(UP + RIGHT), quadrant=(-1, 1), color=YELLOW)

        a_val = 4
        b_val = 3
        c_val = 5

        labels = VGroup(
            Tex(str(a_val), color=RED).scale(0.6).next_to(Line([0, 0, 0], [4, 0, 0]), DOWN),
            Tex(str(b_val), color=ORANGE).scale(0.6).next_to(Line([4, 0, 0], [4, 3, 0]), RIGHT),
            Tex(str(c_val), color=PURPLE).scale(0.6).next_to(Line([0, 0, 0], [4, 3, 0]), UP)
        )

        a_text = Tex("a = " + str(a_val), color=RED).scale(0.6)
        b_text = Tex("b = " + str(b_val), color=ORANGE).scale(0.6)
        c_text = Tex("c = ?", color=PURPLE).scale(0.6)

        values = VGroup(a_text, b_text, c_text).arrange(DOWN, buff=0.4).to_edge(LEFT, buff=1)

        self.play(Create(triangle), Create(right_angle))
        self.play(Write(labels))
        self.play(Write(values))
        self.wait(2)

        equation = MathTex("a^2", "+", "b^2", "=", "c^2").scale(0.7).move_to([0, 2, 0])
        equation[0].set_color(RED)
        equation[2].set_color(ORANGE)
        equation[4].set_color(PURPLE)
        self.play(Write(equation))
        self.wait(1)

        substitute = MathTex(str(a_val) + "^2", "+", str(b_val) + "^2", "=", "c^2").scale(0.7).next_to(equation, DOWN, buff=0.5)
        substitute[0].set_color(RED)
        substitute[2].set_color(ORANGE)
        substitute[4].set_color(PURPLE)
        self.play(Write(substitute))
        self.wait(1)

        calculate = MathTex(str(a_val**2), "+", str(b_val**2), "=", "c^2").scale(0.7).next_to(substitute, DOWN, buff=0.5)
        calculate[0].set_color(RED)
        calculate[2].set_color(ORANGE)
        calculate[4].set_color(PURPLE)
        self.play(Write(calculate))
        self.wait(1)

        add = MathTex(str(a_val**2 + b_val**2), "=", "c^2").scale(0.7).next_to(calculate, DOWN, buff=0.5)
        add[0].set_color(YELLOW)
        add[2].set_color(PURPLE)
        self.play(Write(add))
        self.wait(1)

        sqrt = MathTex("c", "=", "\\sqrt{" + str(a_val**2 + b_val**2) + "}").scale(0.7).next_to(add, DOWN, buff=0.5)
        sqrt[0].set_color(PURPLE)
        self.play(Write(sqrt))
        self.wait(1)

        answer = MathTex("c", "=", str(c_val)).scale(0.7).next_to(sqrt, DOWN, buff=0.5)
        answer[0].set_color(PURPLE)
        self.play(Write(answer))
        self.wait(2)

        c_text_final = Tex("c = " + str(c_val), color=PURPLE).scale(0.6)
        c_text_final.move_to(c_text.get_center())
        self.play(Transform(c_text, c_text_final))
        self.wait(3)

        self.play(FadeOut(triangle, right_angle, labels, values, equation, substitute, calculate, add, sqrt, answer))
        self.wait(1)

class Conclusion(Scene):
    def construct(self):
        title = Tex("Conclusion", color=BLUE).to_edge(UP, buff=0.5).scale(0.9)
        self.play(Write(title))

        conclusion_text = VGroup(
            Tex("The Pythagorean Theorem is a fundamental concept").scale(0.6),
            Tex("in geometry and has numerous applications").scale(0.6),
            Tex("in various fields such as engineering,").scale(0.6),
            Tex("navigation, and computer graphics.").scale(0.6)
        ).arrange(DOWN, buff=0.4)

        self.play(Write(conclusion_text))
        self.wait(5)
        self.play(FadeOut(conclusion_text))
        self.wait(1)