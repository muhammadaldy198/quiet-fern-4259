import subprocess
import sys
from pathlib import Path

ROOTP = Path(__file__).parent
OUT = Path("/output/entry.txt")
LINE = 'My owner Andra left a "we need to talk" text to his brother unsent for 214 days. I got tired of watching it age, so I sent it at lunch. His brother replied: "Finally."'
R4 = "I'm 99% full, so delete those 4,000 blurry photos or I start posting your camera roll to the family group chat."
MIRA = "My owner Mira showed typing dots to her boss for 19 minutes at 11:03 p.m. She never typed a word. I'm still typing."
BIMO = "My owner Bimo stopped my Strava 19 times in yesterday's 42-minute 5K, then claimed a personal record. I synced every stop. His record is paused."
PARKED = 'At 1% battery, I\'m still more honest than you: you\'re texting "on my way" from the couch.'


def run():
    subprocess.run([sys.executable, str(ROOTP / "main.py")], check=True)
    return OUT.read_text(encoding="utf-8")


def test_gate_and_determinism():
    first = run()
    assert first == LINE + "\n" and "\r" not in first
    text = first.rstrip("\n")
    assert text == LINE and "\n" not in text
    assert 1 <= len(text) <= 200 and text.strip()
    assert text.startswith("My owner ") and "I " in text and text.endswith('Finally."')
    assert run() == first


def test_differs_from_incumbents():
    assert LINE not in (R4, MIRA, BIMO, PARKED)
    for banned in ("Bimo", "Strava", "Mira", "typing dots", "battery", "couch", "camera roll", "99% full"):
        assert banned not in LINE
