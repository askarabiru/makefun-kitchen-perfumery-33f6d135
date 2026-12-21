from pathlib import Path
from os import environ

TEXT = "Midnight Coffee-Vanilla (beginner, inspired by Black Opium's public notes; not a copy)\nFor 30 g finished perfume: perfumer's alcohol 24 g; coffee fragrance oil 1.8 g; vanilla fragrance oil 1.5 g; white-flower (jasmine/orange-blossom) fragrance oil 1.2 g; pear fragrance oil 0.6 g; pink-pepper fragrance oil 0.3 g; cedar/patchouli fragrance oil 0.6 g. Use skin-safe fragrance oils within each supplier's stated maximum; if any maximum is lower, reduce that oil and add alcohol to reach 30 g.\nMethod: weigh oils into a clean glass bottle, swirl 1 minute, add alcohol, cap, shake gently 30 seconds. Macerate in a cool dark cupboard 14 days, shaking briefly daily; cure 7 more days untouched. Filter through an unbleached coffee filter into a dark spray bottle if cloudy.\nSafety: patch-test one spray on inner elbow, wait 24 hours, stop if irritation occurs. Keep away from eyes, broken skin, children, pets, and flames; alcohol is flammable. Label with date and ingredients."


def emit() -> str:
    target = environ.get("MAKEFUN_OUTPUT_DIR", "")
    if target:
        folder = Path(target)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(TEXT + chr(10), encoding="utf-8")
    return TEXT.strip()


if __name__ == "__main__":
    print(emit())
