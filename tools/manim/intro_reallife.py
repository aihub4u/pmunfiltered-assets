# 3Blue1Brown-style hook: "Corporate PM" morphs into "Real-life PM" (Manim Community, MIT)
from manim import *
config.pixel_width, config.pixel_height, config.frame_rate = 1080, 1920, 30
config.frame_width = 9; config.frame_height = 16
NAVY, AMBER = "#0F1B2D", "#FFB020"
class Intro(Scene):
    def construct(self):
        self.camera.background_color = NAVY
        a = Text("Corporate PM", font="Poppins", weight=BOLD, color=WHITE).scale_to_fit_width(7.6).shift(UP * 1.6)
        icons_a = Text("office · sprints · status calls", font="Poppins", color="#A0ACBE").scale_to_fit_width(6.2).next_to(a, DOWN, buff=.55)
        b = Text("Real-life PM", font="Poppins", weight=BOLD, color=AMBER).scale_to_fit_width(7.8).shift(UP * 1.6)
        icons_b = Text("shaadi · groceries · Goa plan", font="Poppins", color=WHITE).scale_to_fit_width(6.6).next_to(b, DOWN, buff=.55)
        line = Line(LEFT * 3.9, RIGHT * 3.9, color=AMBER, stroke_width=14).next_to(b, DOWN, buff=.2)
        self.add(a, icons_a)
        self.wait(0.25)
        self.play(TransformMatchingShapes(a, b), FadeTransform(icons_a, icons_b), run_time=0.6, rate_func=smooth)
        self.play(Create(line), run_time=0.25)
        self.wait(0.3)
