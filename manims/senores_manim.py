"""
Manim scene to animate Senores Q1 FY26 earnings narration.

Instructions:
1. Save your voice narration as `voice.mp3` in the same folder as this script.
2. Install Manim Community (tested with v0.17+): `pip install manim`
3. Render the animation (preview, low quality):
   manim -pql senores_manim.py SenoresEarnings

This scene will:
- Play the background narration (voice.mp3)
- Animate headline, key financial metrics with counting animations
- Show segment-wise bars and values
- Keep animations roughly synchronized with the audio by running animations while audio plays

You can tune timings to match your exact audio by adjusting the duration constants below.
"""
from manim import *

# Metrics (read from your narration)
REVENUE = 138.0  # Rs. Crs
REVENUE_GROWTH = 71.7  # percent YoY
NET_INCOME = 19.7  # Rs. Crs
NET_INCOME_GROWTH = 84.3  # percent YoY
EPS = 4.6
EPS_GROWTH = 35.3

REGULATED = 89.7
EMERGING = 28.98
OTHERS = 19.32

GROSS_MARGIN = 55.5
EBITDA_GROWTH = 60.3
PAT_GROWTH = 94.6

AUDIO_FILE = "../outputs/senoras/senoras-en-US-Neural2-A.mp3"  # place narration file here

# Adjust these durations to match your audio more closely
TOTAL_AUDIO_DURATION = 84.0  # seconds (approx). Update to actual duration for better sync.
INTRO_DURATION = 2.0
METRICS_SECTION_DURATION = 8.0
SEGMENT_SECTION_DURATION = 5.0
HIGHLIGHTS_DURATION = 3.0

class CountUpDecimal(DecimalNumber):
    """DecimalNumber that can be animated by a ValueTracker and formatter."""
    def __init__(self, value=0, num_decimal_places=1, **kwargs):
        super().__init__(value, num_decimal_places=num_decimal_places, **kwargs)

    def bind_to_tracker(self, tracker, format_fn=lambda v: f"{v:.1f}"):
        def update_text(mob):
            mob.set_value(tracker.get_value())
            # keep formatting consistent
            mob.set_value(float(format_fn(tracker.get_value())))
        self.add_updater(update_text)

class MetricCard(VGroup):
    def __init__(self, title:str, value:float, suffix:str = "", unit:str="Rs. Crs", **kwargs):
        super().__init__(**kwargs)
        self.title = Text(title, font_size=28)
        # use large decimal number for value
        self.value_tracker = ValueTracker(0)
        self.value_display = DecimalNumber(0, num_decimal_places=2, font_size=48)
        self.value_display.add_updater(lambda m: m.set_value(self.value_tracker.get_value()))
        self.suffix = Text(suffix, font_size=20)
        self.unit = Text(unit, font_size=20)

        col = VGroup(
            self.title,
            VGroup(self.value_display, self.unit).arrange(RIGHT, buff=0.3),
            self.suffix
        ).arrange(DOWN, aligned_edge=LEFT)

        rect = RoundedRectangle(height=2.2, width=5.5)
        rect.set_fill(opacity=0.06)
        rect.set_stroke(width=1)

        super().add(rect, col)
        col.move_to(rect.get_center())

    def animate_to(self, scene:Scene, target_value:float, run_time=2.0, **kwargs):
        scene.play(self.value_tracker.animate.set_value(target_value), run_time=run_time, **kwargs)

class SenoresEarnings(Scene):
    def construct(self):
        # Title / header
        title = Text("Senores: Q1 FY26 Results", font_size=56, weight=BOLD)
        subtitle = Text("Research-driven, formulation focused — Key numbers", font_size=24)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.3)
        header.to_edge(UP)

        # Add title
        self.play(FadeIn(header, shift=DOWN), run_time=INTRO_DURATION)

        # Start audio playback (non-blocking)
        try:
            self.add_sound(AUDIO_FILE)
        except Exception as e:
            # If add_sound not available in your environment, we'll continue silently.
            print("Warning: could not play audio in this environment:", e)

        # Metric cards
        revenue_card = MetricCard("Revenue", 0, suffix=f"({REVENUE_GROWTH:.1f}% YoY)")
        net_card = MetricCard("Net Income", 0, suffix=f"({NET_INCOME_GROWTH:.1f}% YoY)")
        eps_card = MetricCard("Earnings per Share", 0, suffix=f"({EPS_GROWTH:.1f}% YoY)", unit="")

        cards = VGroup(revenue_card, net_card, eps_card).arrange(RIGHT, buff=0.8)
        cards.next_to(header, DOWN, buff=1)

        self.play(LaggedStartMap(FadeIn, cards, lag_ratio=0.25), run_time=1.5)

        # Animate numbers concurrently with the audio. Tune run_time accordingly.
        self.play(
            revenue_card.value_tracker.animate.set_value(REVENUE),
            net_card.value_tracker.animate.set_value(NET_INCOME),
            eps_card.value_tracker.animate.set_value(EPS),
            run_time=METRICS_SECTION_DURATION,
            rate_func=rush_into
        )

        # Add small pulse on growth suffixes
        for card, grow in [(revenue_card, REVENUE_GROWTH), (net_card, NET_INCOME_GROWTH), (eps_card, EPS_GROWTH)]:
            grow_text = Text(f"↑ {grow:.1f}% YoY", font_size=18).next_to(card, DOWN, buff=0.2)
            grow_text.set_color(GREEN)
            self.play(FadeIn(grow_text), run_time=0.4)
            self.play(grow_text.animate.shift(UP * 0.15).scale(1.05).set_opacity(0.95), run_time=0.6)

        self.wait(0.4)

        # Segment-wise performance visualization
        seg_title = Text("Segment-wise Revenue", font_size=36)
        seg_title.to_edge(LEFT).shift(DOWN*0.5 + RIGHT*0.5)
        self.play(Write(seg_title), run_time=0.6)

        # Compute proportions for bars
        total_segments = REGULATED + EMERGING + OTHERS
        regulated_prop = REGULATED / total_segments
        emerging_prop = EMERGING / total_segments
        others_prop = OTHERS / total_segments

        # Create bars with labels
        max_bar_width = 6.5
        regulated_bar = Rectangle(height=0.6, width=max_bar_width * regulated_prop)
        regulated_bar.set_fill(opacity=0.7)
        regulated_label = VGroup(Text("Regulated Markets", font_size=22), Text(f"Rs. {REGULATED:.2f} Crs", font_size=20))
        regulated_group = VGroup(regulated_label, regulated_bar).arrange(RIGHT, buff=0.6)

        emerging_bar = Rectangle(height=0.6, width=max_bar_width * emerging_prop)
        emerging_bar.set_fill(opacity=0.6)
        emerging_label = VGroup(Text("Emerging Markets", font_size=22), Text(f"Rs. {EMERGING:.2f} Crs", font_size=20))
        emerging_group = VGroup(emerging_label, emerging_bar).arrange(RIGHT, buff=0.6)

        others_bar = Rectangle(height=0.6, width=max_bar_width * others_prop)
        others_bar.set_fill(opacity=0.5)
        others_label = VGroup(Text("Others", font_size=22), Text(f"Rs. {OTHERS:.2f} Crs", font_size=20))
        others_group = VGroup(others_label, others_bar).arrange(RIGHT, buff=0.6)

        segs = VGroup(regulated_group, emerging_group, others_group).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        segs.next_to(cards, DOWN, buff=1)

        # Animate bars growing from zero width
        for g in segs:
            bar = g[1]
            bar.width = 0.01 * max_bar_width  # start tiny
            bar.set_width(0.01)

        self.play(
            *[bar.animate.set_width(bar.get_width()) for bar in [regulated_bar, emerging_bar, others_bar]],
            run_time=SEGMENT_SECTION_DURATION
        )

        # Bring in the actual groups (labels + bars)
        self.play(LaggedStart(*[FadeIn(g, shift=LEFT) for g in segs], lag_ratio=0.15), run_time=1.0)

        # Highlight the largest segment briefly
        self.play(regulated_bar.animate.scale(1.03).set_opacity(1), run_time=0.4)
        self.play(regulated_bar.animate.scale(0.97), run_time=0.3)

        # Show notable highlights as bullet points
        highlights = VGroup(
            Text(f"Revenue from operations grew {63.9:.1f}% YoY", font_size=22),
            Text(f"Gross margin: {GROSS_MARGIN:.1f}%", font_size=22),
            Text(f"EBITDA grew {EBITDA_GROWTH:.1f}% YoY, PAT grew {PAT_GROWTH:.1f}% YoY", font_size=22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        highlights.next_to(segs, RIGHT, buff=1.0)
        self.play(FadeIn(highlights, shift=RIGHT), run_time=HIGHLIGHTS_DURATION)

        # Final outtro: company outlook
        outlook_box = Rectangle(width=12, height=1.6)
        outlook_box.set_fill(opacity=0.06)
        outlook_text = Text("Outlook: Focus on niche products, R&D & partnerships. No forward guidance provided.", font_size=20)
        outlook = VGroup(outlook_box, outlook_text)
        outlook.next_to(highlights, DOWN, buff=0.6)
        self.play(FadeIn(outlook), run_time=1.0)

        # A simple outro fade
        self.play(FadeOut(VGroup(cards, segs, highlights, outlook, header), shift=DOWN), run_time=1.2)
        self.play(Write(Text("Thank you for watching", font_size=32)), run_time=0.8)
        self.wait(1.0)

# End of script

if __name__ == "__main__":
    from manim import config, tempconfig, Scene
    # config.pixel_height = 720
    # config.pixel_width = 1280
    # config.frame_rate = 30
    config.output_file = "senores_earnings.mp4"
    with tempconfig({"quality": "high_quality"}):
        scene = SenoresEarnings()
        scene.render()
