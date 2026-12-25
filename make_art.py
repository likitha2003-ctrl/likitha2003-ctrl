"""Draws the project cards on the profile page into art/. The banner is edited by hand."""

from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "art"
PURPLE, CYAN, GREEN, PINK = "#6d28d9", "#0e7490", "#15803d", "#be185d"


def card(name: str, colour: str, title: str, big: str, lines: list[str], w: int = 600, h: int = 270, size: int = 78) -> None:
    """Write one dark card that glows in a colour, with a title, large words and a few lines of text."""
    y = 70 + size + 14
    body = "".join(f'<text x="34" y="{y + 44 + 31 * i}" font-size="23" fill="#e9e5f8">{escape(s)}</text>' for i, s in enumerate(lines))
    label = escape(f"{title}. {big}. {' '.join(lines)}")
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + 12}" role="img" aria-label="{label}"><defs>'
        f'<linearGradient id="g" x2="1" y2="1"><stop offset=".15" stop-color="#0d0b1f"/><stop offset="1" stop-color="{colour}"/></linearGradient></defs>'
        f'<g font-family="Segoe UI, Helvetica, Arial, sans-serif" fill="#fff"><rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="24" fill="url(#g)" stroke="{colour}" stroke-width="3"/>'
        f'<text x="34" y="56" font-size="26" font-weight="600">{escape(title)}</text><text x="32" y="{y}" font-size="{size}" font-weight="800">{escape(big)}</text>{body}</g></svg>',
        encoding="utf-8",
    )


def main() -> None:
    """Draw every card."""
    card("checker", PURPLE, "AI safety checker", "3 in 1", ["One website that runs three of these projects", "on a chatbot and marks its risky answers"])
    card("server", CYAN, "LLM job server", "38,812 jobs", ["All finished, though I killed a worker", "in every load test"])
    card("qa", GREEN, "Grounded QA", "13 of 13", ["Test questions with no source in the leaflets,", "all refused"])
    card("chatbots", PINK, "Chatbot safety eval", "11 of 16", ["Answers that encouraged people to replace", "someone or something with the bot"])
    small = {"w": 400, "h": 284, "size": 60}
    card("reviews", PINK, "App quit reasons", "30%", ["of low-star reviews of mental", "health apps complain about", "cost, more than anything else"], **small)
    card("screening", PURPLE, "Explainable screening", "Low income", ["A model that predicts", "depression scores works", "worst for this group"], **{**small, "size": 52})
    card("bias", CYAN, "LLM decision bias", "8 tricks", ["of wording on two small", "models, and no effect that", "passed the planned test"], **small)
    app = {"h": 242, "size": 50}
    card("suewho", PURPLE, "Built for TechExpo, IIT Guwahati", "SueWho", ["Describe a legal problem in English, Hindi or Hinglish and find the right Indian authority"], w=1200, h=216, size=54)
    card("codegraph", CYAN, "Built for HACKHAZARDS '26", "CodeGraph", ["Turns a GitHub repo into a graph that shows", "what breaks if you change a function"], **app)
    card("muleshield", GREEN, "Fraud detection", "MuleShield", ["Finds bank accounts used to move stolen", "money, and the network around them"], **app)
    card("lumina", PINK, "AI tutor", "Lumina", ["Notices through the webcam", "when you're stuck"], **app)
    card("replyiq", PURPLE, "Customer chat", "ReplyIQ", ["One inbox for WhatsApp, Instagram", "and website chat, with AI replies"], **app)


if __name__ == "__main__":
    main()
