from manim import *
import csv

# Path to your audio file (rendered from the SSML)
AUDIO_FILE = "../outputs/avenue/avenue-studio-en-IN-Standard-B.mp3"

# CSV marker data
MARKERS_CSV = """Marker Name,Start Timecode,End Timecode,Color,Note
revenue,00:00:07:00,00:00:07:00,Green,
net_income,00:00:24:11,00:00:24:11,Green,
ebitda,00:00:32:08,00:00:32:08,Green,
pat,00:00:41:12,00:00:41:12,Green,
segment_revenue,00:00:43:22,00:00:43:22,Green,
"""

# Map each marker to the text to display
TEXT_MAP = {
    "revenue": "Revenue: ₹5,935.8 Cr (+16.9% YoY)",
    "net_income": "Net Income: ₹270.7 Cr (+6.8% YoY)",
    "ebitda": "EBITDA: ₹448.7 Cr (Margin 7.56%)",
    "pat": "PAT: ₹270.7 Cr (+6.8% YoY)",
    "segment_revenue": "Sales Segment Revenue: ₹5,935.8 Cr (+16.9% YoY)"
}

def timecode_to_seconds(tc: str):
    """Convert HH:MM:SS:FF to seconds (assuming 25fps)."""
    h, m, s, f = tc.split(":")
    total_seconds = int(h) * 3600 + int(m) * 60 + int(s) + int(f) / 25
    return total_seconds

class FinancialUpdate(Scene):
    def construct(self):
        # Set background color to "#fff"
        self.camera.background_color = "#fff"

        # Add audio
        self.add_sound(AUDIO_FILE, time_offset=0)

        # Parse markers
        reader = csv.DictReader(MARKERS_CSV.strip().split("\n"))
        markers = []
        for row in reader:
            markers.append({
                "name": row["Marker Name"],
                "start": timecode_to_seconds(row["Start Timecode"]),
                "text": TEXT_MAP[row["Marker Name"]],
                "color": row["Color"].lower()
            })

        print(markers)

        # Show intro text at center, then animate to top
        intro = Text(
            "Avenue Supermarts Limited — FY25 Results",
            font_size=36,
            font="Microsoft Sans Serif",
            color="#000"
        )
        self.play(Write(intro))
        self.wait(0.5)
        self.play(intro.animate.to_edge(UP))
        self.wait(markers[0]["start"] - 0.5)  # Wait until first cue

        # Loop over markers and show texts
        for i, marker in enumerate(markers):
            txt = Text(
                marker["text"],
                font_size=32,
                color="#000",
                font="Microsoft Sans Serif"
            )
            txt.move_to(DOWN)

            self.play(FadeIn(txt, shift=UP), run_time=0.5)

            # Wait until the next marker or end of audio
            if i < len(markers) - 1:
                duration = markers[i + 1]["start"] - marker["start"]
            else:
                duration = 67 - marker["start"]  # Total audio length 1:07
            self.wait(duration - 0.5)  # subtract fade time

            self.play(FadeOut(txt, shift=DOWN), run_time=0.5)

        # Outro
        outro = Text(
            "End of Update — Stay tuned for more!",
            font_size=28,
            font="Microsoft Sans Serif",
            color="#000"
        )
        self.play(FadeIn(outro, shift=UP), run_time=0.5)
        self.wait(2)
        self.play(FadeOut(outro, shift=DOWN), run_time=0.5)


# if __name__ == "__main__":
#     from manim import config, tempconfig, Scene
#     # config.pixel_height = 720
#     # config.pixel_width = 1280
#     # config.frame_rate = 30
#     config.output_file = "financial_update.mp4"
#     with tempconfig({"quality": "high_quality"}):
#         scene = FinancialUpdate()
#         scene.render()
