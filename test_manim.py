from manim import *
import numpy as np

class FunctionVisualization(Scene):
    def construct(self):
        # Introduction
        title = Text("Visualizing Functions in 2D", font_size=48)
        subtitle = Text("A step-by-step guide", font_size=32).next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # Setup the coordinate system
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            x_length=10,
            y_length=6
        )
        
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        self.play(Create(axes), Write(axes_labels))
        self.wait(1)
        
        # Function 1: Linear function
        linear_function = axes.plot(lambda x: 0.5*x - 1, color=RED)
        linear_label = MathTex("f(x) = 0.5x - 1", color=RED).to_corner(UL)
        
        self.play(
            Write(linear_label),
            Create(linear_function),
            run_time=2
        )
        self.wait(1)
        
        # Function 2: Quadratic function
        quadratic_function = axes.plot(lambda x: 0.25*x**2 - 2, color=GREEN)
        quadratic_label = MathTex("g(x) = 0.25x^2 - 2", color=GREEN).next_to(linear_label, DOWN)
        
        self.play(
            Write(quadratic_label),
            Create(quadratic_function),
            run_time=2
        )
        self.wait(1)
        
        # Function 3: Sine function
        sine_function = axes.plot(lambda x: np.sin(x), color=YELLOW)
        sine_label = MathTex("h(x) = \sin(x)", color=YELLOW).next_to(quadratic_label, DOWN)
        
        self.play(
            Write(sine_label),
            Create(sine_function),
            run_time=2
        )
        self.wait(1)
        
        # Clear for next demonstration
        self.play(
            FadeOut(linear_function),
            FadeOut(quadratic_function),
            FadeOut(sine_function),
            FadeOut(linear_label),
            FadeOut(quadratic_label),
            FadeOut(sine_label)
        )
        
        # Demonstrate function transformation
        base_function = axes.plot(lambda x: np.sin(x), color=BLUE)
        base_label = MathTex("f(x) = \sin(x)", color=BLUE).to_corner(UL)
        
        self.play(Create(base_function), Write(base_label))
        self.wait(1)
        
        # Transformation 1: Amplitude
        transform1 = axes.plot(lambda x: 2*np.sin(x), color=RED)
        transform1_label = MathTex("f(x) = 2\sin(x)", color=RED).next_to(base_label, DOWN)
        
        self.play(
            Transform(base_function, transform1),
            Write(transform1_label)
        )
        self.wait(1)
        
        # Transformation 2: Frequency
        transform2 = axes.plot(lambda x: 2*np.sin(2*x), color=GREEN)
        transform2_label = MathTex("f(x) = 2\sin(2x)", color=GREEN).next_to(transform1_label, DOWN)
        
        self.play(
            Transform(base_function, transform2),
            Write(transform2_label)
        )
        self.wait(1)
        
        # Transformation 3: Phase shift
        transform3 = axes.plot(lambda x: 2*np.sin(2*x - np.pi/2), color=YELLOW)
        transform3_label = MathTex("f(x) = 2\sin(2x - \\frac{\pi}{2})", color=YELLOW).next_to(transform2_label, DOWN)
        
        self.play(
            Transform(base_function, transform3),
            Write(transform3_label)
        )
        self.wait(1)
        
        # Clear for next demonstration
        self.play(
            FadeOut(base_function),
            FadeOut(base_label),
            FadeOut(transform1_label),
            FadeOut(transform2_label),
            FadeOut(transform3_label)
        )
        
        # Demonstrate function with area under curve
        new_function = axes.plot(lambda x: 0.5*x**2 - 1, x_range=[-2, 2], color=PURPLE)
        new_function_label = MathTex("f(x) = 0.5x^2 - 1", color=PURPLE).to_corner(UL)
        
        self.play(
            Create(new_function),
            Write(new_function_label)
        )
        self.wait(1)
        
        # Show area under curve
        area = axes.get_area(new_function, x_range=[-2, 2], color=PURPLE, opacity=0.3)
        area_label = Text("Area Under Curve", color=PURPLE, font_size=24).next_to(new_function_label, DOWN)
        
        self.play(
            FadeIn(area),
            Write(area_label)
        )
        self.wait(1)
        
        # Demonstrate tangent line
        x_point = 1
        point = axes.c2p(x_point, 0.5*x_point**2 - 1)
        dot = Dot(point, color=YELLOW)
        
        slope = x_point  # derivative of 0.5x^2 - 1 at x = 1
        
        # Create tangent line
        tangent_line = axes.get_secant_slope_group(
            x=x_point,
            graph=new_function,
            dx=0.01,
            secant_line_color=YELLOW,
            secant_line_length=4
        )
        
        tangent_label = Text("Tangent Line", color=YELLOW, font_size=24).next_to(area_label, DOWN)
        
        self.play(
            Create(dot),
            Create(tangent_line),
            Write(tangent_label)
        )
        self.wait(1)
        
        # Show derivative function
        derivative_function = axes.plot(lambda x: x, color=ORANGE)  # Derivative of 0.5x^2 - 1 is x
        derivative_label = MathTex("f'(x) = x", color=ORANGE).next_to(tangent_label, DOWN)
        
        self.play(
            Create(derivative_function),
            Write(derivative_label)
        )
        self.wait(1)
        
        # Final cleanup
        self.play(
            FadeOut(axes),
            FadeOut(axes_labels),
            FadeOut(new_function),
            FadeOut(new_function_label),
            FadeOut(area),
            FadeOut(area_label),
            FadeOut(dot),
            FadeOut(tangent_line),
            FadeOut(tangent_label),
            FadeOut(derivative_function),
            FadeOut(derivative_label)
        )
        
        # Create a new clean coordinate system for piecewise function
        new_axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            x_length=10,
            y_length=6
        )
        
        new_axes_labels = new_axes.get_axis_labels(x_label="x", y_label="y")
        
        self.play(Create(new_axes), Write(new_axes_labels))
        
        # Demonstrate a piecewise function
        title = Text("Piecewise Function", font_size=36).to_edge(UP)
        
        self.play(Write(title))
        
        # Define and plot the piecewise function
        # f(x) = {
        #   -x - 2, x < -1
        #   x^2,   -1 <= x <= 1
        #   2 - x, x > 1
        # }
        
        piece1 = new_axes.plot(lambda x: -x - 2, x_range=[-5, -1], color=RED)
        piece2 = new_axes.plot(lambda x: x**2, x_range=[-1, 1], color=GREEN)
        piece3 = new_axes.plot(lambda x: 2 - x, x_range=[1, 5], color=BLUE)
        
        piecewise_formula = MathTex(
            "f(x) = \\begin{cases} -x - 2, & x < -1 \\\\ x^2, & -1 \\leq x \\leq 1 \\\\ 2 - x, & x > 1 \\end{cases}"
        ).to_corner(UL)
        
        self.play(Write(piecewise_formula))
        
        # Animate creation of each piece separately
        self.play(Create(piece1), run_time=1.5)
        self.play(Create(piece2), run_time=1.5)
        self.play(Create(piece3), run_time=1.5)
        
        # Mark the transition points
        point1 = new_axes.c2p(-1, (-1)**2)
        point2 = new_axes.c2p(1, 1**2)
        
        dot1 = Dot(point1, color=YELLOW)
        dot2 = Dot(point2, color=YELLOW)
        
        self.play(Create(dot1), Create(dot2))
        
        # Highlight the discontinuity at x = -1
        x_val = -1
        y_val1 = -x_val - 2  # Value from the left piece
        y_val2 = x_val**2    # Value from the right piece
        
        left_point = new_axes.c2p(x_val, y_val1)
        right_point = new_axes.c2p(x_val, y_val2)
        
        # Connect with dashed line to show discontinuity
        discontinuity = DashedLine(left_point, right_point, color=YELLOW)
        
        discontinuity_label = Text("Discontinuity", font_size=24, color=YELLOW).next_to(discontinuity, LEFT)
        
        self.play(
            Create(discontinuity),
            Write(discontinuity_label)
        )
        
        self.wait(2)
        
        # Final message
        final_title = Text("Function Visualization Complete", font_size=48)
        final_subtitle = Text("Use these techniques to visualize any 2D function", font_size=32).next_to(final_title, DOWN)
        
        self.play(
            FadeOut(new_axes),
            FadeOut(new_axes_labels),
            FadeOut(title),
            FadeOut(piecewise_formula),
            FadeOut(piece1),
            FadeOut(piece2),
            FadeOut(piece3),
            FadeOut(dot1),
            FadeOut(dot2),
            FadeOut(discontinuity),
            FadeOut(discontinuity_label)
        )
        
        self.play(Write(final_title))
        self.play(FadeIn(final_subtitle))
        self.wait(2)


class AnimatedFunctionDrawing(Scene):
    def construct(self):
        # Title
        title = Text("Drawing Functions with Manim", font_size=48)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Setup axes
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={"color": BLUE},
            x_length=10,
            y_length=6
        )
        
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        self.play(Create(axes), Write(axes_labels))
        
        # Create function with parameter
        def param_func(x, t):
            return np.sin(x + t*0.1) * np.cos(t*0.1)
        
        # Create initial graph
        t_value = 0
        graph = axes.plot(lambda x: param_func(x, t_value), color=RED)
        graph_label = MathTex(f"f(x) = \\sin(x) \\cdot \\cos(0)", color=RED).to_corner(UL)
        
        self.play(Create(graph), Write(graph_label))
        
        # Animate the function over time
        graphs = []
        labels = []
        
        for i in range(1, 61):
            t_value = i
            new_graph = axes.plot(lambda x: param_func(x, t_value), color=RED)
            new_label = MathTex(f"f(x) = \\sin(x + {t_value/10:.1f}) \\cdot \\cos({t_value/10:.1f})", color=RED).to_corner(UL)
            
            graphs.append(new_graph)
            labels.append(new_label)
        
        # Animate the transformation
        for i in range(len(graphs)):
            self.play(
                Transform(graph, graphs[i]),
                Transform(graph_label, labels[i]),
                run_time=0.1
            )
        
        self.wait(1)
        
        # Clear for next demonstration
        self.play(
            FadeOut(graph),
            FadeOut(graph_label)
        )
        
        # Demonstrate parametric curves
        param_title = Text("Parametric Curves", font_size=36).to_edge(UP)
        self.play(Write(param_title))
        
        # Create a parametric curve (circle)
        circle = ParametricFunction(
            lambda t: axes.c2p(2*np.cos(t), np.sin(t)),
            t_range=[0, TAU],
            color=YELLOW
        )
        
        circle_eq = MathTex("\\begin{cases} x = 2\\cos(t) \\\\ y = \\sin(t) \\end{cases}", color=YELLOW).to_corner(UL)
        
        self.play(Write(circle_eq))
        self.play(Create(circle), run_time=2)
        self.wait(1)
        
        # Add a moving point on the parametric curve
        dot = Dot(color=RED)
        dot.move_to(circle.point_from_proportion(0))
        
        self.play(Create(dot))
        
        # Animate the dot moving along the curve
        self.play(
            MoveAlongPath(dot, circle),
            run_time=4,
            rate_func=linear
        )
        
        self.wait(1)
        
        # Clear everything
        self.play(
            FadeOut(VGroup(axes, axes_labels, circle, dot, circle_eq, param_title))
        )
        
        # Final message
        final_text = Text("Create your own function animations with Manim!", font_size=36)
        self.play(Write(final_text))
        self.wait(2)
        self.play(FadeOut(final_text))


class PolarFunctionVisualization(Scene):
    def construct(self):
        # Setup
        title = Text("Polar Functions", font_size=48)
        self.play(Write(title))
        self.wait(1)
        self.play(FadeOut(title))
        
        # Create polar axes
        polar_axes = PolarPlane(
            radius_max=3,
            size=6,
            radius_step=0.5,
            azimuth_units="PI radians",
            azimuth_step=PI/6,
            background_line_style={
                "stroke_opacity": 0.5,
                "stroke_width": 1
            }
        )
        
        axes_label = Text("Polar Coordinate System", font_size=24).to_edge(UP)
        
        self.play(
            Create(polar_axes),
            Write(axes_label)
        )
        self.wait(1)
        
        # Create a cardioid
        cardioid = polar_axes.plot_polar_graph(
            lambda theta: 1 + np.cos(theta),
            [0, TAU],
            color=RED
        )
        
        cardioid_label = MathTex("r = 1 + \\cos(\\theta)", color=RED).to_corner(UL)
        
        self.play(
            Write(cardioid_label),
            Create(cardioid),
            run_time=2
        )
        self.wait(1)
        
        # Create a rose curve
        self.play(FadeOut(cardioid))
        
        rose_curve = polar_axes.plot_polar_graph(
            lambda theta: 2 * np.cos(3*theta),
            [0, TAU],
            color=YELLOW
        )
        
        rose_label = MathTex("r = 2\\cos(3\\theta)", color=YELLOW).to_corner(UL)
        
        self.play(
            Transform(cardioid_label, rose_label),
            Create(rose_curve),
            run_time=2
        )
        self.wait(1)
        
        # Create a spiral
        self.play(FadeOut(rose_curve))
        
        spiral = polar_axes.plot_polar_graph(
            lambda theta: 0.1 * theta,
            [0, 6*TAU],
            color=GREEN
        )
        
        spiral_label = MathTex("r = 0.1\\theta", color=GREEN).to_corner(UL)
        
        self.play(
            Transform(cardioid_label, spiral_label),
            Create(spiral),
            run_time=3
        )
        self.wait(1)
        
        # Final cleanup
        self.play(
            FadeOut(polar_axes),
            FadeOut(cardioid_label),
            FadeOut(spiral),
            FadeOut(axes_label)
        )
        
        # Final message
        final_text = Text("Explore more polar functions!", font_size=36)
        self.play(Write(final_text))
        self.wait(2)
        self.play(FadeOut(final_text))