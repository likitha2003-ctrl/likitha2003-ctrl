"""Draws the banner and project cards on the profile page into art/."""

from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "art"
ACCENT, CARD, BORDER, TEXT, MUTED = "#c73300", "#f5f5f0", "#0a0a0a", "#0a0a0a", "#374151"


def text(x: int, y: int, size: int, colour: str, words: str, weight: int = 400) -> str:
    """Return one line of text."""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{colour}">{escape(words)}</text>'


def save(name: str, w: int, h: int, label: str, body: str) -> None:
    """Write one flat cream box with the given contents."""
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
        f'<g font-family="Segoe UI, Helvetica, Arial, sans-serif"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="4" fill="{CARD}" stroke="{BORDER}" stroke-width="2"/>'
        f"{body}</g></svg>\n",
        encoding="utf-8",
    )


def banner() -> None:
    """Draw the name and tagline."""
    tagline = "I test whether AI answers can be trusted."
    body = text(56, 72, 30, MUTED, "Hi, I'm") + text(52, 152, 88, TEXT, "Likitha", 800) + text(56, 208, 30, ACCENT, tagline)
    save("banner", 1200, 250, f"Hi, I'm Likitha. {tagline}", body)


def card(name: str, fact: str, title: str, lines: list[str]) -> None:
    """Draw one project: a short fact in the accent colour, the name, then what it does."""
    body = text(34, 54, 23, ACCENT, fact, 600) + text(33, 114, 46, TEXT, title, 700)
    body += "".join(text(34, 164 + 32 * i, 23, MUTED, line) for i, line in enumerate(lines))
    save(name, 600, 226, f"{title}. {fact}. {' '.join(lines)}", body)


def main() -> None:
    """Draw everything."""
    banner()
    card("codegraph", "Built for HACKHAZARDS '26", "CodeGraph", ["Turns a GitHub repo into a graph that shows", "what breaks if you change a function"])
    card("suewho", "Built for TechExpo, IIT Guwahati", "SueWho", ["Describe a legal problem in English, Hindi or", "Hinglish and find the right Indian authority"])
    card("server", "38,812 jobs finished", "LLM job server", ["Nothing was lost, though I killed a worker", "in every load test"])
    card("checker", "Three projects in one website", "AI safety checker", ["Runs three of my projects on a chatbot", "and marks its risky answers"])


if __name__ == "__main__":
    main()
