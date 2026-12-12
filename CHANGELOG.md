# CHANGELOG

## [Unreleased]

- Use BlockUnit scheduling with task seed 25025 and record the block seed. Historical controller-based trial order differs.
- Separate missed responses from equal allocations, retain default equal settlement, and calculate shares among respondents per block.
- Replace evaluative wording and feedback colors with neutral labels. Validate key mappings, displayed ratios and stake levels.

## [v0.2.3-dev] - 2026-03-02

### Changed
- Standardized `main.py` into the single-flow runtime pattern for `human|qa|sim` execution.
- Rewrote `src/run_trial.py` to remove residual legacy phase labels and use dictator-game states only:
  - `stake_prompt`, `pre_decision_fixation`, `decision`, `choice_feedback`, `outcome_feedback`, `inter_trial_interval`.
- Removed UTF-8 BOM from `src/run_trial.py` so static localization/schema parsing works.
- Updated references artifacts to current contract schema:
  - required table columns in `references.md`,
  - required `## Mapping Table` sections and column schemas in mapping docs,
  - required `## 1`..`## 8` audit sections including architecture and inference log.

### Validation
- `python C:\\Users\\frued\\.codex\\skills\\task-build\\scripts\\check_task_standard.py --task-path e:\\Taskbeacon\\T000025-dictator-game`
- `python -m psyflow.validate e:/Taskbeacon/T000025-dictator-game`
- `psyflow-qa e:/Taskbeacon/T000025-dictator-game --no-maturity-update`
- `python main.py sim --config config/config_scripted_sim.yaml`
- `python main.py sim --config config/config_sampler_sim.yaml`

## [v0.2.2-dev] - 2026-02-19

### Changed
- Repaired runtime phase semantics to dictator-specific labels:
  - `stake_prompt -> pre_decision_fixation -> decision -> choice_feedback -> outcome_feedback -> iti`.
- Replaced legacy `cue_text` stimulus key with `stake_prompt_text` across all configs and runtime bindings.
- Updated timing keys to paradigm-specific names with backward-compatible fallbacks in `src/run_trial.py`:
  - `stake_prompt_duration`, `pre_decision_fixation_duration`, `choice_feedback_duration`, `outcome_feedback_duration`.
- Renamed prompt/feedback triggers to non-MID labels in configs:
  - `*_prompt_onset`, `choice_feedback_onset`.
- Updated sampler responder to act on `phase == "decision"` instead of legacy `target`.
- Rewrote `references/task_logic_audit.md` and `references/stimulus_mapping.md` with literature-first dictator-game logic and concrete stimulus mapping.
- Synced README task-flow documentation with the repaired phase/state names.

## [v0.2.1-dev] - 2026-02-19

### Changed
- Rebuilt literature bundle with task-relevant curated papers and regenerated reference artifacts.
- Replaced corrupted `references/task_logic_audit.md` with a full state-machine audit.
- Updated `references/stimulus_mapping.md` to concrete implemented stimulus IDs per condition.
- Synced metadata (`README.md`, `taskbeacon.yaml`) with current configuration and evidence.


All notable development changes for `T000025-dictator-game` are documented here.

## [v0.2.0-dev] - 2026-02-18
### Added
- Dictator-game specific controller for stake scheduling and self/other payoff accounting.
- Dictator-game specific sampler responder with three-way softmax choice policy.

### Changed
- Replaced placeholder MID-style logic with true Dictator Game flow:
  - three-option allocation decision (generous/equal/selfish),
  - direct payoff mapping without partner response,
  - cumulative self/other totals tracked per trial.
- Rebuilt `src/run_trial.py` to sequence:
  - cue -> anticipation -> decision(target) -> decision feedback -> outcome feedback -> iti.
- Updated `main.py` block summaries to dictator metrics (choice rates, block and cumulative payoffs).
- Rewrote all config profiles to split human/qa/scripted-sim/sampler-sim usage with clear section comments.
- Rewrote README to standardized auditable format (`## 1`..`## 4`).

### Fixed
- Removed adaptive target-duration and hit/miss logic unrelated to Dictator Game.

### Validation
- `python -m psyflow.validate e:/Taskbeacon/T000025-dictator-game`
- `python main.py qa --config config/config_qa.yaml`
- `python main.py sim --config config/config_scripted_sim.yaml`
- `python main.py sim --config config/config_sampler_sim.yaml`
