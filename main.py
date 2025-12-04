from manim import *
import numpy as np

class FourierSeriesDecomposition(Scene):
    def construct(self):
        # Title
        title = Text("Fourier Series Decomposition", font_size=40)
        title.to_edge(UP)
        self.play(Write(title), run_time=0.8)
        self.wait(0.2)
        
        # Create axes for the main graph
        axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-1.5, 1.5, 0.5],
            x_length=10,
            y_length=4,
            axis_config={"color": BLUE},
            tips=False,
        )
        axes.shift(DOWN * 0.5)
        
        # Add labels
        x_label = axes.get_x_axis_label("x", direction=RIGHT)
        y_label = axes.get_y_axis_label("f(x)", direction=UP)
        
        self.play(Create(axes), Write(x_label), Write(y_label), run_time=0.8)
        
        # Target function - square wave
        def square_wave(x):
            return np.sign(np.sin(x))
        
        # Plot the target square wave
        target_graph = axes.plot(
            lambda x: square_wave(x),
            color=YELLOW,
            discontinuities=[PI],
            dt=0.01
        )
        
        target_label = Text("Target: Square Wave", font_size=24, color=YELLOW)
        target_label.next_to(axes, DOWN, buff=0.3)
        
        self.play(Create(target_graph), Write(target_label), run_time=0.8)
        self.wait(0.2)
        
        # Fourier series approximation
        def fourier_partial_sum(x, n_terms):
            result = 0
            for n in range(1, n_terms + 1, 2):  # Only odd harmonics for square wave
                result += (4 / (n * PI)) * np.sin(n * x)
            return result
        
        # Show formula
        formula = MathTex(
            r"f(t) = \frac{4}{n \pi} \sum_{n=1,3,5,...}^{\infty} \sin(n\omega_0 t)",
            font_size=32
        )
        formula.next_to(title, DOWN, buff=0.3)
        self.play(Write(formula), run_time=0.8)
        self.wait(0.2)
        
        # Animate partial sums
        n_terms_list = [1, 3, 5, 7, 9, 13, 19, 27]
        
        for i, n_terms in enumerate(n_terms_list):
            # Create the partial sum graph
            partial_graph = axes.plot(
                lambda x: fourier_partial_sum(x, n_terms),
                color=GREEN,
                x_range=[0, 2*PI],
            )
            
            # Update the term counter
            term_text = Text(f"Terms: {(n_terms + 1) // 2}", font_size=28, color=GREEN)
            term_text.to_edge(RIGHT, buff=0.5).shift(UP * 2)
            
            if i == 0:
                # First iteration
                self.play(
                    Create(partial_graph),
                    Write(term_text),
                    run_time=0.6
                )
            else:
                # Subsequent iterations - transform the previous graph
                self.play(
                    Transform(previous_graph, partial_graph),
                    Transform(previous_text, term_text),
                    run_time=0.5
                )
            
            self.wait(0.15)
            
            # Store references for next iteration
            previous_graph = partial_graph if i == 0 else previous_graph
            previous_text = term_text if i == 0 else previous_text
        
        self.wait(0.3)
        
        # Show individual harmonics
        self.play(
            FadeOut(previous_graph),
            FadeOut(previous_text),
            FadeOut(target_label),
            FadeOut(formula),
            run_time=0.5
        )
        
        harmonics_title = Text("Individual Harmonics", font_size=32)
        harmonics_title.next_to(title, DOWN, buff=0.3)
        self.play(Write(harmonics_title), run_time=0.6)
        
        # Show first 3 odd harmonics
        colors = [RED, BLUE, PURPLE]
        harmonic_graphs = []
        harmonic_labels = []
        
        for i, n in enumerate([1, 3, 5]):
            harmonic = axes.plot(
                lambda x, n=n: (4 / (n * PI)) * np.sin(n * x),
                color=colors[i],
                x_range=[0, 2*PI],
            )
            
            label = MathTex(
                rf"\frac{{4}}{{{n}\pi}} \sin({n}\omega_0 t)",

                font_size=24,
                color=colors[i]
            )
            label.to_edge(RIGHT, buff=0.25).shift(UP * (1.5 - i * 0.8))
            
            harmonic_graphs.append(harmonic)
            harmonic_labels.append(label)
            
            self.play(Create(harmonic), Write(label), run_time=0.5)
            self.wait(0.1)
        
        self.wait(0.3)
        
        # Combine them
        combination_text = Text("Adding them together...", font_size=28)
        combination_text.next_to(axes, DOWN, buff=0.3)
        self.play(Write(combination_text), run_time=0.5)
        
        combined_graph = axes.plot(
            lambda x: fourier_partial_sum(x, 5),
            color=GREEN,
            x_range=[0, 2*PI],
        )
        
        self.play(
            *[harmonic.animate.set_opacity(0.3) for harmonic in harmonic_graphs],
            Create(combined_graph),
            run_time=0.8
        )
        
        self.wait(0.3)
        
        # Final comparison
        self.play(
            FadeOut(combination_text),
            *[FadeOut(label) for label in harmonic_labels],
            *[FadeOut(harmonic) for harmonic in harmonic_graphs],
            FadeOut(harmonics_title),
            FadeOut(combined_graph),
            run_time=0.6
        )
        
        final_text = Text("Final Approximation (27 terms)", font_size=32)
        final_text.next_to(title, DOWN, buff=0.3)
        
        final_graph = axes.plot(
            lambda x: fourier_partial_sum(x, 27),
            color=GREEN,
            x_range=[0, 2*PI],
        )
        
        self.play(
            Write(final_text),
            Create(target_graph),
            Create(final_graph),
            run_time=1.2
        )
        
        self.wait(1.5)
