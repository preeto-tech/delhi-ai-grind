from manim import *

class PythagoreanTheorem(Scene):
    def construct(self):
        # Title
        title = Text("Pythagorean Theorem", font_size=48).to_edge(UP, buff=0.5)
        
        # Introduction
        intro_text = Text("The Pythagorean Theorem states that in a right triangle,\n"
                          "the square of the length of the hypotenuse (c) is equal to\n"
                          "the sum of the squares of the lengths of the other two sides (a and b).\n"
                          "We can write this as \(a^2 + b^2 = c^2\).").scale(0.8)  # Increased scale for better readability
        intro_text.next_to(title, DOWN, buff=1)

        # Right Triangle
        triangle = Polygon([-2, -2, 0], [2, -2, 0], [0, 2, 0], color=BLUE)
        a_label = Tex(r"$a$", color=YELLOW).next_to(triangle, LEFT, buff=0.1)
        b_label = Tex(r"$b$", color=YELLOW).next_to(triangle, DOWN, buff=0.1)
        c_label = Tex(r"$c$", color=YELLOW).next_to(triangle, RIGHT, buff=0.1)

        # Squares on Sides
        square_a = Square(side_length=1, color=RED).shift([-2, -2, 0])
        square_b = Square(side_length=1, color=GREEN).shift([0, -2, 0])
        square_c = Square(side_length=1.414, color=BLUE).shift([0, 0, 0])

        # Formula
        formula = MathTex(r"a^2 + b^2 = c^2").scale(1.7).to_edge(DOWN, buff=1)  # Slightly larger scale for clarity

        # Animation sequence
        self.play(Create(title))
        self.wait(1)
        self.play(FadeIn(intro_text))
        self.wait(2)
        self.play(Create(triangle), Write(a_label), Write(b_label), Write(c_label))
        self.wait(1)
        self.play(Create(square_a), Create(square_b), Create(square_c))
        self.wait(1)
        self.play(Transform(intro_text, formula))
        self.wait(2)

        # Fade out
        self.play(FadeOut(VGroup(title, intro_text, triangle, a_label, b_label, c_label, square_a, square_b, square_c, formula)))

if __name__ == "__main__":
    configure_frame(frame_width=1920, frame_height=1080)
    PythagoreanTheorem().render()