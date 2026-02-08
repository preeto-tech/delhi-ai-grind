from manim import *

class PythagoreanTheorem(Scene):
    def construct(self):
        # Title
        title = Text("Pythagorean Theorem", font_size=48)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        # Right Triangle
        triangle = Polygon([0, 0, 0], [4, 0, 0], [0, 3, 0], color=BLUE)
        a_label = Tex("a", font_size=24).move_to([2, -0.4, 0])
        b_label = Tex("b", font_size=24).move_to([-0.4, 1.5, 0])
        c_label = Tex("c", font_size=24).move_to([2, 1.5, 0])

        right_angle = RightAngle(triangle.get_corner(UR), triangle.get_corner(DR), triangle.get_corner(DL), color=YELLOW, stroke_width=2)

        triangle_group = VGroup(triangle, a_label, b_label, c_label, right_angle).scale(0.7).move_to(LEFT * 3)

        self.play(Create(triangle), Write(a_label), Write(b_label), Write(c_label), Create(right_angle))
        self.wait(1)

        # Squares
        a_square = Square(side_length=4, color=GREEN).move_to([6, -2, 0])
        a_square.set_width(triangle.get_width())
        a_square.move_to([triangle.get_center()[0] + triangle.get_width()/2, triangle.get_center()[1] - triangle.get_height()/2, 0])

        b_square = Square(side_length=3, color=RED).move_to([6, 2, 0])
        b_square.set_height(triangle.get_height())
        b_square.move_to([triangle.get_center()[0] - triangle.get_width()/2, triangle.get_center()[1] + triangle.get_height()/2, 0])

        c_square = Square(side_length=5, color=ORANGE).move_to([6, 0, 0])
        c_square.set_width(np.sqrt(triangle.get_width()**2 + triangle.get_height()**2))
        c_square.rotate(np.arctan(triangle.get_height()/triangle.get_width()))
        c_square.move_to(triangle.get_center())

        a_square_label = Tex("a²", font_size=24).move_to(a_square.get_center())
        b_square_label = Tex("b²", font_size=24).move_to(b_square.get_center())
        c_square_label = Tex("c²", font_size=24).move_to(c_square.get_center())

        squares_group = VGroup(a_square, b_square, c_square, a_square_label, b_square_label, c_square_label).scale(0.7).move_to(RIGHT * 3)

        self.play(Create(a_square), Write(a_square_label))
        self.play(Create(b_square), Write(b_square_label))
        self.play(Create(c_square), Write(c_square_label))
        self.wait(1)

        # Formula
        formula = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=48).scale(0.7).move_to(DOWN * 2)
        formula[0].set_color(GREEN)
        formula[2].set_color(RED)
        formula[4].set_color(ORANGE)

        self.play(Write(formula))
        self.wait(2)

        # Explanation
        explanation = Text("The area of the square on the hypotenuse is equal to the sum of the areas of the squares on the other two sides.", font_size=24).scale(0.7).move_to(DOWN * 3)
        self.play(Write(explanation))
        self.wait(3)

        self.play(FadeOut(title, triangle_group, squares_group, formula, explanation))
        self.wait(1)