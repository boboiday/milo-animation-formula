#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula entry."""

import os

ENTRY = (
    'MILO LOCK, verbatim every prompt: "round orange tabby, head:body 1:1.2, '
    "cream muzzle/chest/paws, three forehead stripes, nicked left ear, teal collar, "
    'brass bell, amber eyes; never scarf, clothes, extra stripes, long legs." '
    "6-view sheet (front/side/back/three-quarter), Midjourney v6.1 --ar 16:9 "
    "--seed 4177; --cref [sheet] --cw 100 per still, then Runway Gen-4 References "
    "+ still as first frame. Four scenes, 5s, 24fps, 1280x720, motion 4/10, "
    "locked 35mm (push-in S3 only); chain last frame to next first. "
    "S1 rainy street, trot left-to-right; S2 awning, finds rain lantern; "
    "S3 alley shelter, nose-touch, lantern wakes; S4 dawn walk home behind glow. "
    "Slate-blue rain, 2700K lantern key, wet reflections, daylight only S4. "
    "SOUND LOCK: no dialogue; felt piano+kalimba, D major, 72 BPM, same 4-note "
    "motif; rain -18 LUFS stereo, one thunder S1; lantern hum 196Hz "
    "sine+tremolo -24dB (+3dB S3); bell tick -20dB. Premiere, Topaz 2x, H.264. "
    "Reject any frame where a stripe, collar or proportion moves."
)


def main() -> None:
    lantern_text = ENTRY.encode("utf-8").decode("utf-8")
    if not lantern_text.strip() or not 1 <= len(lantern_text) <= 1000:
        raise SystemExit("the lantern formula slipped past its gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
