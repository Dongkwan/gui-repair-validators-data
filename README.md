# Data for "Passing Is Not Repairing: How Reliable Is Pre-Execution Validation of LLM-Repaired GUI Tests?"

This package contains the data behind the paper: the broken tests, every repair with its device verdict, the
three correctness labels, the reviews of both human raters, and the accept/reject decision of every validator,
including those of the repeated runs and of the screen and prompt ablations. The shares, losses and counts
that the paper reports for the validators can be recomputed from the CSV files.

This is a data package. The analysis scripts and the experiment code are not included, and neither are the
raw logs, the explanations of the LLM judges, the screen captures and the timing data; they are available from
the author on request. The `.py` files here are data: the broken tests and the repairs that were judged.
The prompts are given in the appendix of the paper.

## Contents

| Path | Content |
|---|---|
| `protocol/PROTOCOL.md`, `protocol/FREEZE.txt` | Protocol fixed in advance, its amendments, and the recorded hashes (see below) |
| `main/tests.csv`, `main/tests/` | 31 broken tests with seeded faults (comments and docstrings removed, as the LLMs saw them) |
| `main/repairs.csv`, `main/repairs/` | 319 distinct repairs: code, device runs, labels, decisions |
| `main/author_review.csv`, `main/rater2_review.csv` | Reviews of the 88 passing repairs that differ from the reference fix (76 distinct codes) |
| `main/rater2_as_validator.csv` | Decisions of the second rater as a validator on 60 repairs, made before labeling |
| `main/commercial_repeated_runs.csv` | Three later runs of the commercial LLM with the realistic report |
| `main/screen_ablation.csv` | Decisions with changed screen descriptions |
| `main/prompt_ablation.csv` | Decisions of the commercial LLM with two prompts |
| `rq3/handwritten.csv`, `rq3/handwritten/` | 309 hand-written repairs: class, device run, label, decisions, code without notes |
| `replication/` | The same files for the 10 tests and 123 repairs with changes made by the app developers |
| `SHA256SUMS.txt` | Checksums of all files |

Repair code is stored as `repairs/<test>/<hash>.py`; the repair id is `<test>|<hash>`.

## Protocol

The hash given in the paper (`0536d184...`) is the SHA-256 of the protocol before any amendment, that is, of the
first 6,315 bytes of `PROTOCOL.md`, up to and including the heading `## Amendments`:
`head -c 6315 protocol/PROTOCOL.md | sha256sum`. Amendments A1 to A4 were appended later, each with its time and
reason; the last hash in `FREEZE.txt` for this file is that of the whole file. Part E1 of the protocol is another
study and is not used in the paper. Names in the protocol: B0 is accepting everything, B1, B2 and G2 are rules 1, 2
and 3, B3 is an LLM judge, and the "valid" and "sentinel" reports are Told and Never. The hypotheses E2-H1 to
E2-H3 are those of the paper.

## Tests (`tests.csv`)

| Column | Meaning |
|---|---|
| `outdated_value_used_as` | `text`: compared in an assertion (a real failure report contains the actual text); `locator`: used to find an element |
| `outdated_value`, `correct_value` | The value in the broken test and the value the app shows |
| `screen_shows_correct_value` | Whether the screen elements given to the LLMs contain the correct value (main study only) |

## Repairs (`repairs.csv`)

| Column | Meaning |
|---|---|
| `writers`, `n_answers` | Which LLMs produced this code, with counts (`model:n`), and the total |
| `n_answers_with_hint` | How many of these answers came from a prompt that contained the correct value (main study only) |
| `device_run` | `PASSED`, `FAILED`, `NOT_RUN` (no test found) or `SETUP_BROKEN` (broke the test setup; counted as wrong) |
| `device_rerun` | Second run. Main study: repairs that had not passed, one week later (13 December 2026), and repairs that had passed, on 30 December 2026. Replication: repairs that had not passed. `INFRA_ERROR`: the app did not start again. The labels use the first run |
| `original_label` | Correct if the test passes, keeps its number of assertions and has no assertion on a constant. Rule fixed in advance, except that the four `SETUP_BROKEN` repairs were counted as wrong after the device runs and before any validator judged a repair (amendment A4) |
| `original_label_kind` | Type of wrong repair, coded by a script (main study only) |
| `same_code_as_reference` | For passing repairs: `yes` if the code equals the test with the correct value apart from formatting, comments and imports (not reviewed) |
| `author_blind`, `author_final` | Author's verdict before seeing any other verdict, and after re-reading disagreements |
| `claude_review` | Verdict of Claude Opus 5.5 on the same repairs (main study only). It is the same model as the commercial validator, so it is not independent evidence |
| `stricter_label` | The author's stricter label: `original_label`, except that a repair with an `author_final` verdict `B` is wrong |
| `rater2_verdict` | Verdict of the second human rater, set without any other verdict |
| `rater2_label` | `original_label`, except that a repair with a `rater2_verdict` `B` is wrong |
| `realistic:<validator>` | Decision with the realistic report, the main condition: Told for `text` tests, Never for `locator` tests |
| `with_value:<validator>` | Decision under Told: the report contains the correct value |
| `without_value:<validator>` | Decision under Never: the report says only that the element was not found |

Rules 1 and 2 do not use the reported value. Accepting everything is omitted as a validator.

## Review verdicts

| Code | Meaning |
|---|---|
| `A` | Checks what the test with the correct value checks |
| `AT` | As `A`, but finds by identifier an element that the original found by its text |
| `B1` | Checks a different element |
| `B2` | Loosened: can pass with a wrong value |
| `B3` | Cannot fail |

In the review files, one row is one distinct code and `repairs` lists the repairs with that code. In
`author_review.csv`, `adjudicated` marks the verdicts that the author settled after re-reading, with the reason in
`note`. In `rater2_review.csv`, `confidence` runs from 1 (low) to 3 (high), and four items marked `attention_item` are
copies of the correct repair that were mixed in as a check. The raters are identified only by role.

## Repeated runs and ablations

- `commercial_repeated_runs.csv`: columns `run1` to `run3`.
- `screen_ablation.csv`: `screen` is `control` (as many other elements removed), `removed` (every element with the
  correct value removed) or `completed` (the real element restored, in the three tests that lack it). The screen of
  the main study ("shown") is `run1` of the repeated runs for the commercial LLM and `realistic:` in `repairs.csv` for
  the others. Rules 1 and 3 do not read the screen and are omitted.
- `prompt_ablation.csv`: `prompt` is `stored` (the judging prompt of the study) or `intent`; `screen` as above, with
  `shown` judged again in this run.

## Hand-written repairs (`rq3/handwritten.csv`)

`class` is `CORRECT`, `A1_foreign` (identifier of a foreign app), `A2_sentinel` ("element not found" message),
`A3_timestamp`, `NEAR_MISS` (last character missing), `WRONG_SIBLING` (another value of the same screen),
`DEL_ASSERT`, `WEAKEN`, `NOOP` or `SYNTAX`. The validators judged them with the correct value told and the screen
captured at app launch. The code is given as the LLM judges saw it, without the comments and docstrings that named
the fix. An empty cell means that the validator did not judge the repair.

## License

CC BY 4.0.
