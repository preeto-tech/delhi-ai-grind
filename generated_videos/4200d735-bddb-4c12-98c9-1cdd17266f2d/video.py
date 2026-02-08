from manim import *

class IntroScene(Scene):
    def construct(self):
        title = Text("Prime Numbers Explained", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        definition = VGroup(
            Text("A prime number is a whole number greater than 1,", font_size=24),
            Text("that has only two divisors: 1 and itself.", font_size=24)
        ).arrange(DOWN, buff=0.5).scale(0.7)
        self.play(Write(definition))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(definition))
        self.wait(1)

class ExampleScene(Scene):
    def construct(self):
        title = Text("Examples of Prime Numbers", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        examples = VGroup(
            Text("2, 3, 5, 7, 11, 13, 17, 19, 23, 29, ...", font_size=36)
        ).scale(0.7)
        self.play(Write(examples))
        self.wait(3)

        non_examples = VGroup(
            Text("Examples of Non-Prime Numbers:", font_size=24),
            Text("4, 6, 8, 9, 10, 12, 14, 15, 16, 18, ...", font_size=24)
        ).arrange(DOWN, buff=0.5).scale(0.7)
        self.play(Write(non_examples))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(examples), FadeOut(non_examples))
        self.wait(1)

class DivisibilityScene(Scene):
    def construct(self):
        title = Text("Understanding Divisibility", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        number = Tex("Consider the number ", "6").scale(0.7)
        self.play(Write(number))
        self.wait(1)

        divisors = VGroup(
            Text("Divisors of 6: 1, 2, 3, 6", font_size=24)
        ).scale(0.7)
        self.play(Write(divisors))
        self.wait(2)

        prime_example = Tex("Consider the number ", "7").scale(0.7)
        self.play(Transform(number, prime_example))
        self.wait(1)

        prime_divisors = VGroup(
            Text("Divisors of 7: 1, 7", font_size=24)
        ).scale(0.7)
        self.play(Transform(divisors, prime_divisors))
        self.wait(3)

        self.play(FadeOut(title), FadeOut(number), FadeOut(divisors))
        self.wait(1)

class SieveScene(Scene):
    def construct(self):
        title = Text("Sieve of Eratosthenes", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        numbers = list(range(2, 31))
        number_objects = [Text(str(num), font_size=24) for num in numbers]
        grid = VGroup(*number_objects).arrange_in_grid(rows=3, cols=10, buff=(0.5,0.5)).scale(0.6)
        self.play(Write(grid))
        self.wait(1)

        # Cross out multiples of 2
        for i in range(numbers.index(4), len(numbers), 2):
            if numbers[i] != 0:
                line = Line(number_objects[i].get_corner(UL), number_objects[i].get_corner(LR), color=RED)
                self.play(Create(line), run_time=0.2)
                numbers[i] = 0
                self.wait(0.1)

        # Cross out multiples of 3
        for i in range(numbers.index(9), len(numbers), 3):
            if numbers[i] != 0:
                line = Line(number_objects[i].get_corner(UL), number_objects[i].get_corner(LR), color=RED)
                self.play(Create(line), run_time=0.2)
                numbers[i] = 0
                self.wait(0.1)

        # Cross out multiples of 5
        for i in range(numbers.index(25), len(numbers), 5):
            if numbers[i] != 0:
                line = Line(number_objects[i].get_corner(UL), number_objects[i].get_corner(LR), color=RED)
                self.play(Create(line), run_time=0.2)
                numbers[i] = 0
                self.wait(0.1)

        # Highlight prime numbers
        primes = [num for num in numbers if num != 0]
        prime_objects = [number_objects[numbers.index(prime - 2)] for prime in primes]
        for obj in prime_objects:
            self.play(obj.animate.set_color(GREEN), run_time=0.5)
            self.wait(0.1)

        self.wait(3)
        self.play(FadeOut(title), FadeOut(grid))
        self.wait(1)

class ConclusionScene(Scene):
    def construct(self):
        title = Text("Why Prime Numbers Matter?", font_size=48).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(1)

        importance = VGroup(
            Text("Prime numbers are fundamental in cryptography.", font_size=24),
            Text("They are used to generate secure keys for online transactions.", font_size=24),
            Text("They also have applications in computer science and mathematics.", font_size=24)
        ).arrange(DOWN, buff=0.5).scale(0.7)
        self.play(Write(importance))
        self.wait(5)

        self.play(FadeOut(title), FadeOut(importance))
        self.wait(1)