# Human-Led Writing v1.0.0

A portable, human-led method for improving thinking and writing against a real brief. Start with your own ideas, develop them, challenge them, and refine the expression. Use for essays, creative work, technical explanations, business writing, professional assessments and editorial practice.

**Status:** v1.0.0 pilot release. Local structural and deterministic checks are provided; model behavior, cross-platform performance and learning outcomes are not yet validated. No automatic telemetry.

## Quick start (no coding)

1. Download this repository. In an Agent Skills-compatible client, install or copy the entire `skills/human-led-writing` directory into the client's skills location. Installation varies by client; check its current documentation.
2. In a general chat that does not support skills, provide `skills/human-led-writing/SKILL.md` and the files in its `references/` directory. Instruct the assistant to follow the skill. This is a manual adaptation, not guaranteed equivalent behavior.
3. Provide the assignment or brief, your rough ideas or existing draft, any constraints and any assessment rules. You may use notes, a transcript or a screenshot if your client can read it.
4. Say what kind of help you want: assessment, Socratic, steelman, gap analysis, developmental editing, copyediting, voice editing or full workflow. Stop at any stage.
5. Check the evidence, approve substantive changes and make the final decisions yourself.

### Try it

> Use Human-Led Writing v1.0.0 in steelman mode. Here is my brief: [brief]. Here is my thinking: [notes]. Here are the assistance rules: [rules]. Help me strengthen my argument without writing the final response. Flag any new idea you introduce.

Do not paste confidential material into a public issue or upload it to an AI provider without permission. The skill does not submit work or collect usage data. The host AI provider may process or retain inputs under its own terms.

## What's inside

- `skills/human-led-writing/`: portable skill, stage contracts, domain profiles, evidence and voice controls, pilot templates, and optional local validator.
- `evaluation/`: synthetic regression cases, manual model evaluation and local deterministic tests.
- `pilot/`: facilitator guide, optional consent and feedback forms, analysis script and requirements decision process.
- `examples/`: fictional worked example.
- `.github/`: issue templates and deterministic checks for GitHub Actions.

## Pilot

Recruit 10 consenting adults with different writing tasks. Follow `pilot/PROTOCOL.md`. Participants keep their drafts private. Collect only approved, pseudonymous records. Do not claim improvement from self-report alone. Use the matched writing tasks and blinded review method described in the protocol.

## Local checks

Requires Python 3.10+ (standard library only).

```sh
python -m unittest discover -s evaluation -p 'test_*.py' -v
python skills/human-led-writing/scripts/check_output.py --help
python pilot/analyze.py --help
```

For model evaluation, follow `evaluation/README.md`. Local tests do not verify an AI model's reasoning, factual accuracy, or compliance.

## Contribute

Report bugs and propose improvements using the repository issue templates. Do not include private drafts, personal details, assessment content you lack permission to share, or secrets. See CONTRIBUTING.md.

## Dependencies

Agent Skills format: https://agentskills.io/specification. Optional voice editing interoperability with blader/humanizer (see `skills/human-led-writing/references/voice.md`). The external skill is not bundled or required. No runtime API, subscription, or network connection is required for the local tests. AI execution requires a compatible host or model.

## License

MIT, as described in LICENSE. External materials keep their own licenses. The project makes no warranty about assessment outcomes or model behavior.
