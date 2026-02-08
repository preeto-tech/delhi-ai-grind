from manim import *

class Intro(Scene):
    def construct(self):
        title = Text("The Pythagorean Theorem", font_size=60, color=BLUE).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        statement = Tex(r"For a right triangle with sides $a$, $b$, and hypotenuse $c$:", color=WHITE).scale(0.7)
        equation = MathTex(r"a^2 + b^2 = c^2", color=YELLOW).scale(0.7)
        group = VGroup(statement, equation).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.play(FadeIn(statement))
        self.wait(1)
        self.play(Transform(statement, equation))
        self.wait(2)

        # Highlight a^2, b^2, c^2
        a_squared = equation[0][0:2]
        b_squared = equation[0][3:5]
        c_squared = equation[0][6:8]

        self.play(
            a_squared.animate.set_color(GREEN),
            b_squared.animate.set_color(RED),
            c_squared.animate.set_color(ORANGE),
        )
        self.wait(1)

        self.play(FadeOut(title), FadeOut(group))
        self.wait(0.5)

class VisualProof(Scene):
    def construct(self):
        title = Text("Visual Proof", font_size=60, color=BLUE).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        # Define the right triangle
        triangle = Polygon([0, 0, 0], [4, 0, 0], [4, 3, 0], color=BLUE)
        a_label = MathTex("a", color=WHITE).scale(0.6).move_to([2, -0.3, 0])
        b_label = MathTex("b", color=WHITE).scale(0.6).move_to([4.3, 1.5, 0])
        c_label = MathTex("c", color=WHITE).scale(0.6).move_to([2, 1.8, 0])

        self.play(GrowFromPoint(triangle, point=ORIGIN))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(1)

        # Create squares on each side
        a_square = Square(side_length=4, color=GREEN).move_to([2, -2, 0])
        b_square = Square(side_length=3, color=RED).move_to([6.5, 1.5, 0])
        c_square = Square(side_length=5, color=YELLOW).move_to([-2, 1.5, 0])

        a_square_label = MathTex("a^2", color=WHITE).scale(0.5).move_to(a_square.get_center())
        b_square_label = MathTex("b^2", color=WHITE).scale(0.5).move_to(b_square.get_center())
        c_square_label = MathTex("c^2", color=WHITE).scale(0.5).move_to(c_square.get_center())

        self.play(GrowFromEdge(a_square, DOWN), GrowFromEdge(b_square, RIGHT), GrowFromEdge(c_square, LEFT))
        self.play(Write(a_square_label), Write(b_square_label), Write(c_square_label))
        self.wait(2)

        # Rearrange squares to demonstrate the theorem
        group = VGroup(triangle, a_square, b_square, c_square, a_square_label, b_square_label, c_square_label, a_label, b_label, c_label)
        self.play(group.animate.scale(0.6).move_to([0, -0.5, 0]))
        self.wait(1)

        equation = MathTex("a^2 + b^2 = c^2", color=WHITE).scale(0.8).move_to([0, 2.5, 0])
        self.play(Write(equation))
        self.wait(1)

        # Highlight a^2 and b^2
        self.play(
            a_square.animate.set_color(ORANGE),
            b_square.animate.set_color(ORANGE),
        )
        self.wait(1)

        # Return to original colors
        self.play(
            a_square.animate.set_color(GREEN),
            b_square.animate.set_color(RED),
        )
        self.wait(1)

        self.play(FadeOut(title), FadeOut(group), FadeOut(equation))
        self.wait(0.5)

class AlternativeVisualProof(Scene):
    def construct(self):
        title = Text("Alternative Visual Proof", font_size=60, color=BLUE).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        # Create a square
        square = Square(side_length=5, color=WHITE).move_to(ORIGIN)
        a = 2
        b = 3

        # Draw four right triangles inside the square
        triangle1 = Polygon([0, 2.5, 0], [2.5, 2.5, 0], [0, -2.5, 0], color=BLUE)
        triangle2 = Polygon([2.5, 0, 0], [2.5, 2.5, 0], [-2.5, 0, 0], color=BLUE)
        triangle3 = Polygon([0, -2.5, 0], [-2.5, -2.5, 0], [0, 2.5, 0], color=BLUE)
        triangle4 = Polygon([-2.5, 0, 0], [-2.5, -2.5, 0], [2.5, 0, 0], color=BLUE)

        self.play(Create(square))

        # Animate triangles being "cut out"
        self.play(*[Create(triangle) for triangle in [triangle1, triangle2, triangle3, triangle4]])
        self.wait(1)

        # Create the inner square
        inner_square = Square(side_length=2.5, color=YELLOW).rotate(PI/4).move_to(ORIGIN)
        self.play(Create(inner_square))
        self.wait(1)

        # Add labels
        a_label = MathTex("a", color=WHITE).scale(0.5).move_to([1.25, 1.25, 0])
        b_label = MathTex("b", color=WHITE).scale(0.5).move_to([-1.25, 1.25, 0])
        c_label = MathTex("c", color=WHITE).scale(0.5).move_to([1.7, 0, 0])

        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(1)

        # Add equation
        equation = MathTex("a^2 + b^2 = c^2", color=WHITE).scale(0.8).move_to([0, 2.5, 0])
        self.play(Write(equation))
        self.wait(3)

        group = VGroup(square, triangle1, triangle2, triangle3, triangle4, inner_square, a_label, b_label, c_label)
        self.play(FadeOut(title), FadeOut(group), FadeOut(equation))
        self.wait(0.5)

class Conclusion(Scene):
    def construct(self):
        title = Text("Conclusion", font_size=60, color=BLUE).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        summary = Tex("The Pythagorean theorem is a ", "fundamental concept", " in geometry.", color=WHITE).scale(0.7).move_to([0, 0, 0])
        summary[1].set_color(YELLOW)
        self.play(Write(summary))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(summary))
        self.wait(1)