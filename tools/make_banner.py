"""The profile banner: 'the chase' with the sunset-coral sausage dog.
Run: python tools/make_banner.py -> assets/banner.svg"""
from pathlib import Path
from make_combos import chase

SUNSET_CORAL = {"A": "#ff8c69", "a": "#d9624a", "E": "#7b2cbf", "Y": "#ffd60a"}

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets" / "banner.svg"
    out.write_text(chase(SUNSET_CORAL), encoding="utf-8")
    print("wrote", out.name)
