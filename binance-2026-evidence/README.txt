BINANCE CASE STUDY SUPPORTING MATERIALS
Prepared November 29, 2026

Purpose
Reproduce the time-zone conversions and the interval calculation used in the working paper. This package records public-source descriptions and transcribed explorer overview fields, not original blockchain receipts, authorization envelopes or internal forensic artifacts.

Run
Use Python 3.11 or newer. Install the pinned timezone database with:
python -m pip install -r requirements.txt
Then run from this directory:
python normalize_timeline.py
python analyze_observations.py

The scripts create timeline_utc.json and observation_interval.json in this directory. Compare them with expected_timeline_utc.json and expected_observation_interval.json. Neither script connects to a blockchain or executes any transaction.

Inputs and provenance
sources.json contains the ten manuscript references and URLs. claim_register.json is the initial eight-claim evidence map with the subsequent explorer lookup noted. explorer_observations.json contains the two provider-display transcriptions and the unsuccessful lookup log. Source pages were read through the web tool; full authenticated source snapshots are not included. The code's original local-time inputs come from the company report and investigator article identified in sources.json.

Interpretation
The 13,776-second result is only an interval between two displayed timestamps. It is not an independently established attack duration, exposure window or incident-response delay. Bitquery's article and explorer share one provider. Setup/revocation labels originate in the investigator's account; full authorization payloads were not obtained. Failed lookups do not prove nonexistent transactions.

Review status
Independent review by the student authors remains pending. These files are prepared for the public binance-2026-evidence folder in AkhRustamCyber/Rustam on GitHub. The manuscript's final declaration must describe the verification actually performed. AI assistance was used in the research and drafting workflow.

Submission
These are supporting materials for an accessible evidence location. The course's Platon submission is one final PDF; this archive is not an additional Platon submission.
