from manim import *
import random # Needed for random_color and random positions for stars

# Set the default quality for rendering
# config.quality = "medium" # For faster testing, use "low" or "medium"
# config.frame_rate = 30 # Standard frame rate
# config.pixel_height = 1080
# config.pixel_width = 1920

class IntroToEvenOdd(Scene):
    def construct(self):
        # Scene Title
        title = Text("Understanding Even and Odd Numbers", font_size=50, color=WHITE).to_edge(UP)
        # Enhanced Title Introduction
        self.play(FadeIn(title, shift=UP, rate_func=smooth))
        self.wait(1)

        # Introduction Text
        intro_text1 = Text("Numbers are fundamental to mathematics.", font_size=36).next_to(title, DOWN, buff=0.8)
        intro_text2 = Text("Today, we'll explore two special categories:", font_size=36).next_to(intro_text1, DOWN)
        
        # Dynamic Text Introduction
        self.play(GrowFromCenter(intro_text1))
        self.play(GrowFromCenter(intro_text2))
        # Subtle Emphasis on "Two Categories"
        self.play(Indicate(intro_text2.get_part_by_text("two"), scale_factor=1.1, color=YELLOW_A))
        self.wait(1.5)

        # Introduce Even and Odd concepts
        even_text = Text("Even Numbers", font_size=48, color=BLUE).shift(LEFT*3.5)
        odd_text = Text("Odd Numbers", font_size=48, color=RED).shift(RIGHT*3.5)

        # Engaging Category Introduction with smooth rate_func
        self.play(
            FadeIn(even_text, shift=LEFT, rate_func=smooth),
            FadeIn(odd_text, shift=RIGHT, rate_func=smooth)
        )
        self.wait(1.5)

        # Brief explanations
        even_brief = Text("Can be paired completely!", font_size=30, color=BLUE).next_to(even_text, DOWN, buff=0.5)
        odd_brief = Text("Always have one left over!", font_size=30, color=RED).next_to(odd_text, DOWN, buff=0.5)

        # Refined Brief Explanations Entry
        self.play(
            FadeIn(even_brief, shift=DOWN, rate_func=smooth),
            FadeIn(odd_brief, shift=DOWN, rate_func=smooth)
        )
        self.wait(3)

        # Smoother Scene Transition
        self.play(
            Unwrite(title),
            FadeOut(intro_text1, shift=UP),
            FadeOut(intro_text2, shift=UP),
            FadeOut(even_text, shift=LEFT),
            FadeOut(odd_text, shift=RIGHT),
            FadeOut(even_brief, shift=LEFT),
            FadeOut(odd_brief, shift=RIGHT),
            run_time=1.5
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
        self.play(Write(definition, run_time=1.5))
        self.play(Write(definition2, run_time=1.5))
        self.wait(0.5)
        # Definition Keyword Emphasis
        self.play(
            Indicate(definition.get_part_by_text("two equal groups"), scale_factor=1.1, color=YELLOW_A),
            Indicate(definition2.get_part_by_text("paired up completely"), scale_factor=1.1, color=YELLOW_A),
            run_time=1.5
        )
        self.wait(1.5)

        # Example 1: Number 2
        number_2_text = MathTex("2", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_2_text))
        # Dynamic Number Introduction
        self.play(Flash(number_2_text, flash_radius=0.5, color=BLUE, line_length=0.1, num_lines=5))

        circles_2 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(2)]).arrange(RIGHT, buff=1.0).next_to(number_2_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_2], lag_ratio=0.1))
        self.wait(0.5)

        self.play(
            circles_2[0].animate.set_color(GREEN).scale(1.1),
            circles_2[1].animate.set_color(GREEN).scale(1.1),
            run_time=0.5
        )
        pair_2 = VGroup(circles_2[0], circles_2[1]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        # Refined Pairing Animation
        self.play(
            GrowFromCenter(pair_2), # Changed from Create(pair_2)
            Flash(pair_2.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_2[0].animate.scale(1/1.1).set_color(BLUE),
            circles_2[1].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        self.wait(1)
        explanation_2 = Text("2 can be paired completely!", font_size=28).next_to(circles_2, DOWN, buff=0.5)
        self.play(Write(explanation_2))
        self.wait(2)
        self.play(
            Uncreate(pair_2),
            Uncreate(circles_2),
            FadeOut(number_2_text, shift=LEFT),
            FadeOut(explanation_2, shift=DOWN),
            run_time=1.0
        )

        # Example 2: Number 4
        number_4_text = MathTex("4", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_4_text))
        self.play(Flash(number_4_text, flash_radius=0.5, color=BLUE, line_length=0.1, num_lines=5))

        circles_4 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(4)]).arrange(RIGHT, buff=1.0).next_to(number_4_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_4], lag_ratio=0.1))
        self.wait(0.5)

        self.play(
            circles_4[0].animate.set_color(GREEN).scale(1.1), circles_4[1].animate.set_color(GREEN).scale(1.1),
            run_time=0.5
        )
        pair_4_1 = VGroup(circles_4[0], circles_4[1]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_4_1),
            Flash(pair_4_1.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_4[0].animate.scale(1/1.1).set_color(BLUE), circles_4[1].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        
        self.play(
            circles_4[2].animate.set_color(GREEN).scale(1.1), circles_4[3].animate.set_color(GREEN).scale(1.1),
            run_time=0.5
        )
        pair_4_2 = VGroup(circles_4[2], circles_4[3]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_4_2),
            Flash(pair_4_2.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_4[2].animate.scale(1/1.1).set_color(BLUE), circles_4[3].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        self.wait(1)
        explanation_4 = Text("4 can be paired completely!", font_size=28).next_to(circles_4, DOWN, buff=0.5)
        self.play(Write(explanation_4))
        self.wait(2)
        self.play(
            Uncreate(pair_4_1), Uncreate(pair_4_2),
            Uncreate(circles_4),
            FadeOut(number_4_text, shift=LEFT),
            FadeOut(explanation_4, shift=DOWN),
            run_time=1.0
        )

        # Example 3: Number 6
        number_6_text = MathTex("6", font_size=72, color=BLUE).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_6_text))
        self.play(Flash(number_6_text, flash_radius=0.5, color=BLUE, line_length=0.1, num_lines=5))

        circles_6 = VGroup(*[Circle(radius=0.3, color=BLUE, fill_opacity=0.8) for _ in range(6)]).arrange(RIGHT, buff=1.0).next_to(number_6_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_6], lag_ratio=0.1))
        self.wait(0.5)

        self.play(circles_6[0].animate.set_color(GREEN).scale(1.1), circles_6[1].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_6_1 = VGroup(circles_6[0], circles_6[1]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_6_1),
            Flash(pair_6_1.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_6[0].animate.scale(1/1.1).set_color(BLUE), circles_6[1].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        
        self.play(circles_6[2].animate.set_color(GREEN).scale(1.1), circles_6[3].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_6_2 = VGroup(circles_6[2], circles_6[3]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_6_2),
            Flash(pair_6_2.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_6[2].animate.scale(1/1.1).set_color(BLUE), circles_6[3].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        
        self.play(circles_6[4].animate.set_color(GREEN).scale(1.1), circles_6[5].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_6_3 = VGroup(circles_6[4], circles_6[5]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_6_3),
            Flash(pair_6_3.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_6[4].animate.scale(1/1.1).set_color(BLUE), circles_6[5].animate.scale(1/1.1).set_color(BLUE),
            run_time=0.8
        )
        self.wait(1)
        explanation_6 = Text("6 can be paired completely!", font_size=28).next_to(circles_6, DOWN, buff=0.5)
        self.play(Write(explanation_6))
        self.wait(2)
        self.play(
            Uncreate(pair_6_1), Uncreate(pair_6_2), Uncreate(pair_6_3),
            Uncreate(circles_6),
            FadeOut(number_6_text, shift=LEFT),
            FadeOut(explanation_6, shift=DOWN),
            run_time=1.0
        )

        # The Rule for Even Numbers
        rule_header = Text("The Rule for Even Numbers:", font_size=40, color=YELLOW).shift(UP*1.5)
        rule_text = Text("Even numbers always end in 0, 2, 4, 6, or 8.", font_size=36).next_to(rule_header, DOWN, buff=0.5)
        
        # Rule Introduction Transition
        self.play(
            FadeOut(definition, shift=UP),
            FadeOut(definition2, shift=UP),
            Write(rule_header, run_time=1.0)
        )
        self.play(Write(rule_text, run_time=1.5))
        self.wait(0.5)
        # Rule Text Digit Emphasis
        self.play(Indicate(rule_text.get_part_by_text("0, 2, 4, 6, or 8."), scale_factor=1.1, color=YELLOW_A))
        self.wait(1.5)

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

        # Highlight the last digit of each example with color change and scale
        for num_mob in example_numbers:
            last_digit = num_mob[-1] 
            self.play(
                last_digit.animate.set_color(GREEN).scale(1.2),
                run_time=0.5
            )
            self.play(
                Indicate(last_digit, scale_factor=1.5, color=GREEN),
                last_digit.animate.set_color(BLUE).scale(1/1.2), # Revert color and scale
                run_time=0.5
            )
            self.wait(0.5)

        self.wait(2)
        # Transition out
        self.play(FadeOut(title, rule_header, rule_text, example_numbers, shift=UP))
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
        self.play(Write(definition, run_time=1.5))
        self.play(Write(definition2, run_time=1.5))
        self.wait(0.5)
        # Definition Keyword Emphasis
        self.play(
            Indicate(definition.get_part_by_text("cannot be divided"), scale_factor=1.1, color=YELLOW_A),
            Indicate(definition2.get_part_by_text("one object left over"), scale_factor=1.1, color=YELLOW_A),
            run_time=1.5
        )
        self.wait(1.5)

        # Example 1: Number 1
        number_1_text = MathTex("1", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_1_text))
        # Dynamic Number Introduction
        self.play(Flash(number_1_text, flash_radius=0.5, color=RED, line_length=0.1, num_lines=5))

        circles_1 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(1)]).arrange(RIGHT, buff=1.0).next_to(number_1_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_1], lag_ratio=0.1))
        self.wait(0.5)

        # Emphasizing the "Left Over" Element
        self.play(circles_1[0].animate.set_color(YELLOW).scale(1.2), run_time=0.5)
        left_over_1 = circles_1[0].surround(RoundedRectangle(color=YELLOW, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(left_over_1), # Changed from Create
            Flash(left_over_1.get_center(), flash_radius=0.3, color=YELLOW, line_length=0.1, num_lines=5),
            circles_1[0].animate.scale(1/1.2).set_color(RED),
            run_time=0.8
        )
        # Enhanced "Left Over" Emphasis with exclamation
        exclamation_1 = Text("!", color=YELLOW, font_size=30).next_to(circles_1[0], UP, buff=0.1)
        self.play(FadeIn(exclamation_1, shift=UP), run_time=0.3)
        self.play(FadeOut(exclamation_1, shift=UP), run_time=0.3)
        self.play(Wiggle(circles_1[0], scale_value=1.1, rotation_angle=0.05 * TAU, run_time=1))
        self.wait(1)
        explanation_1 = Text("1 has no pair!", font_size=28).next_to(circles_1, DOWN, buff=0.5)
        self.play(Write(explanation_1))
        self.wait(2)
        self.play(
            Uncreate(left_over_1),
            Uncreate(circles_1),
            FadeOut(number_1_text, shift=LEFT),
            FadeOut(explanation_1, shift=DOWN),
            run_time=1.0
        )

        # Example 2: Number 3
        number_3_text = MathTex("3", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_3_text))
        self.play(Flash(number_3_text, flash_radius=0.5, color=RED, line_length=0.1, num_lines=5))

        circles_3 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(3)]).arrange(RIGHT, buff=1.0).next_to(number_3_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_3], lag_ratio=0.1))
        self.wait(0.5)

        self.play(circles_3[0].animate.set_color(GREEN).scale(1.1), circles_3[1].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_3_1 = VGroup(circles_3[0], circles_3[1]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_3_1),
            Flash(pair_3_1.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_3[0].animate.scale(1/1.1).set_color(RED), circles_3[1].animate.scale(1/1.1).set_color(RED),
            run_time=0.8
        )
        
        self.play(circles_3[2].animate.set_color(YELLOW).scale(1.2), run_time=0.5)
        left_over_3 = circles_3[2].surround(RoundedRectangle(color=YELLOW, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(left_over_3),
            Flash(left_over_3.get_center(), flash_radius=0.3, color=YELLOW, line_length=0.1, num_lines=5),
            circles_3[2].animate.scale(1/1.2).set_color(RED),
            run_time=0.8
        )
        exclamation_3 = Text("!", color=YELLOW, font_size=30).next_to(circles_3[2], UP, buff=0.1)
        self.play(FadeIn(exclamation_3, shift=UP), run_time=0.3)
        self.play(FadeOut(exclamation_3, shift=UP), run_time=0.3)
        self.play(Wiggle(circles_3[2], scale_value=1.1, rotation_angle=0.05 * TAU, run_time=1))
        self.wait(1)
        explanation_3 = Text("3 has one left over!", font_size=28).next_to(circles_3, DOWN, buff=0.5)
        self.play(Write(explanation_3))
        self.wait(2)
        self.play(
            Uncreate(pair_3_1), Uncreate(left_over_3),
            Uncreate(circles_3),
            FadeOut(number_3_text, shift=LEFT),
            FadeOut(explanation_3, shift=DOWN),
            run_time=1.0
        )

        # Example 3: Number 5
        number_5_text = MathTex("5", font_size=72, color=RED).shift(LEFT*5 + DOWN*0.5)
        self.play(Write(number_5_text))
        self.play(Flash(number_5_text, flash_radius=0.5, color=RED, line_length=0.1, num_lines=5))

        circles_5 = VGroup(*[Circle(radius=0.3, color=RED, fill_opacity=0.8) for _ in range(5)]).arrange(RIGHT, buff=1.0).next_to(number_5_text, RIGHT, buff=1)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in circles_5], lag_ratio=0.1))
        self.wait(0.5)

        self.play(circles_5[0].animate.set_color(GREEN).scale(1.1), circles_5[1].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_5_1 = VGroup(circles_5[0], circles_5[1]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_5_1),
            Flash(pair_5_1.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_5[0].animate.scale(1/1.1).set_color(RED), circles_5[1].animate.scale(1/1.1).set_color(RED),
            run_time=0.8
        )
        
        self.play(circles_5[2].animate.set_color(GREEN).scale(1.1), circles_5[3].animate.set_color(GREEN).scale(1.1), run_time=0.5)
        pair_5_2 = VGroup(circles_5[2], circles_5[3]).surround(RoundedRectangle(color=GREEN, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(pair_5_2),
            Flash(pair_5_2.get_center(), flash_radius=0.3, color=GREEN, line_length=0.1, num_lines=5),
            circles_5[2].animate.scale(1/1.1).set_color(RED), circles_5[3].animate.scale(1/1.1).set_color(RED),
            run_time=0.8
        )
        
        self.play(circles_5[4].animate.set_color(YELLOW).scale(1.2), run_time=0.5)
        left_over_5 = circles_5[4].surround(RoundedRectangle(color=YELLOW, stroke_width=3, corner_radius=0.1)).set_stroke(width=3)
        self.play(
            GrowFromCenter(left_over_5),
            Flash(left_over_5.get_center(), flash_radius=0.3, color=YELLOW, line_length=0.1, num_lines=5),
            circles_5[4].animate.scale(1/1.2).set_color(RED),
            run_time=0.8
        )
        exclamation_5 = Text("!", color=YELLOW, font_size=30).next_to(circles_5[4], UP, buff=0.1)
        self.play(FadeIn(exclamation_5, shift=UP), run_time=0.3)
        self.play(FadeOut(exclamation_5, shift=UP), run_time=0.3)
        self.play(Wiggle(circles_5[4], scale_value=1.1, rotation_angle=0.05 * TAU, run_time=1))
        self.wait(1)
        explanation_5 = Text("5 has one left over!", font_size=28).next_to(circles_5, DOWN, buff=0.5)
        self.play(Write(explanation_5))
        self.wait(2)
        self.play(
            Uncreate(pair_5_1), Uncreate(pair_5_2), Uncreate(left_over_5),
            Uncreate(circles_5),
            FadeOut(number_5_text, shift=LEFT),
            FadeOut(explanation_5, shift=DOWN),
            run_time=1.0
        )

        # The Rule for Odd Numbers
        rule_header = Text("The Rule for Odd Numbers:", font_size=40, color=YELLOW).shift(UP*1.5)
        rule_text = Text("Odd numbers always end in 1, 3, 5, 7, or 9.", font_size=36).next_to(rule_header, DOWN, buff=0.5)
        
        self.play(
            FadeOut(definition, shift=UP),
            FadeOut(definition2, shift=UP),
            Write(rule_header, run_time=1.0)
        )
        self.play(Write(rule_text, run_time=1.5))
        self.wait(0.5)
        # Rule Text Digit Emphasis
        self.play(Indicate(rule_text.get_part_by_text("1, 3, 5, 7, or 9."), scale_factor=1.1, color=YELLOW_A))
        self.wait(1.5)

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

        # Highlight the last digit of each example with color change and scale
        for num_mob in example_numbers:
            last_digit = num_mob[-1]
            self.play(
                last_digit.animate.set_color(GREEN).scale(1.2),
                run_time=0.5
            )
            self.play(
                Indicate(last_digit, scale_factor=1.5, color=GREEN),
                last_digit.animate.set_color(RED).scale(1/1.2), # Revert color and scale
                run_time=0.5
            )
            self.wait(0.5)

        self.wait(2)
        # Transition out
        self.play(FadeOut(title, rule_header, rule_text, example_numbers, shift=UP))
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

        # Detailed Summary Column Entry
        self.play(
            LaggedStart(
                FadeIn(even_col_title, shift=UP, rate_func=smooth),
                FadeIn(even_def, shift=UP, rate_func=smooth),
                FadeIn(even_rule, shift=UP, rate_func=smooth),
                FadeIn(even_examples, shift=UP, rate_func=smooth),
                lag_ratio=0.15,
                run_time=1.5
            ),
            LaggedStart(
                FadeIn(odd_col_title, shift=UP, rate_func=smooth),
                FadeIn(odd_def, shift=UP, rate_func=smooth),
                FadeIn(odd_rule, shift=UP, rate_func=smooth),
                FadeIn(odd_examples, shift=UP, rate_func=smooth),
                lag_ratio=0.15,
                run_time=1.5
            )
        )
        self.wait(3)

        # Separator line in the middle
        separator = Line(start=UP*2.5, end=DOWN*2.5, color=GREY).move_to(ORIGIN)
        self.play(GrowFromCenter(separator))
        # Dynamic Separator Line
        self.play(ShowPassingFlash(separator.copy().set_color(YELLOW_A), run_time=0.8))
        self.wait(1.2)

        # Smoother Summary to Quiz Transition
        quiz_header = Text("Test Yourself!", font_size=45, color=YELLOW).next_to(title, DOWN, buff=0.8)
        self.play(
            FadeOut(VGroup(even_col_title, even_def, even_rule, even_examples), shift=LEFT),
            FadeOut(VGroup(odd_col_title, odd_def, odd_rule, odd_examples), shift=RIGHT),
            ShrinkToCenter(separator),
            GrowFromCenter(quiz_header), # Changed from Write
            Flash(quiz_header, flash_radius=0.5, color=YELLOW, line_length=0.1, num_lines=5),
            run_time=1.0
        )
        self.wait(1)

        numbers_to_test = [17, 20, 33, 48, 55]
        answers = ["Odd", "Even", "Odd", "Even", "Odd"]
        answer_colors = [RED, BLUE, RED, BLUE, RED]

        # Iterate through numbers for the quiz
        for i, num in enumerate(numbers_to_test):
            current_num_mob = MathTex(str(num), font_size=72).shift(DOWN*0.5)
            
            # Number Presentation with pulse effect
            self.play(GrowFromCenter(current_num_mob))
            self.play(current_num_mob.animate.scale(1.1), rate_func=there_and_back, run_time=0.5)
            self.wait(0.5)

            question_text = Text(f"Is {str(num)} Even or Odd?", font_size=36).next_to(quiz_header, DOWN, buff=0.8)
            # Interactive Quiz Question Presentation
            self.play(FadeIn(question_text, shift=UP, rate_func=smooth))
            self.play(Indicate(question_text[-1], scale_factor=1.2, color=YELLOW_A)) # Indicate the '?'
            self.wait(1)

            correct_answer = Text(answers[i], font_size=40, color=answer_colors[i]).next_to(question_text, DOWN, buff=0.5)
            
            # Answer Reveal with GrowFromCenter and Flash
            self.play(
                GrowFromCenter(correct_answer),
                Flash(correct_answer, flash_radius=0.5, color=answer_colors[i], line_length=0.2, num_lines=10)
            )
            self.wait(2)
            self.play(FadeOut(question_text, correct_answer, current_num_mob, shift=DOWN))
            self.wait(0.5)

        # Final message celebration
        final_message = Text("Great job! You now understand Even and Odd Numbers!", font_size=40, color=GREEN).shift(DOWN*0.5)
        self.play(GrowFromCenter(final_message))
        self.play(Flash(final_message, flash_radius=0.7, color=GREEN, line_length=0.2, num_lines=10))

        # Add celebratory stars
        stars = VGroup(*[
            Star(n_points=5, outer_radius=0.1, color=random_color(), fill_opacity=1).move_to(final_message.get_center() + random.uniform(-3, 3)*RIGHT + random.uniform(-1.5, 1.5)*UP)
            for _ in range(15) # Increased number of stars for more impact
        ])
        self.play(LaggedStart(*[FadeIn(star, scale=0.5) for star in stars], lag_ratio=0.05), run_time=1.5)
        self.play(FadeOut(stars, shift=DOWN), run_time=0.8) # Fade out downwards like falling confetti
        self.wait(2)

        # Transition out
        self.play(FadeOut(title, quiz_header, final_message, shift=UP))
        self.wait(1)