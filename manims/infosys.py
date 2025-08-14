from tkinter import CENTER
from manim import *

def escape_latex(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    return text

class QuoteBox(VGroup):
    def __init__(self, text: str, width: float = 10, **kwargs):
        super().__init__(**kwargs)

        text = escape_latex(text)

        # Force text mode, bold + italic + proper curly quotes
        latex_text = rf"\parbox{{{width}cm}}{{\centering\textnormal{{\textbf{{\textit{{``{text}''}}}}}}}}"

        quote_text = Tex(
            latex_text,
            font_size=24,
            color=BLACK
        )

        box = Rectangle(
            width=quote_text.width + 0.6,
            height=quote_text.height + 0.6,
            stroke_color=BLACK,
            stroke_width=2,
            fill_color=WHITE,
            fill_opacity=1
        )

        self.add(box, quote_text)
        # self.arrange(CENTER, buff=0)

class InfosysNarration(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        audio_file = "infosys-groq-final-en-US-Polyglot-1.mp3"
        self.add_sound(audio_file, time_offset=2)

        title_text = "Infosys Q1 FY26 Earnings Highlights"
        title = Text(title_text, font_size=48, color=BLACK, font="Microsoft Sans Serif")
        title_bg = Rectangle(width=title.width + 0.5, height=title.height + 0.3,
                             color=WHITE, fill_opacity=1)
        title_group = VGroup(title_bg, title)
        title_group.move_to(ORIGIN)

        self.add(title_bg, title)
        self.wait(0.5)
        self.play(
            title.animate.scale(0.5).to_corner(UL),
            title_bg.animate.scale(0.5).to_corner(UL),
            run_time=1
        )
        self.wait(0.5)

        segments = [
            {"start": 1, "end": 11.056, "markName": "intro-strong-start",
             "text": "Infosys reported a strong start to its financial year, with revenues growing 2.6% sequentially and 3.8% year-on-year in constant currency terms."},
            {"start": 11.056, "end": 28.760, "markName": "broad-based-growth",
             "text": "The company's revenue growth was broad-based across large five industry groups and large geographies. In terms of financial highlights, Infosys reported large deals worth $3.8 billion and an operating margin of 20.8%."},
            {"start": 28.760, "end": 42.783, "markName": "free-cash-flow",
             "text": "The company's free cash flow was $884 million, a significant achievement. Segment-wise, Financial Services showed strong traction in North America, with clients focused on cost and efficiency."},
            {"start": 42.783, "end": 59.024, "markName": "sector-softness",
             "text": "However, the company faced softness in certain areas of Manufacturing and Communications. The management remains optimistic about the future, with good demand for AI agents, having built 300 agents across business operations and IT areas."},
            {"start": 59.024, "end": 71.082, "markName": "ceo-quote", "type": "quote",
             "text": "Infosys' CEO and MD, Salil Parekh, stated, \"They had a strong start to their financial year, with broad-based growth across their large five industry groups and large geographies.\""},
            {"start": 71.082, "end": 93.855, "markName": "guidance",
             "text": "The company expects to maintain its momentum in the coming quarters, with a focus on enterprise AI, cloud, and data analytics. Infosys' revenue growth guidance for FY26 is 1% to 3% in constant currency terms, and the margin guidance is 20% to 22% for FY26."},
            {"start": 93.855, "end": 107.229, "markName": "growth-confidence",
             "text": "Despite challenges such as client caution on discretionary spending and uncertainty around tariffs and geopolitical tensions, Infosys remains confident in its ability to deliver strong growth and improve margins."},
            {"start": 107.229, "end": 126.0, "markName": "conclusion",
             "text": "In conclusion, Infosys' Q1 FY26 earnings report showcases a strong start to the financial year, with positive trends in Financial Services and North America, and increasing adoption of AI. The company is well-positioned to maintain its momentum and deliver strong growth in the coming quarters."}
        ]

        audio_start_offset = 0 # we start audio at 0

        for seg in segments:
            wait_time = seg["start"] - (self.renderer.time - audio_start_offset)
            if wait_time > 0:
                self.wait(wait_time)

            if seg.get("type") == "quote":
                content = QuoteBox(seg["text"])
            else:
                content = Tex(
                    rf"\parbox{{10cm}}{{\centering {escape_latex(seg['text'])}}}",
                    tex_environment="flushleft",
                    font_size=24,
                    color=BLACK
                )
            content.move_to(ORIGIN)

            self.play(FadeIn(content), run_time=0.6)
            display_time = seg["end"] - seg["start"] - 1.2
            # start end
            print(f"seg['start'] - seg['end']: {seg['start']} - {seg['end']}")
            if display_time > 0:
                self.wait(display_time)
            self.play(FadeOut(content), run_time=0.6)
        self.play(FadeOut(title), FadeOut(title_bg), run_time=1.0)

        thanks_text = Text("Thanks for watching!", font_size=40, color=BLACK, font="Microsoft Sans Serif")
        thanks_text.move_to(ORIGIN)
        self.play(FadeIn(thanks_text, shift=UP), run_time=1.2)
        self.wait(1)


# from manim import *

# # ---------- CONFIG ----------
# # Audio total length
# AUDIO_FILE = "infosys-groq-final-en-US-Polyglot-1.mp3"
# TOTAL_AUDIO_LENGTH = 126  # seconds

# slides = [
#     {"start": 1.62, "end": 22.98, "new": ["Growth 2.6% QoQ", "Growth 3.8% YoY"]},
#     {"start": 22.98, "end": 35.08, "new": ["Deals $3.8B", "Margin 20.8%"]},
#     {"start": 35.08, "end": 45.44, "new": ["Free Cash Flow $884M"]},
#     {"start": 45.44, "end": 55.37, "new": ["AI Agents 300"]},
#     {"start": 80.51, "end": 92.19, "new": ["Guidance 1%-3% Growth, 20%-22% Margin"]},
#     {"start": 92.19, "end": 100.80, "new": ["Confidence Badge"]},
#     {"start": 100.80, "end": 118.21, "new": ["Final Summary Highlight"]},
#     {"start": 118.21, "end": 126.00, "new": ["End Logo"]}
# ]

# class InfosysQ1(Scene):
#     def construct(self):
#         self.camera.background_color = WHITE  # Set background color to white
#         self.add_sound(AUDIO_FILE, time_offset=0)

#         # Heading
#         heading = Text("Infosys Q1 FY26 – Strong Start", font_size=40, weight=BOLD, color=BLACK)
#         heading.to_edge(UP)
#         self.play(FadeIn(heading))

#         # Store persistent elements
#         persistent_elements = []
#         metric_count = 0

#         for slide in slides:
#             new_items = slide["new"]

#             for item in new_items:
#                 # Detect metric vs badge
#                 if any(word in item for word in ["Growth", "$", "%", "AI"]):
#                     # Dynamically place circles in a row
#                     x_offset = -5 + metric_count * 2  # 2 units apart horizontally
#                     y_offset = 2.5
#                     circle = Circle(radius=0.6, color=BLUE).move_to([x_offset, y_offset, 0])

#                     # Wrap text to fit inside circle
#                     label = Text(item, font_size=20, color=BLACK).scale(0.7)
#                     label.move_to(circle.get_center())

#                     group = VGroup(circle, label)
#                     self.play(FadeIn(group, scale=0.8))
#                     persistent_elements.append(group)
#                     metric_count += 1
#                 else:
#                     badge = RoundedRectangle(corner_radius=0.2, width=6, height=1.2, color=YELLOW)
#                     badge_text = Text(item, font_size=28, color=BLACK).move_to(badge.get_center())
#                     badge_group = VGroup(badge, badge_text).to_edge(DOWN)
#                     self.play(FadeIn(badge_group, shift=DOWN * 0.5))
#                     persistent_elements.append(badge_group)

#             # Wait until next slide change
#             wait_time = slide["end"] - slide["start"]
#             if wait_time > 0:
#                 self.wait(wait_time)

#         self.wait(1)
