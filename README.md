# Dictator Game

![Maturity: draft](https://img.shields.io/badge/Maturity-draft-64748b?style=flat-square&labelColor=111827)

| Field | Value |
|---|---|
| Name | Dictator Game |
| Version | v0.2.2-dev |
| URL / Repository | https://github.com/TaskBeacon/T000025-dictator-game |
| Short Description | Three-option allocation decisions (generous/equal/selfish) under different stake levels. |
| Created By | TaskBeacon |
| Date Updated | 2026-12-12 |
| PsyFlow Version | 0.1.9 |
| PsychoPy Version | 2025.1.1 |
| Modality | Behavior |
| Language | Chinese |
| Voice Name | zh-CN-YunyangNeural (voice disabled by default) |

## 1. Task Overview

This is a repeated, discrete-choice Dictator Game variant. On each trial, participants choose one of three allocation rules (generous, equal, selfish) for a given stake amount. Choices directly determine self and other payoffs without partner response stages.

## 2. Task Flow

![Task Flow](task_flow.png)

### Block-Level Flow

| Step | Description |
|---|---|
| 1. Schedule trials | `BlockUnit.generate_conditions()` generates balanced low/medium/high-stake trial sequences. |
| 2. Execute trials | `BlockUnit(...).run_trial(...)` executes stake prompt, decision, and outcome stages. |
| 3. Block summary | Allocation-type proportions and block-level earnings are shown. |
| 4. Final summary | Cumulative self/other totals are reported at task end. |

### Trial-Level Flow

| Step | Description |
|---|---|
| Stake prompt | Stake amount for current trial is shown. |
| Pre-decision fixation | Fixation before decision panel. |
| Allocation decision | Three-choice allocation panel is presented and response is captured. |
| Decision confirmation | Selected rule (or timeout fallback) is shown. |
| Outcome feedback | Trial and cumulative self/other amounts are shown. |
| Inter-trial interval | Fixation interval before next trial. |

### Controller Logic

| Component | Description |
|---|---|
| Stake schedule | Balances low/medium/high stake conditions. |
| Rule mapping | Maps chosen allocation type to `self_amount` and `other_amount`. |
| Totals | Updates cumulative self and other payoffs. |

### Runtime Context Phases

| Phase Label | Meaning |
|---|---|
| `stake_prompt` | Stake prompt stage. |
| `pre_decision_fixation` | Fixation before allocation choice. |
| `decision` | Three-option allocation decision stage. |
| `choice_feedback` | Decision confirmation stage. |
| `outcome_feedback` | Outcome feedback stage. |
| `iti` | ITI stage. |

## 3. Configuration Summary

### a. Subject Info

| Field | Description |
|---|---|
| `subject_id` | Participant identifier. |
| `subname` | Participant name token. |
| `age` | Participant age. |
| `gender` | Participant gender. |

### b. Window Settings

| Parameter | Value |
|---|---|
| `size` | `[1280, 720]` |
| `units` | `pix` |
| `screen` | `0` |
| `bg_color` | `gray` |
| `fullscreen` | `false` |
| `monitor_width_cm` | `35.5` |
| `monitor_distance_cm` | `60` |

### c. Stimuli

| Name | Type | Description |
|---|---|---|
| `stake_prompt_text` | text | Stake prompt shown before choice. |
| `decision_panel` | text | Three-option allocation panel. |
| `decision_*` | text | Choice confirmation screens. |
| `outcome_feedback` | text | Trial and cumulative payoff summary. |
| `fixation` | text | Central fixation marker. |

### d. Timing

| Phase | Duration |
|---|---|
| stake_prompt | 0.6 s |
| pre_decision_fixation | 0.5 s |
| decision | 2.2 s |
| choice_feedback | 0.5 s |
| outcome_feedback | 1.0 s |
| iti | 0.8 s |

### e. Data and trigger conventions

The full run has 3 × 24 trials. Each block has eight trials per stake. The shared task seed 25025 initializes PsyFlow block seeds. The built-in balanced schedule changes trial order from the older controller shuffle. Each row includes the actual block seed (`schedule_seed`), scalar stake condition, `subject_id`, `run_mode`, zero-based `trial_index` and one-based `planned_trial_index`.

Participants see neutral 甲, 乙 and 丙 options for 30%, 50% and 90% self-shares. F, Space and J correspond to the internal codes `generous`, `equal` and `selfish`. After a missed deadline, `choice=timeout`, `timed_out=true` and `choice_rt` is empty. The default settlement is recorded in `applied_choice=equal`. The realized ratio and both totals include default settlements. Choice shares use valid decisions only and display a dash if all decisions timed out. No partner response or monetary transfer occurs in the software.

Prompt codes are 20–22 and decision onsets are 30–32. Response and timeout use 50 and 51. Choice and outcome feedback use 52 and 53. The ITI uses 60. The desktop driver defaults to mock.

## 4. Methods (for academic publication)

Participants acted as allocators in a repeated Dictator Game. For each stake level, they selected one of three allocation rules that determined how many points they kept versus gave to the other party.

The task emphasizes unilateral social allocation behavior without reciprocal feedback. Trial-level logs include stake condition, selected rule, response timing, self payoff, other payoff, and cumulative totals.

The implementation supports `human`, `qa`, and `sim` modes with consistent trial flow and responder context annotations.
