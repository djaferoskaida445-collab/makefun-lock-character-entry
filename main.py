"""Lock the Character, Lock the Look — one entry line for the make.fun bounty (1,000 characters or fewer)."""

from pathlib import Path

ENTRY = "1) LOCK SHEET: original character 'Pip' — round face, teal bob, amber eyes, freckles, mustard hoodie, red sneakers, chibi 3-head proportions; front/side/back + 6 expressions, one palette. 2) ANCHORS in every prompt: same face/hair/outfit/palette/proportions; negative: no redesign, extra fingers, text, watermark. 3) SHOT TEMPLATE: [Pip anchors] + [action] + [camera: close/medium/wide, lens] + [lighting] + [flat 2D style]; reuse seed + reference images (LoRA/adapter if supported), same wardrobe/props/background. 4) TRANSITIONS: match pose/prop on cut, 6-frame morph only for magic. 5) SOUND: one voice profile (young, bright, fixed pitch/speed), record dialogue first, lip-sync to phonemes, ambience -24dB, music ducked under speech, SFX on action beats. 6) QC: upscale 2x, interpolate to 24fps, fix flicker/warped hands, export 1080p H.264. 7) FIX: drift=raise reference weight; voice shift=reuse profile; flicker=lower motion, add keyframes; lock one seed per scene."


def main() -> None:
    assert len(ENTRY) <= 1000
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
