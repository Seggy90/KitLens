# Everyday Apps | KitLens

Order BK-218 × 12. Synthetic labels. No edits to model output.

Reads after format normalization: 2/3. Correct routing: 3/3.

![Test label](../cases/0.png)

    {"raw": "PART ID: BK-218 | QTY: 12", "seconds": 34.238, "sha256": "590afd3f5af768eb60ef6bffc981773a412ee18ceeac370264e15f3f8f2089f4", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "image": "cases/0.png", "expected": "BK-218|12", "decision": "MATCH", "target": "MATCH", "corrections": [], "first_parser": "RETAKE", "normalized": "BK-218|12"}

![Test label](../cases/1.png)

    {"raw": "PART ID: BK-281 | QTY: 12", "seconds": 48.124, "sha256": "0da5ed978f27c0873de7a9427d3c8da9a1bb5bb222640f102a86071a9d9cdff7", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "image": "cases/1.png", "expected": "BK-281|12", "decision": "HOLD", "target": "HOLD", "corrections": [], "first_parser": "RETAKE", "normalized": "BK-281|12"}

![Test label](../cases/2.png)

    {"raw": "PART ID: BK-21 | QTY: 12", "seconds": 44.081, "sha256": "3d5d270d1a873731baa6a26050e6964913423e0c2b61039e4b91b4ce6880d49c", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "image": "cases/2.png", "expected": "?|12", "decision": "RETAKE", "target": "RETAKE", "corrections": [], "first_parser": "RETAKE", "normalized": "PART ID: BK-21 | QTY: 12"}

A fully formed but hallucinated ID may pass. Verify visually, especially where tape obscures print. A match refers only to the label, never to the contents.

## Development notes
The initial parser required bare fields. It rejected correctly read values with printed field names. After viewing the first results, we allowed the literal prefixes PART ID and QTY, then replayed the same raw strings. See first_parser for the original decisions. These are development examples, not an independent benchmark. No model output was overwritten. The occluded part is deliberately treated as unknown even if the model guesses the hidden digits. The processor warns that enable_thinking is ignored. The pinned chat template always sets non-thinking mode itself.

## Difficult case C
Expected ?|12. The sticker hides the final digit. The model returned a partial ID, BK-21, instead of marking uncertainty. The format check requested another photo, so the routing succeeded despite an extraction error. A plausible full guess could defeat this check. Next test: get a second view and record whether the full ID agrees. No human correction is counted toward these scores.
