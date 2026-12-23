import os
from pathlib import Path

TEXT = "Santal 33 at the Kitchen Table (100 g batch)\nYou need a 0.1 g scale, glass bottle, gloves. Weigh: perfumer's alcohol 82 g; sandalwood oil 6.5 g; cedarwood oil 2.5 g; ambroxan 10% in DPG 3 g; papyrus accord 1.4 g; orris/iris butter 10% 1.2 g; leather accord 1 g; violet accord 0.8 g; cardamom oil 0.6 g; dipropylene glycol 1 g. Total 100 g.\nAdd the woody base first (sandalwood, cedar, ambroxan, leather, papyrus), swirl, then iris and violet, then cardamom last so its sparkle survives. Stir in DPG, pour in alcohol, cap and label with the date.\nMacerate in a cool dark cupboard 3-4 weeks, shaking gently daily the first week, then leave it to cure undisturbed; the pickle-sharp edges soften into creamy wood. Optional: chill overnight and coffee-filter.\nPatch-test warning: dab a drop inside the elbow, wait 24 hours, and do not wear if red or itchy. Keep away from eyes, flames and children; check each material's IFRA limit before use."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
