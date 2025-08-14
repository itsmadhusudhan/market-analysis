from manim import *

class FinancialHighlights(Scene):
    def construct(self):
        self.camera.background_color = "#ffffff"
        # Title
        title = Text("Schilchar Technologies - Q1 FY26 Financial Highlights", font_size=36, color=BLACK, weight=BOLD, font="Microsoft Sans Serif")
        title.align_to(ORIGIN, UP)
        title.shift(UP * 2.5)
        self.play(Write(title))
        self.wait(0.5)

        img_path = "financial_highlights.png"
        img = ImageMobject(img_path).scale(0.5)
        img.next_to(title, DOWN, buff=1.2)
        self.play(FadeIn(img))
        self.wait(2)
