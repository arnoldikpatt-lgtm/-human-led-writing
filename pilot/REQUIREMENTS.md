# Converting evidence into software requirements

Maintain a private finding log: finding ID, count/denominator, observed or self-reported, affected stage, severity, evidence pointer, alternative explanations, candidate feature, acceptance test, decision and owner. Publish only safe aggregates.

Proposed triage rules for the ten-person pilot (not statistical thresholds):
- Any policy, privacy or factual-integrity failure: investigate immediately; block an affected release until addressed.
- Same setup or workflow friction in at least three participants: prioritize a fix and a regression case. A single serious accessibility blocker may also merit priority.
- Intentional mode skips are not errors. If repeatedly skipped because confusing, simplify or make optional and retest.
- High-rated feedback with repeated examples of independent application: preserve it; test whether it transfers to another task.
- Conflicting requests: investigate the underlying job and test alternatives; do not build all suggestions.
- Weak or incomplete learning evidence: improve measurement or instruction before claiming learning gains.

Requirement format: As a [writer], I need [capability] so I can [outcome]. Evidence: [finding IDs]. Acceptance: [observable behavior]. Risks/constraints: [privacy, accuracy, authorship]. Priority: [decision].

Example (hypothetical): Three of ten participants cannot tell whether they are approving a new idea or a copyedit. Requirement: clearly mark material changes and require separate approval. Acceptance: in a test, participants correctly distinguish the two and can reject a proposed idea without losing their draft. This is an example, not an observed finding.

Only build the web application after the pilot identifies repeatable user needs. Review findings with participants where possible; iterate the skill first. Maintain versioned changelog and rerun both deterministic and model behavior tests.
