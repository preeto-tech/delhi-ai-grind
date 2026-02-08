from manim import *

# Set the default quality for rendering
# config.quality = "medium" # For faster testing, use "low" or "medium"
# config.frame_rate = 30 # Standard frame rate
# config.pixel_height = 1080
# config.pixel_width = 1920

class IntroToEvenOdd(Scene):
    def construct(self):
        # Scene Title
        title = Text("Understanding Even and Odd Numbers", font_size=50, color=WHITE).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Introduction Text
        intro_text1 = Text("Numbers are fundamental to mathematics.", font_size=36).next_to(title, DOWN, buff=0.8)
        intro_text2 = Text("Today, we'll explore two special categories:", font_size=36).next_to(intro_text1, DOWN)
        self.play(Write(intro_text1))
        self.play(Write(intro_text2))
        self.wait(1.5)

        # Introduce Even and Odd concepts
        even_text = Text("Even Numbers", font_size=48, color=BLUE).shift(LEFT*3.5)
        odd_text = Text("Odd Numbers", font_size=48, color=RED).shift(RIGHT*3.5)

        self.play(FadeIn(even_text, shift=UP), FadeIn(odd_text, shift=UP))
        self.wait(1.5)

        # Brief explanations
        even_brief = Text("Can be paired completely!", font_size=30, color=BLUE).next_to(even_text, DOWN, buff=0.5)
        odd_brief = Text("Always have one left over!", font_size=30, color=RED).next_to(odd_text, DOWN, buff=0.5)

        self.play(Write(even_brief), Write(odd_brief))
        self.wait(3)

        # Transition to the next scene
        self.play(
            FadeOut(title, shift=UP),
            FadeOut(intro_text1, shift=UP),
            FadeOut(intro_text2, shift=UP),
            FadeOut(even_text, shift=LEFT),
            FadeOut(odd_text, shift=RIGHT),
            FadeOut(even_brief, shift=LEFT),
            FadeOut(odd_brief, shift=RIGHT)
        )
        self.wait(1)


class WhatAreEvenNumbers(Scene):
    def construct(self):
        # Scene Title
        title = Text("What are Even Numbers?", font_size=50, color=BLUE).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Definition of Even Numbers
        definition = Text("Even numbers can be divided into two equal groups,", font_size=36).next_to(title, DOWN, buff=0.8)
        definition2 = Text("or all objects can be paired up completely.", font_size=36).next_to(definition, DOWN)
        self.play(Write(definition))
        self.play(Write(definition2))
        self.wait(2)

        # Example 1: Number 2
        number_2_text = MathTex("2", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_2_text))

        circles_2 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(2)]).arrange(RIGHT, buff=0.5).next_to(number_2_text, RIGHT, buff=1)
        self.play(Create(circles_2))
        self.wait(0.5)

        pair_2 = VGroup(circles_2[0], circles_2[1]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        self.play(Create(pair_2))
        self.wait(1)
        explanation_2 = Text("2 can be paired completely!", font_size=28).next_to(circles_2, DOWN, buff=0.5)
        self.play(Write(explanation_2))
        self.wait(2)
        self.play(FadeOut(number_2_text, circles_2, pair_2, explanation_2))

        # Example 2: Number 4
        number_4_text = MathTex("4", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_4_text))

        circles_4 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(4)]).arrange(RIGHT, buff=0.5).next_to(number_4_text, RIGHT, buff=1)
        self.play(Create(circles_4))
        self.wait(0.5)

        pair_4_1 = VGroup(circles_4[0], circles_4[1]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        pair_4_2 = VGroup(circles_4[2], circles_4[3]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        self.play(Create(pair_4_1))
        self.play(Create(pair_4_2))
        self.wait(1)
        explanation_4 = Text("4 can be paired completely!", font_size=28).next_to(circles_4, DOWN, buff=0.5)
        self.play(Write(explanation_4))
        self.wait(2)
        self.play(FadeOut(number_4_text, circles_4, pair_4_1, pair_4_2, explanation_4))

        # Example 3: Number 6
        number_6_text = MathTex("6", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_6_text))

        circles_6 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(6)]).arrange(RIGHT, buff=0.5).next_to(number_6_text, RIGHT, buff=1)
        self.play(Create(circles_6))
        self.wait(0.5)

        pair_6_1 = VGroup(circles_6[0], circles_6[1]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        pair_6_2 = VGroup(circles_6[2], circles_6[3]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        pair_6_3 = VGroup(circles_6[4], circles_6[5]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        self.play(Create(pair_6_1))
        self.play(Create(pair_6_2))
        self.play(Create(pair_6_3))
        self.wait(1)
        explanation_6 = Text("6 can be paired completely!", font_size=28).next_to(circles_6, DOWN, buff=0.5)
        self.play(Write(explanation_6))
        self.wait(2)
        self.play(FadeOut(number_6_text, circles_6, pair_6_1, pair_6_2, pair_6_3, explanation_6))

        # The Rule for Even Numbers
        rule_header = Text("The Rule for Even Numbers:", font_size=40, color=YELLOW).shift(UP*1.5)
        rule_text = Text("Even numbers always end in 0, 2, 4, 6, or 8.", font_size=36).next_to(rule_header, DOWN, buff=0.5)
        self.play(FadeOut(definition, definition2))
        self.play(Write(rule_header))
        self.play(Write(rule_text))
        self.wait(2)

        # Examples of the rule
        example_numbers = VGroup(
            MathTex("10", color=BLUE),
            MathTex("22", color=BLUE),
            MathTex("34", color=BLUE),
            MathTex("56", color=BLUE),
            MathTex("98", color=BLUE)
        ).arrange(RIGHT, buff=1).shift(DOWN*1.5)

        self.play(LaggedStart(*[FadeIn(num, shift=UP) for num in example_numbers], lag_ratio=0.3))
        self.wait(1)

        # Highlight the last digit of each example
        for num_mob in example_numbers:
            last_digit = num_mob[-1] # Assuming it's a MathTex, the last char is the last digit
            self.play(Indicate(last_digit, scale_factor=1.5, color=GREEN))
            self.wait(0.5)

        self.wait(2)
        # Transition out
        self.play(FadeOut(title, rule_header, rule_text, example_numbers))
        self.wait(1)


class WhatAreOddNumbers(Scene):
    def construct(self):
        # Scene Title
        title = Text("What are Odd Numbers?", font_size=50, color=RED).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Definition of Odd Numbers
        definition = Text("Odd numbers cannot be divided into two equal groups,", font_size=36).next_to(title, DOWN, buff=0.8)
        definition2 = Text("always leaving one object left over when paired.", font_size=36).next_to(definition, DOWN)
        self.play(Write(definition))
        self.play(Write(definition2))
        self.wait(2)

        # Example 1: Number 1
        number_1_text = MathTex("1", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_1_text))

        circles_1 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(1)]).arrange(RIGHT, buff=0.5).next_to(number_1_text, RIGHT, buff=1)
        self.play(Create(circles_1))
        self.wait(0.5)

        left_over_1 = circles_1[0].surround(Rectangle(color=YELLOW, stroke_width=3)).set_stroke(width=3)
        self.play(Create(left_over_1))
        self.wait(1)
        explanation_1 = Text("1 has no pair!", font_size=28).next_to(circles_1, DOWN, buff=0.5)
        self.play(Write(explanation_1))
        self.wait(2)
        self.play(FadeOut(number_1_text, circles_1, left_over_1, explanation_1))

        # Example 2: Number 3
        number_3_text = MathTex("3", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_3_text))

        circles_3 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(3)]).arrange(RIGHT, buff=0.5).next_to(number_3_text, RIGHT, buff=1)
        self.play(Create(circles_3))
        self.wait(0.5)

        pair_3_1 = VGroup(circles_3[0], circles_3[1]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        left_over_3 = circles_3[2].surround(Rectangle(color=YELLOW, stroke_width=3)).set_stroke(width=3)
        self.play(Create(pair_3_1))
        self.play(Create(left_over_3))
        self.wait(1)
        explanation_3 = Text("3 has one left over!", font_size=28).next_to(circles_3, DOWN, buff=0.5)
        self.play(Write(explanation_3))
        self.wait(2)
        self.play(FadeOut(number_3_text, circles_3, pair_3_1, left_over_3, explanation_3))

        # Example 3: Number 5
        number_5_text = MathTex("5", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_5_text))

        circles_5 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(5)]).arrange(RIGHT, buff=0.5).next_to(number_5_text, RIGHT, buff=1)
        self.play(Create(circles_5))
        self.wait(0.5)

        pair_5_1 = VGroup(circles_5[0], circles_5[1]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        pair_5_2 = VGroup(circles_5[2], circles_5[3]).surround(Rectangle(color=GREEN, stroke_width=3)).set_stroke(width=3)
        left_over_5 = circles_5[4].surround(Rectangle(color=YELLOW, stroke_width=3)).set_stroke(width=3)
        self.play(Create(pair_5_1))
        self.play(Create(pair_5_2))
        self.play(Create(left_over_5))
        self.wait(1)
        explanation_5 = Text("5 has one left over!", font_size=28).next_to(circles_5, DOWN, buff=0.5)
        self.play(Write(explanation_5))
        self.wait(2)
        self.play(FadeOut(number_5_text, circles_5, pair_5_1, pair_5_2, left_over_5, explanation_5))

        # The Rule for Odd Numbers
        rule_header = Text("The Rule for Odd Numbers:", font_size=40, color=YELLOW).shift(UP*1.5)
        rule_text = Text("Odd numbers always end in 1, 3, 5, 7, or 9.", font_size=36).next_to(rule_header, DOWN, buff=0.5)
        self.play(FadeOut(definition, definition2))
        self.play(Write(rule_header))
        self.play(Write(rule_text))
        self.wait(2)

        # Examples of the rule
        example_numbers = VGroup(
            MathTex("11", color=RED),
            MathTex("23", color=RED),
            MathTex("35", color=RED),
            MathTex("57", color=RED),
            MathTex("99", color=RED)
        ).arrange(RIGHT, buff=1).shift(DOWN*1.5)

        self.play(LaggedStart(*[FadeIn(num, shift=UP) for num in example_numbers], lag_ratio=0.3))
        self.wait(1)

        # Highlight the last digit of each example
        for num_mob in example_numbers:
            last_digit = num_mob[-1]
            self.play(Indicate(last_digit, scale_factor=1.5, color=GREEN))
            self.wait(0.5)

        self.wait(2)
        # Transition out
        self.play(FadeOut(title, rule_header, rule_text, example_numbers))
        self.wait(1)


class EvenOddSummary(Scene):
    def construct(self):
        # Scene Title
        title = Text("Even vs. Odd: A Quick Summary", font_size=50, color=WHITE).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Even Column Summary
        even_col_title = Text("Even Numbers", font_size=40, color=BLUE).shift(UP*1.5 + LEFT*3.5)
        even_def = Text("Can be paired completely.", font_size=28).next_to(even_col_title, DOWN, buff=0.5)
        even_rule = Text("End in: 0, 2, 4, 6, 8", font_size=28).next_to(even_def, DOWN, buff=0.5)
        even_examples = Text("Examples: 12, 40, 76", font_size=28).next_to(even_rule, DOWN, buff=0.5)

        # Odd Column Summary
        odd_col_title = Text("Odd Numbers", font_size=40, color=RED).shift(UP*1.5 + RIGHT*3.5)
        odd_def = Text("Always have one left over.", font_size=28).next_to(odd_col_title, DOWN, buff=0.5)
        odd_rule = Text("End in: 1, 3, 5, 7, 9", font_size=28).next_to(odd_def, DOWN, buff=0.5)
        odd_examples = Text("Examples: 13, 41, 77", font_size=28).next_to(odd_rule, DOWN, buff=0.5)

        # Group and display columns
        even_group = VGroup(even_col_title, even_def, even_rule, even_examples)
        odd_group = VGroup(odd_col_title, odd_def, odd_rule, odd_examples)

        self.play(FadeIn(even_group, shift=LEFT), FadeIn(odd_group, shift=RIGHT))
        self.wait(3)

        # Separator line in the middle
        separator = Line(start=UP*2.5, end=DOWN*2.5, color=GREY).move_to(ORIGIN)
        self.play(Create(separator))
        self.wait(2)

        self.play(FadeOut(even_group, odd_group, separator))
        self.wait(0.5)

        # Quiz Section Header
        quiz_header = Text("Test Yourself!", font_size=45, color=YELLOW).next_to(title, DOWN, buff=0.8)
        self.play(Write(quiz_header))
        self.wait(1)

        numbers_to_test = [17, 20, 33, 48, 55]
        answers = ["Odd", "Even", "Odd", "Even", "Odd"]
        answer_colors = [RED, BLUE, RED, BLUE, RED]

        # Iterate through numbers for the quiz
        for i, num in enumerate(numbers_to_test):
            current_num_mob = MathTex(str(num), font_size=72).shift(DOWN*0.5)
            self.play(FadeIn(current_num_mob, scale=0.5))
            self.wait(0.5)

            question_text = Text(f"Is {str(num)} Even or Odd?", font_size=36).next_to(quiz_header, DOWN, buff=0.8)
            self.play(Write(question_text))
            self.wait(1.5)

            correct_answer = Text(answers[i], font_size=40, color=answer_colors[i]).next_to(question_text, DOWN, buff=0.5)
            self.play(Write(correct_answer))
            self.wait(2)
            self.play(FadeOut(question_text, correct_answer, current_num_mob))
            self.wait(0.5) # Short pause before the next question

        # Final message
        final_message = Text("Great job! You now understand Even and Odd Numbers!", font_size=40, color=GREEN).shift(DOWN*0.5)
        self.play(Write(final_message))
        self.wait(3)

        # Transition out
        self.play(FadeOut(title, quiz_header, final_message))
        self.wait(1)