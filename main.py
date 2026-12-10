import os

TEXT = """Baccarat Rouge 540 at Home — 30 ml EDP (20%)

Concentrate (6.0 ml): saffron CO2 0.3 ml, jasmine absolute 0.9 ml, amberwood 1.3 ml, ambergris tincture 0.6 ml, fir balsam absolute 0.6 ml, cedarwood Virginia 0.8 ml, sugar-cane accord (ethyl maltol 10%) 0.6 ml, ambroxan 0.5 ml, oakmoss absolute (IFRA low-atranol) 0.4 ml. Buy perfumery-grade oils from a fragrance supplier, never candle oils. Add 24.0 ml perfumer's alcohol (190 proof) and shake.

Macerate 6 weeks in a dark glass bottle, shaking once a week — the balsam and amber need the time. Chill-filter through coffee paper, then rest 48 hours before use.

Wear: 1–2 sprays on pulse points; it blooms warm and sweet, then dries down to amberwood and cedar. Store cool and dark. Safety: patch-test on your inner arm first; keep away from eyes and broken skin.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
