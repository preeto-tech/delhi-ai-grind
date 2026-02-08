from manim import *
import random

# Scene 1: Introduction to Photosynthesis
class IntroPhotosynthesis(Scene):
    def construct(self):
        # Title
        title = Text("What is Photosynthesis?", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Definition
        definition_text_1 = Text(
            "The process by which green plants and some other organisms",
            font_size=36,
            color=WHITE
        ).next_to(title, DOWN, buff=0.8)

        definition_text_2 = Text(
            "use sunlight to synthesize foods from carbon dioxide and water.",
            font_size=36,
            color=WHITE
        ).next_to(definition_text_1, DOWN, buff=0.2)

        self.play(FadeIn(definition_text_1, shift=UP))
        self.play(FadeIn(definition_text_2, shift=UP))
        self.wait(2)

        # Simple plant icon
        stem = Line(ORIGIN, UP * 2, color=GREEN_B, stroke_width=8).shift(DOWN * 1.5)
        leaf1 = Ellipse(width=1.5, height=0.8, color=GREEN_A, fill_opacity=0.8).rotate(PI/4).next_to(stem.get_end(), LEFT, buff=0.1).shift(UP*0.3)
        leaf2 = Ellipse(width=1.5, height=0.8, color=GREEN_A, fill_opacity=0.8).rotate(-PI/4).next_to(stem.get_end(), RIGHT, buff=0.1).shift(UP*0.3)
        
        plant = VGroup(stem, leaf1, leaf2).scale(0.8).shift(DOWN*0.5)
        
        self.play(Create(plant), run_time=1.5)
        self.wait(1)

        # Importance text
        importance_text = Text(
            "It's essential for life on Earth!",
            font_size=40,
            color=YELLOW
        ).next_to(plant, DOWN, buff=1)
        
        self.play(Write(importance_text))
        self.wait(2)

        self.play(FadeOut(VGroup(title, definition_text_1, definition_text_2, plant, importance_text)))
        self.wait(1)

# Scene 2: The Ingredients
class PhotosynthesisIngredients(Scene):
    def construct(self):
        # Title
        title = Text("The Ingredients for Life", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Sunlight
        sun_label = Text("Sunlight", font_size=40, color=YELLOW)
        sun_circle = Circle(radius=0.8, color=YELLOW, fill_opacity=1).next_to(sun_label, DOWN, buff=0.5)
        sun_rays = VGroup(*[
            Line(sun_circle.get_center(), sun_circle.get_center() + rotate_vector(RIGHT, angle) * 1.2, color=YELLOW, stroke_width=3)
            for angle in np.linspace(0, 2 * PI, 12, endpoint=False)
        ])
        # FIX: Adjusted buff for sun to avoid title overlap and ensure visibility
        sun = VGroup(sun_label, sun_circle, sun_rays).to_corner(UL, buff=1.2) 
        self.play(FadeIn(sun, shift=UP))
        self.wait(0.5)

        # Carbon Dioxide
        co2_label = Text("Carbon Dioxide (CO₂)", font_size=40, color=GRAY)
        co2_molecule = VGroup(
            Circle(radius=0.2, color=RED, fill_opacity=1), # Oxygen 1
            Circle(radius=0.3, color=GRAY_B, fill_opacity=1).next_to(Circle(radius=0.2, color=RED, fill_opacity=1), LEFT, buff=0.1), # Carbon
            Circle(radius=0.2, color=RED, fill_opacity=1).next_to(Circle(radius=0.3, color=GRAY_B, fill_opacity=1), RIGHT, buff=0.1)  # Oxygen 2
        ).arrange(RIGHT, buff=0.1).scale(0.8).next_to(co2_label, DOWN, buff=0.5)
        # FIX: Adjusted buff for co2 to avoid title overlap and out-of-screen
        co2 = VGroup(co2_label, co2_molecule).to_corner(UR, buff=1.2) 
        self.play(FadeIn(co2, shift=UP))
        self.wait(0.5)

        # Water
        h2o_label = Text("Water (H₂O)", font_size=40, color=BLUE)
        # Corrected H2O arrangement (bent shape)
        o_atom = Circle(radius=0.3, color=RED, fill_opacity=1)
        # Position H atoms relative to O atom's center with rotation for a bent shape
        h1_atom = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(o_atom.get_center() + rotate_vector(LEFT, PI/6) * 0.5)
        h2_atom = Circle(radius=0.2, color=WHITE, fill_opacity=1).move_to(o_atom.get_center() + rotate_vector(RIGHT, PI/6) * 0.5)
        h2o_molecule = VGroup(o_atom, h1_atom, h2_atom).scale(0.8).next_to(h2o_label, DOWN, buff=0.5)

        h2o = VGroup(h2o_label, h2o_molecule).to_edge(DOWN, buff=1) 
        self.play(FadeIn(h2o, shift=UP))
        self.wait(2)

        # Indicate they combine
        combine_text = Text("Combine in the Plant!", font_size=40, color=GREEN).move_to(ORIGIN)
        
        # Calculate target positions for sun, co2, h2o to form a triangle around ORIGIN
        # Adjusted target positions to be lower to accommodate the title
        sun_target_pos = ORIGIN + UP * 1.5 + LEFT * 3
        co2_target_pos = ORIGIN + UP * 1.5 + RIGHT * 3
        h2o_target_pos = ORIGIN + DOWN * 2.5

        self.play(
            sun.animate.move_to(sun_target_pos), 
            co2.animate.move_to(co2_target_pos), 
            h2o.animate.move_to(h2o_target_pos), 
            Write(combine_text),
            run_time=2
        )
        self.wait(1.5)

        self.play(FadeOut(VGroup(title, sun, co2, h2o, combine_text)))
        self.wait(1)

# Scene 3: Where it Happens (Chloroplast)
class PhotosynthesisLocation(Scene):
    def construct(self):
        # Title
        title = Text("The Photosynthesis Factory", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Plant outline (simplified)
        plant_stem = Line(ORIGIN, UP * 3, color=GREEN_B, stroke_width=10).shift(LEFT * 4 + DOWN * 2)
        plant_leaf = Ellipse(width=2, height=4, color=GREEN_A, fill_opacity=0.8).next_to(plant_stem, RIGHT, buff=0.5).shift(UP*1)
        
        full_plant = VGroup(plant_stem, plant_leaf).scale(0.8).shift(LEFT*3)
        self.play(Create(full_plant))
        self.wait(1)

        # Zoom into leaf
        leaf_label = Text("Leaf", font_size=30, color=GREEN_A).next_to(plant_leaf, RIGHT, buff=0.2)
        self.play(Write(leaf_label))
        self.wait(0.5)
        
        zoom_rect = SurroundingRectangle(plant_leaf, color=YELLOW, buff=0.1)
        self.play(Create(zoom_rect))
        self.wait(0.5)

        # Animate zoom to cell
        cell_outline = Ellipse(width=4, height=2.5, color=WHITE, stroke_width=3).shift(RIGHT * 3)
        cell_nucleus = Circle(radius=0.4, color=RED_B, fill_opacity=0.7).move_to(cell_outline.get_center() + LEFT * 0.8)
        
        # Fix: Create a VGroup of dots for cytoplasm, then arrange
        single_dot_template = Dot(radius=0.05, color=GRAY)
        cell_cytoplasm = VGroup(*[single_dot_template.copy() for _ in range(100)])
        cell_cytoplasm.arrange_in_grid(rows=10, cols=10, buff=0.2)
        cell_cytoplasm.move_to(cell_outline.get_center())
        # FIX: Removed 'stretch=True' from set_width and set_height
        cell_cytoplasm.set_width(cell_outline.get_width() * 0.8) # Scale to fit
        cell_cytoplasm.set_height(cell_outline.get_height() * 0.8) # Scale to fit
        cell_cytoplasm.set_opacity(0.3)
        
        cell_label = Text("Plant Cell", font_size=36, color=WHITE).next_to(cell_outline, DOWN, buff=0.5)
        
        self.play(
            TransformFromCopy(zoom_rect, cell_outline),
            FadeIn(cell_nucleus),
            FadeIn(cell_cytoplasm),
            Write(cell_label),
            FadeOut(VGroup(zoom_rect, leaf_label)),
            full_plant.animate.scale(0.5).shift(LEFT*4 + UP*2), # Move plant out of the way
            run_time=2
        )
        self.wait(1)

        # Highlight chloroplast
        chloroplast_outline = Ellipse(width=1.5, height=0.8, color=GREEN_C, fill_opacity=0.8).move_to(cell_outline.get_center() + RIGHT * 0.8 + UP * 0.3)
        chloroplast_outline_2 = Ellipse(width=1.5, height=0.8, color=GREEN_C, fill_opacity=0.8).move_to(cell_outline.get_center() + RIGHT * 0.8 + DOWN * 0.3)
        
        chloroplast_label = Text("Chloroplast", font_size=36, color=GREEN_C).next_to(chloroplast_outline, RIGHT, buff=0.5)
        
        self.play(
            Create(chloroplast_outline),
            Create(chloroplast_outline_2),
            Write(chloroplast_label)
        )
        self.wait(1.5)

        # Zoom into chloroplast
        zoom_chloroplast_rect = SurroundingRectangle(chloroplast_outline, color=YELLOW, buff=0.1)
        self.play(Create(zoom_chloroplast_rect))
        self.wait(0.5)

        # Chloroplast internal structure (simplified thylakoids/grana)
        thylakoid_disc = Circle(radius=0.3, color=GREEN_D, fill_opacity=0.9)
        grana_stack = VGroup(
            thylakoid_disc.copy().shift(UP*0.3),
            thylakoid_disc.copy(),
            thylakoid_disc.copy().shift(DOWN*0.3)
        ).arrange(DOWN, buff=0.05).scale(1.2).shift(LEFT*1)

        grana_stack_2 = grana_stack.copy().shift(RIGHT*2)

        stroma_text = Text("Stroma", font_size=24, color=WHITE).move_to(grana_stack.get_center() + RIGHT*1)
        
        chloroplast_zoom_content = VGroup(grana_stack, grana_stack_2, stroma_text).scale(1.2).move_to(ORIGIN)
        chloroplast_zoom_label = Text("Inside the Chloroplast", font_size=40, color=GREEN_C).next_to(chloroplast_zoom_content, DOWN, buff=1)

        self.play(
            FadeOut(VGroup(full_plant, cell_outline, cell_nucleus, cell_cytoplasm, cell_label, chloroplast_outline_2, chloroplast_label)),
            TransformFromCopy(zoom_chloroplast_rect, chloroplast_zoom_content),
            FadeIn(chloroplast_zoom_label),
            FadeOut(zoom_chloroplast_rect), # Fade out the rectangle after copying
            run_time=2
        )
        self.wait(2)

        self.play(FadeOut(VGroup(title, chloroplast_zoom_content, chloroplast_zoom_label)))
        self.wait(1)

# Scene 4: The Process (Simplified Equation)
class PhotosynthesisProcess(Scene):
    def construct(self):
        # Title
        title = Text("The Photosynthesis Process", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Reactants
        co2_text = MathTex("6CO_2", color=GRAY)
        h2o_text = MathTex("6H_2O", color=BLUE)
        plus1 = MathTex("+")
        reactants = VGroup(co2_text, plus1, h2o_text).arrange(RIGHT, buff=0.5)
        
        self.play(Write(reactants))
        self.wait(1)

        # Sunlight arrow - separated text for readability
        arrow_symbol = MathTex("\\xrightarrow{}")
        # FIX: Increased font size for sunlight label for better readability
        sunlight_label_above_arrow = Text("Sunlight", font_size=36, color=YELLOW).next_to(arrow_symbol, UP, buff=0.1)
        full_arrow = VGroup(arrow_symbol, sunlight_label_above_arrow)

        self.play(Write(full_arrow))
        self.wait(1)

        # Products
        glucose_text = MathTex("C_6H_{12}O_6", color=GREEN)
        plus2 = MathTex("+")
        o2_text = MathTex("6O_2", color=RED_A)
        products = VGroup(glucose_text, plus2, o2_text).arrange(RIGHT, buff=0.5)

        self.play(Write(products))
        self.wait(2)

        equation = VGroup(reactants, full_arrow, products).arrange(RIGHT, buff=0.8).center().shift(UP*0.5) 
        self.play(equation.animate.scale(0.8))
        self.wait(1)

        # Breakdown of components
        # FIX: Increased buff for labels to prevent overlap with title
        input_label = Text("Inputs:", font_size=36, color=YELLOW).next_to(equation, UP, buff=2.0).align_to(reactants, LEFT) 
        output_label = Text("Outputs:", font_size=36, color=YELLOW).next_to(equation, UP, buff=2.0).align_to(products, RIGHT) 

        self.play(Write(input_label), Write(output_label))
        self.wait(0.5)

        co2_arrow = Arrow(input_label.get_bottom(), co2_text.get_top(), buff=0.1, color=GRAY)
        h2o_arrow = Arrow(input_label.get_bottom(), h2o_text.get_top(), buff=0.1, color=BLUE)
        sun_arrow = Arrow(sunlight_label_above_arrow.get_top() + UP*0.5, sunlight_label_above_arrow.get_bottom(), buff=0.1, color=YELLOW) 
        
        glucose_arrow = Arrow(output_label.get_bottom(), glucose_text.get_top(), buff=0.1, color=GREEN)
        o2_arrow = Arrow(output_label.get_bottom(), o2_text.get_top(), buff=0.1, color=RED_A)

        self.play(
            Create(co2_arrow), Create(h2o_arrow), Create(sun_arrow),
            Create(glucose_arrow), Create(o2_arrow)
        )
        self.wait(2)

        self.play(FadeOut(VGroup(title, equation, input_label, output_label, co2_arrow, h2o_arrow, sun_arrow, glucose_arrow, o2_arrow)))
        self.wait(1)

# Scene 5: The Products
class PhotosynthesisProducts(Scene):
    def construct(self):
        # Title
        title = Text("The Products of Photosynthesis", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Glucose
        glucose_main_label = Text("Glucose (Sugar)", font_size=48, color=GREEN) 
        glucose_formula = MathTex("C_6H_{12}O_6", font_size=40, color=GREEN)
        
        # Simple glucose ring with carbons
        hexagon = RegularPolygon(n=6, color=GREEN_A, stroke_width=4).scale(0.8)
        carbon_dots = VGroup(*[Dot(point=v, radius=0.08, color=GRAY_B) for v in hexagon.get_vertices()])
        glucose_ring_with_carbons = VGroup(hexagon, carbon_dots)
        
        glucose_purpose = Text("Energy for the Plant", font_size=36, color=WHITE)
        
        # FIX: Grouped and arranged glucose elements, then positioned the group
        glucose_group = VGroup(glucose_main_label, glucose_formula, glucose_ring_with_carbons, glucose_purpose).arrange(DOWN, buff=0.8)
        glucose_group.shift(LEFT * 3 + UP * 0.5) # Position the entire group
        self.play(FadeIn(glucose_group, shift=LEFT))
        self.wait(2)

        # Oxygen
        oxygen_main_label = Text("Oxygen Gas", font_size=48, color=RED_A) 
        oxygen_formula = MathTex("O_2", font_size=40, color=RED_A)
        
        # Oxygen molecules as bubbles
        o_atom = Circle(radius=0.2, color=RED_A, fill_opacity=1)
        o2_molecule_template = VGroup(o_atom.copy().shift(LEFT*0.1), o_atom.copy().shift(RIGHT*0.1))
        
        bubbles = VGroup()
        # Use a temporary anchor for initial bubble positioning relative to the group's eventual center
        temp_bubble_anchor = Dot(point=ORIGIN) 

        for _ in range(5):
            bubble = o2_molecule_template.copy().scale(random.uniform(0.5, 1.0))
            # Randomly shift around the temporary anchor
            bubble.move_to(temp_bubble_anchor.get_center() + UR * random.uniform(-0.5, 0.5) + DR * random.uniform(-0.5, 0.5))
            bubbles.add(bubble)
        
        oxygen_purpose = Text("Released into Atmosphere", font_size=36, color=WHITE) 
        
        # FIX: Grouped and arranged oxygen elements, then positioned the group
        oxygen_group = VGroup(oxygen_main_label, oxygen_formula, bubbles, oxygen_purpose).arrange(DOWN, buff=0.8)
        oxygen_group.shift(RIGHT * 3 + UP * 0.5) # Position the entire group
        self.play(FadeIn(oxygen_group, shift=RIGHT))
        self.wait(2)

        # Animate oxygen bubbles floating up
        # Access elements by index within the VGroup
        self.play(
            oxygen_group[2].animate.shift(UP * 2), # Animate bubbles (index 2)
            FadeOut(oxygen_group[3]), # Fade out oxygen_purpose (index 3)
            run_time=2
        )
        self.wait(1)

        self.play(FadeOut(VGroup(title, glucose_group, oxygen_group)))
        self.wait(1)

# Scene 6: Conclusion
class PhotosynthesisConclusion(Scene):
    def construct(self):
        # Title
        title = Text("Why Photosynthesis Matters", font_size=60, color=BLUE_B).to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Main importance text - Grouped and repositioned
        importance1 = Text(
            "It's the foundation of almost all life on Earth!",
            font_size=48,
            color=YELLOW
        )
        importance2 = Text(
            "Plants convert sunlight into chemical energy (food).",
            font_size=40,
            color=GREEN
        )
        importance3 = Text(
            "They release Oxygen, which we breathe!",
            font_size=40,
            color=RED_A
        )

        importance_texts = VGroup(importance1, importance2, importance3).arrange(DOWN, buff=0.8).next_to(title, DOWN, buff=0.8)
        # FIX: Changed to_center() to center()
        importance_texts.center().shift(UP*0.5) # Center the group, then shift up slightly

        self.play(Write(importance1))
        self.wait(1.5)
        self.play(Write(importance2))
        self.wait(1.5)
        self.play(Write(importance3))
        self.wait(1.5)

        # Fade out importance texts to clear space before showing icons
        self.play(FadeOut(importance_texts))
        self.wait(0.5)

        # Simple Earth and plant icon - repositioned to avoid overlap
        earth = Circle(radius=1.5, color=BLUE_E, fill_opacity=0.8)
        land = Polygon(
            [-0.5, 0.5, 0], [0.5, 0.5, 0], [0.7, 0, 0], [0.2, -0.5, 0], [-0.3, -0.2, 0]
        ).set_fill(GREEN_E, opacity=1).move_to(earth.get_center() + UP * 0.2 + LEFT * 0.2).scale(0.8)
        earth_group = VGroup(earth, land).scale(0.8).shift(LEFT*3 + DOWN*1) # Position lower and left

        plant_stem = Line(ORIGIN, UP * 1.5, color=GREEN_B, stroke_width=6)
        plant_leaf1 = Ellipse(width=1, height=0.6, color=GREEN_A, fill_opacity=0.8).rotate(PI/4).next_to(plant_stem.get_end(), LEFT, buff=0.05).shift(UP*0.1)
        plant_leaf2 = Ellipse(width=1, height=0.6, color=GREEN_A, fill_opacity=0.8).rotate(-PI/4).next_to(plant_stem.get_end(), RIGHT, buff=0.05).shift(UP*0.1)
        plant_icon_raw = VGroup(plant_stem, plant_leaf1, plant_leaf2) # Create the raw plant icon
        
        # Position the plant icon relative to the earth group after scaling
        plant_icon = plant_icon_raw.scale(0.5).next_to(earth_group, RIGHT, buff=1).shift(UP*0.5) # Shift up slightly to align better
        
        self.play(Create(earth_group), Create(plant_icon))
        self.wait(2)

        final_message = Text(
            "Protect our plants, protect our future!",
            font_size=50,
            color=YELLOW_A
        ).next_to(VGroup(earth_group, plant_icon), DOWN, buff=1) # Position below the icons
        self.play(Write(final_message))
        self.wait(3)

        self.play(FadeOut(VGroup(title, earth_group, plant_icon, final_message)))
        self.wait(1)