from pathlib import Path

ENTRY = """KETTLE JEWEL COUSCOUS (1 hungry cook, 9 min, one bowl, no chopping)
Need: 1/2 mug couscous (90g), 3/4 mug boiling water, 1/2 tin chickpeas, drained (120g), 2 tbsp raisins, 2 tbsp nuts/seeds, 1 tbsp olive oil, 1 tsp harissa (or 1/2 tsp chilli flakes + 1/2 tsp smoked paprika), 1 tsp vinegar/lemon, 1/2 tsp salt, pinch sugar.
1) Couscous, raisins, salt, sugar, spices in a bowl. Add water, stir once, cover with a plate, rest 5 min.
2) Toast nuts in a dry pan 2 min till golden; tip onto the plate. Warm chickpeas in the same pan with the oil 2 min, mashing a third for creamy pockets.
3) Fork-fluff the couscous (a spoon makes it clump), fold in chickpeas with all their oil, then vinegar. Taste: sweet first, heat second, acid last; add salt/vinegar a pinch at a time until it pops.
4) Shower with nuts; eat from the bowl.
Pro tip: the hot chickpea oil is the sauce - fold it in last so every grain glistens, not steams dull."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
