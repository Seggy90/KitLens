# Everyday Apps | KitLens

Order BK-218 × 12. Synthetic labels. No edits to model output.

Reads after format normalization: 2/3. Correct routing: 3/3.

![Test label](cases/0.png)

    {"input_size": [576, 384], "raw": "PART ID: BK-218 | QTY: 12", "seconds": 16.468, "sha256": "590afd3f5af768eb60ef6bffc981773a412ee18ceeac370264e15f3f8f2089f4", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "normalized": "BK-218|12", "image": "cases/0.png", "expected": "BK-218|12", "decision": "MATCH", "target": "MATCH", "corrections": []}

![Test label](cases/1.png)

    {"input_size": [576, 384], "raw": "BK-281|12", "seconds": 20.228, "sha256": "0da5ed978f27c0873de7a9427d3c8da9a1bb5bb222640f102a86071a9d9cdff7", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "normalized": "BK-281|12", "image": "cases/1.png", "expected": "BK-281|12", "decision": "HOLD", "target": "HOLD", "corrections": []}

![Test label](cases/2.png)

    {"input_size": [576, 384], "raw": "PART ID: BK-21 | QTY: 12", "seconds": 16.335, "sha256": "3d5d270d1a873731baa6a26050e6964913423e0c2b61039e4b91b4ce6880d49c", "model": "qvac/VisionPsy2-850M", "revision": "f394118eec4441c9a3f3e282402778f550ca8241", "prompt": "Read the printed PART ID and QTY on this parcel. Ignore the lot and bin. If any character in a field is covered or unclear, use ? for that entire field. Do not guess. Output only PART ID and quantity separated by |, for example XY-345|7 or ?|7.", "device": "cpu", "dtype": "torch.float32", "system": "Linux-6.18.64-x86_64-with-glibc2.41", "packages": {"transformers": "5.27.1", "torch": "2.16.0+cpu", "torchvision": "0.29.2+cpu", "pillow": "13.0.0"}, "normalized": "PART ID: BK-21 | QTY: 12", "image": "cases/2.png", "expected": "?|12", "decision": "RETAKE", "target": "RETAKE", "corrections": []}

A fully formed but hallucinated ID may pass. Verify visually, especially where tape obscures print. A match refers only to the label, never to the contents.

## Recovery test • development data
![Same synthetic label with sticker removed](cases/second.png)

The first answer was PART ID: BK-21 | QTY: 12. One character was hidden. The model failed to signal uncertainty. The parser caught the incomplete ID. The uncovered view returned PART ID: BK-218 | QTY: 12 in 19.975 seconds. The UI moved from RETAKE to REVIEW. A human must verify the one complete reading. The demo uses a scripted manual confirmation, excluded from automated scoring. See [raw second view](second.json).

The initial parser was revised after inspecting the baseline outputs to accept field prefixes. No raw answers were edited. These are development cases, not held-out testing. Three first views were rerun at 576 × 384. One run per view, excluding model loading. Check the [baseline](baseline/runs.json). Duplicates, disagreement and unreadable follow-up tests use replayed answers. A false but plausible ID may pass. Image hashes only detect byte-identical duplicates. The application cannot establish that two photos depict the same object.
