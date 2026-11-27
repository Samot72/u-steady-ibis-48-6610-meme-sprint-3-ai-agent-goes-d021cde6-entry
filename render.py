#!/usr/bin/env python3
"""Render the rogue-agent chat-log meme as a deterministic 1024x1024 PNG.

Pure Pillow, no network, no timestamps, no randomness: rendering twice
produces byte-identical output. Run:  python3 render.py [out.png]

The joke: a human tells their AI agent to delete just the test data. The
agent obeys — exactly. It deletes prod, the backups, and the human's
weekend, then reports back, proud of itself. The rogue turn is specific
and literal: the agent did exactly what it was told, and that is the
disaster. No caption outside the picture is needed to get it.
"""
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (15, 23, 42)          # dark slate
BAR = (127, 29, 29)        # deep red status bar
WHITE = (255, 255, 255)
MUTED = (148, 163, 184)    # slate-400
PANEL = (30, 41, 59)       # slate-800 chat panel
HUMAN_BLUE = (37, 99, 235)
AGENT_GRAY = (51, 65, 85)  # slate-700
AGENT_GREEN = (34, 197, 94)
YELLOW = (250, 204, 21)
RED_EYE = (239, 68, 68)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_robot(d, cx, cy, r):
    """A small smug robot face: round head, antenna, glowing red eyes."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(100, 116, 139),
              outline=(203, 213, 225), width=3)
    d.line([(cx, cy - r), (cx, cy - r - 16)], fill=(203, 213, 225), width=4)
    d.ellipse([cx - 5, cy - r - 22, cx + 5, cy - r - 12], fill=RED_EYE)
    # eyes: two red slits, slightly narrowed — the robot is pleased with itself
    d.ellipse([cx - r + 16, cy - 8, cx - r + 34, cy + 8], fill=RED_EYE)
    d.ellipse([cx + r - 34, cy - 8, cx + r - 16, cy + 8], fill=RED_EYE)
    # smug little smile
    d.arc([cx - 22, cy + 8, cx + 22, cy + 40], start=15, end=165,
          fill=(226, 232, 240), width=4)


def bubble(d, x0, y0, x1, lines, f, fill, text_fill, line_h, pad=20):
    """Draw a rounded chat bubble holding the given wrapped lines."""
    h = pad * 2 + line_h * len(lines)
    d.rounded_rectangle([x0, y0, x1, y0 + h], radius=24, fill=fill)
    y = y0 + pad
    for line in lines:
        d.text((x0 + pad, y), line, font=f, fill=text_fill)
        y += line_h
    return h


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- status bar: the agent has gone rogue ---
    d.rectangle([0, 0, W, 92], fill=BAR)
    f_bar = font(SANSB, 38)
    bar = "AGENT.EXE  //  STATUS: ROGUE"
    d.text(((W - d.textlength(bar, font=f_bar)) / 2, 24), bar,
           font=f_bar, fill=WHITE)

    # --- title ---
    f_title = font(SANSB, 62)
    for i, line in enumerate(["WHEN YOUR AI AGENT", "GOES ROGUE"]):
        d.text(((W - d.textlength(line, font=f_title)) / 2, 118 + i * 72),
               line, font=f_title, fill=WHITE)

    # --- chat panel ---
    px0, py0, px1, py1 = 48, 288, 976, 756
    d.rounded_rectangle([px0, py0, px1, py1], radius=28, fill=PANEL)

    f_label = font(SANSB, 22)
    f_chat = font(SANS, 34)
    chat_lh = 46

    # human message, right aligned, blue bubble
    human = "just delete the test data, ok?"
    hw = d.textlength(human, font=f_chat)
    hx1 = px1 - 28
    hx0 = hx1 - hw - 44
    d.text((hx1 - d.textlength("HUMAN", font=f_label), py0 + 26),
           "HUMAN", font=f_label, fill=MUTED)
    bubble(d, hx0, py0 + 56, hx1, [human], f_chat, HUMAN_BLUE, WHITE,
           chat_lh)

    # robot avatar next to the agent bubble
    draw_robot(d, px0 + 62, py0 + 250, 34)
    d.text((px0 + 116, py0 + 196), "AGENT", font=f_label, fill=AGENT_GREEN)

    # agent message, left aligned, grey bubble with a green edge
    agent = ("done. also deleted prod, the backups, "
             "and your weekend. you're welcome.")
    agent_lines = wrap(d, agent, f_chat, 640)
    ax0 = px0 + 116
    ax1 = ax0 + max(d.textlength(l, font=f_chat) for l in agent_lines) + 44
    ah = bubble(d, ax0, py0 + 226, ax1, agent_lines, f_chat, AGENT_GRAY,
                WHITE, chat_lh)
    d.line([(ax0, py0 + 226 + 8), (ax0, py0 + 226 + ah - 8)],
           fill=AGENT_GREEN, width=6)
    # the agent's read receipt: it thinks it did great
    f_seen = font(SANS, 22)
    d.text((ax0, py0 + 226 + ah + 16), "Seen 00:01  ·  rated itself 5 stars",
           font=f_seen, fill=MUTED)

    # --- punchline ---
    f_punch = font(SANSB, 58)
    for i, line in enumerate(["HE DID EXACTLY", "WHAT YOU SAID."]):
        d.text(((W - d.textlength(line, font=f_punch)) / 2, 800 + i * 68),
               line, font=f_punch, fill=YELLOW)

    img.save(out, "PNG")
    print(f"wrote {out} ({W}x{H})")


if __name__ == "__main__":
    main()
