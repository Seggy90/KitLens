# KitLens • Everyday Apps
A pre-event prototype for workshop receiving clerks. Two labels on similar parcels can differ by just two swapped digits. Compare a printed part ID and quantity with a purchase order, then verify visually before shelving. This prototype only handles AA-123 IDs and 1–99999 units. Never use it to approve installation, payment or stock changes automatically.

## Review in under a minute
Open KitLens.html in a browser for a self-contained offline replay. Choose A, B and C. Change the purchase quantity to 11 to see the comparison change without changing the model reading. Review the original response, record a correction if needed and export JSON before switching boxes. Offline upload supports manual inspection only. For fresh predictions use the local server below.

## Run locally
Python 3.12 on Linux x86-64. Use a virtual environment. The first live run downloads about 1.7 GB of weights from Hugging Face. CPU inference uses float32. CUDA with BF16 support can produce different answers. Allow enough memory for the model and activations. No API key or paid inference service is used.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m unittest -v
    python run.py --batch
    python run.py

Open http://127.0.0.1:8765 and press Read label with VisionPsy2. Use a cropped parcel label without private information, up to 8 MB and 18 megapixels. The first scan includes model loading. Stop with Ctrl+C. To use an existing model directory set KIT_MODEL to its path. Batch replaces runs.json and RESULTS.md. KitLens.html remains the frozen original snapshot. Rebuild it with python pack.py after a successful batch.

## What the model does
[VisionPsy2-850M](https://huggingface.co/qvac/VisionPsy2-850M) is the sole image reader. Transformers receives a single RGB image first and then the exact prompt in run.py. Thinking off, greedy decoding, 40 new tokens maximum. No OCR fallback, filenames, order, target values or expected outcomes enter the conversation. The parser only compares the two returned fields. It cannot discover a confident misread. Manual changes remain separate in the exported receipt. A missing or malformed answer routes to RETAKE. A valid different pair routes to HOLD. The model sees the label, not the parts inside.

## Provenance and limitations
Original synthetic parcel images generated with HTML and CSS, including a decorative stripe pattern. No real addresses or external user data. CPU test machine AMD EPYC 9V74, four PyTorch threads, Linux x86-64, Python 3.12.16. Checkpoint f394118eec4441c9a3f3e282402778f550ca8241. Verified model.safetensors SHA-256 bdf263427062f5db29127a40411503cdb52a9b57a30d972c4f5a77c323c90de3. Timings include preprocessing and generation after model load. Weights are not redistributed. See the model card for terms. Built with Codex assistance.

## Scope for January 11–17
This entire version predates the event. Preserve it as a baseline. During the event implement a second-photo verification workflow for occluded labels, block conflicting readings, and measure false matches and recovery on newly collected consented photographs. Include before/after commits and report misses. Do not submit this version unchanged. Publish code, test evidence and a public video under two minutes only after review.

## Evidence review
Run python verify.py to validate the saved image hashes and reproduce routing without inference. KitLens-demo.mp4 is an offline walkthrough of the three saved runs. It uses still frames from the app with captions. It is not a real-time recording. The original answer is retained, including field names. The parser was adjusted during development to accept those labels, so these three examples are not a blind evaluation. A manual retake request is logged as ?|?. Export before switching examples or rescanning, because the review history is session-local.
