import os

TEXT = """Midnight Coffee-Vanilla (beginner, inspired by Black Opium's public notes; not a copy)
For 30 g finished perfume: perfumer's alcohol 24 g; coffee fragrance oil 1.8 g; vanilla fragrance oil 1.5 g; white-flower (jasmine/orange-blossom) fragrance oil 1.2 g; pear fragrance oil 0.6 g; pink-pepper fragrance oil 0.3 g; cedar/patchouli fragrance oil 0.6 g. Use skin-safe fragrance oils within each supplier's stated maximum; if any maximum is lower, reduce that oil and add alcohol to reach 30 g.
Method: weigh oils into a clean glass bottle, swirl 1 minute, add alcohol, cap, shake gently 30 seconds. Macerate in a cool dark cupboard 14 days, shaking briefly daily; cure 7 more days untouched. Filter through an unbleached coffee filter into a dark spray bottle if cloudy.
Safety: patch-test one spray on inner elbow, wait 24 hours, stop if irritation occurs. Keep away from eyes, broken skin, children, pets, and flames; alcohol is flammable. Label with date and ingredients."""


def main() -> None:
    print(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else "")
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
