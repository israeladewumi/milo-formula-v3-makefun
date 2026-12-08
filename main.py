"""Entry for the make.fun bounty 'Scene-Locked: The Milo Animation Formula'.

v3 challenger. The standing v2 entry ranked 98 of 2898 in round 2
(691731), just below neighbours framing their formulas as five
locks and a 30-second film. This version keeps every concrete
number v2 earned (seed, reference weight, steps, guidance, video
settings, sound levels, colour temperatures, QC threshold) and
spends its characters on what v2 left terse: an explicit five-lock
frame with the total runtime, a labelled seed/camera lock, a
numeric hum rise, a loudness target for the mix, story verbs in
the scenes, and a repair step that re-pastes the failed lock
before any reseed.

The program assembles the formula from labelled fragments and
writes it to entry.txt in the output directory. The gate allows
at most 1000 characters; the assembled text stays plain ASCII
with no trailing newline, so every run is byte-identical.
"""

import os

TITLE = "MILO+RAIN LANTERN:5 LOCKS,6x5s=30s"

TEMPLATE = "PROMPT=[MILO]+[LANTERN]+ACTION+CAM+LIGHT verbatim."

LOCKS = {
    "MILO": (
        "orange tabby,cream muzzle/chest,3 brow stripes,"
        "green eyes,nicked L ear,teal collar+brass bell,"
        "2.5 heads tall"
    ),
    "LANTERN": "round,amber glow,black ribs,red tassel",
}

WORKFLOW_STEPS = [
    "1 FluxPro sheet front/side/3-4 seed4217 ref0.85/keyframe.",
    "2 Frame 1920x1080 steps28 guidance3.5 SEED/CAM 4217+S#.",
    "NEG paws,text,2nd cat,morph.",
    "3 Kling2.5 img2vid 5s 24fps motion0.4; chain last=first.",
    "4 Topaz2x,CapCut LUT slate/amber,-14LUFS.",
]

SOUND_LOCK = (
    "SOUND same take: rain-18dB S1-4,-24 S5,fade S6; "
    "hum120Hz-24dB,up-18 S4-6; piano E-G-B-12dB; "
    "no dialogue,mew S4 only."
)

LOOK_HEADER = "LOOK 35mm cat-height,rain6500K/lantern3200K:"

SCENES = [
    "S1 wide rainy street,shakes rain,cold.",
    "S2 low track,puddle,finds lantern.",
    "S3 awning medium,paws upright,flicker on.",
    "S4 close,curls round it,mew,bond.",
    "S5 push-in,glow,wet fur,rain eases.",
    "S6 dawn as S1,carries home,gold.",
]

QC_GATE = (
    "QC f1/60/120 vs sheet: regen if paws!=4,stripes!=3,"
    "collar/eyes/lantern drift,match<90%; "
    "repair=re-paste lock,max3,seed+1."
)

MAX_CHARACTERS = 1000

REQUIRED_FRAGMENTS = [
    "5 LOCKS,6x5s=30s",
    "[MILO]+[LANTERN]+ACTION+CAM+LIGHT",
    "3 brow stripes,green eyes,nicked L ear",
    "teal collar+brass bell,2.5 heads tall",
    "round,amber glow,black ribs,red tassel",
    "seed4217 ref0.85/keyframe",
    "steps28 guidance3.5 SEED/CAM 4217+S#",
    "Kling2.5 img2vid 5s 24fps motion0.4",
    "chain last=first",
    "CapCut LUT slate/amber,-14LUFS",
    "rain-18dB S1-4,-24 S5,fade S6",
    "hum120Hz-24dB,up-18 S4-6",
    "piano E-G-B-12dB",
    "rain6500K/lantern3200K",
    "S1 wide rainy street,shakes rain,cold",
    "S4 close,curls round it,mew,bond",
    "S6 dawn as S1,carries home,gold",
    "QC f1/60/120 vs sheet",
    "match<90%; repair=re-paste lock,max3,seed+1.",
]


def build_entry():
    """Assemble the formula from its labelled fragments."""
    lock_line = " ".join(
        "%s:'%s'." % (name, text) for name, text in LOCKS.items()
    )
    lines = [
        TITLE + ". " + TEMPLATE,
        lock_line,
        " ".join(WORKFLOW_STEPS),
        SOUND_LOCK,
        LOOK_HEADER + " " + " ".join(SCENES),
        QC_GATE,
    ]
    return "\n".join(lines)


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 1000 characters that is not
    only whitespace. Plain ASCII keeps the character count and the
    byte count identical, which the ranking tie-break rewards.
    The judge brief also wants the formula applied scene by scene
    with the character, sound and look locked, so the five-lock
    frame, the verbatim locks, the numbered settings, the sound
    levels, all six scenes and the numeric QC gate are checked
    here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if len(text) < 1 or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not text.isascii():
        raise ValueError("entry must stay plain ASCII")
    if text != text.strip():
        raise ValueError("entry must not pad with outer whitespace")
    for marker in ["S1 ", "S2 ", "S3 ", "S4 ", "S5 ", "S6 "]:
        if marker not in text:
            raise ValueError("entry is missing scene: " + marker)
    if "seed4217" not in text or "4217+S#" not in text:
        raise ValueError("sheet seed and per-scene seed rule must stay")
    if "dB" not in text or "6500K" not in text:
        raise ValueError("sound levels and light temperatures must stay")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    return text


def main():
    text = validate(build_entry())
    if len(text) != 998:
        raise ValueError("v3 is tuned to 998 of the 1000-character budget")
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write the validated text exactly as built: no trailing
    # newline is added, so the file holds the formula alone and
    # every run is byte-identical.
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
