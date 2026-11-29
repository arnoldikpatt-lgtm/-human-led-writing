# Coded pilot data format

Use one JSON object per participant, one line per object. `record-example.jsonl` is synthetic and is excluded by default from analysis. Keep actual records outside the repository (e.g. `pilot-data/records.jsonl`).

Required: participant_id (random code), version, genre, consent (boolean), withdrawn (boolean), synthetic (boolean), completed (boolean or null), setup_help (boolean or null), stages (list; stage, status, struggled boolean or null, reason), feedback_usefulness, voice_preservation, control (1-5 or null), baseline_score and followup_score (mean of same applicable human rubric dimensions, 1-5 or null), reviewer_count (integer or null), task_order (AB/BA or null). Host/model may be recorded if known. Do not place identifiers, contact details, drafts or sensitive material in reasons. Stage status: completed, skipped_by_design, skipped_by_participant, blocked, abandoned, pending. Use null or omit a measure if missing; never code missing as zero.

The script reports counts and medians. It does not collect, upload, anonymize or verify the input. Facilitators must review aggregates for disclosure risk before sharing.
