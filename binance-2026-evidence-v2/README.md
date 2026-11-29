# Binance case-study evidence, revision 2

Prepared 29 November 2026. This folder supersedes the earlier `binance-2026-evidence` package for the revised manuscript; the earlier commit remains a historical record.

## What this package establishes

It reproduces five local-time conversions, one subtraction of two recorded timestamp labels, and an eight-claim source-removal analysis. It does not reproduce the theft, authenticate forensic artifacts or measure incident-response latency. No code contacts a blockchain or sends transactions.

## Run

Python 3.11 or newer; the tested interpreter was Python 3.12.14 on Windows. No CPU-dependent performance claim is made. Install the pinned dependency, then run:

```
python -m pip install -r requirements.txt
python verify_reproduction.py
```

Expected: `PASS: manifest integrity and all three outputs match expected JSON...`

The checker validates local SHA-256 digests, copies inputs/code to a temporary directory and compares all three calculated JSON outputs to stored expected files. The expected dependency output implements the same declared set-removal rule; it is a consistency oracle, not an independent empirical validation. You may also run each of `normalize_timeline.py`, `analyze_observations.py` and `source_dependency.py` directly. They create their named output JSON files beside the scripts.

## Provenance and limitations

`source_verification.json` records the ten references, source type, relevant passage, verification status and DOI-access limits. Eight publication/specification pages were reopened in the final audit. Two explorer pages could not be reopened: `explorer_observations.json` preserves earlier transcriptions, not original receipts. The currently accessible Bitquery article repeats the two matching identifiers and time labels. Both surfaces are one provider, not independent corroboration. `final_access_audit.json` records that distinction. Full source pages are not archived here.

`timeline_inputs.json` preserves source IDs, local labels, zones and approximation qualifiers. The converter explicitly loads the pinned tzdata package's files, rather than the operating system's database. The five conversions are deterministic, not repeated incident measurements.

`claim_matrix.json` separates incident-assertion sources, protocol context and retained-field sources. `source_dependency.py` removes Binance [1] or the Bitquery group [8]-[10] from those declared sets. Empty remaining assertion sets mean absence of support in this selected corpus, not evidence that the event did not happen. No publisher independence, confidence score or causal prevention result is inferred from counts.

The earlier collection's HTTP403, timeout and inaccessible-page results remain in the original input file. No authorization lists, raw receipts, historical account code or internal device/access/signing logs were obtained. The paper's 13,776-second result is an interval between recorded labels, not a verified exposure window or response delay.

## Authorship and AI assistance

The student authors report jointly checking sources/information and discussing the incident and attack mechanisms. The manuscript records their contributions. AI assistance included source inspection, scripts, evidence organization, analysis and drafting. No claim that the authors personally ran all code is made by this README. They remain responsible for reviewing and defending the final paper.

## Submission

These are supporting materials. The university submission is one PDF uploaded by one member of the pair. The manuscript links to a fixed GitHub commit; do not substitute an earlier draft PDF.
