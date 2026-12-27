# KitLens · Check the right part arrived

**Everyday Apps | Pre-event prototype | QVAC VisionPsy2-850M**

A receiving clerk ordered **BK-218 × 12**. One carton reads **BK-281**. Another has a sticker over the last digit. KitLens reads the label without seeing the order, then shows why to hold the carton or request another photo.

[Download offline viewer](https://github.com/Seggy90/KitLens/raw/refs/heads/main/KitLens.html) · [35-second demo](KitLens-demo.mp4) · [Results](RESULTS.md) · [Model answers](runs.json)

Open the downloaded HTML in a browser. Select **Box C → Reveal uncovered label**. A single complete view requires visual confirmation. Use **Review or correct** to enter the visible reading in the format BK-218|12. Export both answers and your edits. The offline viewer replays evidence. Start the Python server for fresh inference on your photos.

| Test | Original CPU | 576 px CPU | Final routing before manual review |
|---|---:|---:|---|
| A · correct label | 34.238 s | 16.468 s | MATCH |
| B · digits transposed | 48.124 s | 20.228 s | HOLD |
| C · covered label | 44.081 s | 16.335 s | RETAKE |
| C · second view | — | 19.975 s | REVIEW |

These are single runs on synthetic labels. Mean first-view processing fell from 42.15 to 17.68 seconds. The model extracted 2 of 3 initial labels as expected. The comparison and format checks routed all three correctly. This small development set cannot predict field accuracy.

## Second-view policy
Select the same carton from a different angle. A duplicate file or incomplete follow-up prompts a retake. Conflicting complete readings stay on hold even after manual edits while both views are attached. A second view that disagrees with the order also stays on hold. An incomplete first view and a matching second view require manual review. Removing the second view clears manual edits. Export before switching or rescanning. No persistent audit store is included.

## Reproduce the review
Run `python verify.py` and `python -m unittest -v` without ML dependencies. For browser checks, install Playwright with `python -m pip install playwright`, run `python -m playwright install chromium`, then `python browser_checks.py` with port 8765 free. This test uses the recorded model outputs and simulated HTTP responses for conflict paths.

## Run locally
Python 3.12 on Linux x86-64. Use a virtual environment. The first live run downloads about 1.7 GB of weights from Hugging Face. CPU inference uses float32. CUDA with BF16 support can produce different answers. Allow enough memory for the model and activations. No API key or paid inference service is used.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m unittest -v
    python run.py --batch
    python run.py

Open http://127.0.0.1:8765 and press Read label with VisionPsy2. Use a cropped parcel label without private information, up to 8 MB and 18 megapixels. The first scan includes model loading. Stop with Ctrl+C. To use an existing model directory set KIT_MODEL to its path. Batch replaces runs.json, second.json and RESULTS.md. KitLens.html remains the frozen original snapshot. Rebuild it with python pack.py after a successful batch.

## What the model does
[VisionPsy2-850M](https://huggingface.co/qvac/VisionPsy2-850M) is the sole image reader. Transformers receives a single RGB image first and then the exact prompt in run.py. Thinking off, greedy decoding, 40 new tokens maximum. No OCR fallback, filenames, order, target values or expected outcomes enter the conversation. The parser only compares the two returned fields. It cannot discover a confident misread. Manual changes remain separate in the exported receipt. A missing or malformed answer routes to RETAKE. A valid different pair routes to HOLD. The model sees the label, not the parts inside.

## Provenance and limitations
Original synthetic parcel images generated with HTML and CSS, including a decorative stripe pattern. No real addresses or external user data. CPU test machine AMD EPYC 9V74, four PyTorch threads, Linux x86-64, Python 3.12.16. Checkpoint f394118eec4441c9a3f3e282402778f550ca8241. Verified model.safetensors SHA-256 bdf263427062f5db29127a40411503cdb52a9b57a30d972c4f5a77c323c90de3. Timings include preprocessing and generation after model load. Weights are not redistributed. See the model card for terms. Built with Codex assistance.

## Scope for January 11–17
This entire version predates the event. Preserve it as a baseline. During the event build multi-line order reconciliation and measure false matches and recovery on newly collected consented photographs. Include before/after commits and report misses. Do not submit this version unchanged. Publish code, test evidence and a public video under two minutes only after review.

## Evidence review
Run python verify.py to validate the saved image hashes and reproduce routing without inference. KitLens-demo.mp4 is an offline walkthrough of the three saved runs. It uses still frames from the app with captions. It is not a real-time recording. The original answer is retained, including field names. The parser was adjusted during development to accept those labels, so these three examples are not a blind evaluation. A manual retake request is logged as ?|?. Export before switching examples or rescanning, because the review history is session-local.
