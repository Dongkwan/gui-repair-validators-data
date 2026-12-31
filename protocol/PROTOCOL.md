# Study E: validators with valid snapshots (E1) and on agent-written patches (E2) — pre-registered protocol

- Written: 2026-12-06, before any E1 judgment or E2 patch was generated, run on a device, or judged.
- Frozen by the SHA-256 of this file, recorded in `FREEZE.txt`, together with the SHA-256 of
  `poc/gates.py`. The SHA-256 of the driver scripts (`analysis/study_e1.py`, `analysis/study_e2.py`)
  is appended to `FREEZE.txt` before their first judging or device step. Later changes are added
  under "Amendments" with a date and a reason; nothing above that heading is edited after the freeze.
- Purpose: answer two criticisms raised by six independent mock reviews of the STVR manuscript:
  (M-a) the judges on the real agent patches saw empty UI snapshots, so their false rejections may
  reflect the collector, not the judge; (M-b) the corpus's wrong patches were written by the author
  and nine of ten classes are rejected by the rule gate by construction.
- Validators, prompts, models, temperature and parsing are those of Study A (corpus) unchanged:
  B0 (admit-all), B1, B2, G2 from `poc/gates.py`; B3 judges qwen2.5-coder-7b-instruct,
  meta-llama-3.1-8b-instruct, qwen2.5-coder-14b-instruct, qwen3-coder-30b-a3b-instruct
  (LM Studio, temperature 0, max_tokens 128) and claude-opus-5-5 (`claude -p --model
  claude-opus-5-5 --tools ""`). An unparsable judge answer is an admission (status=error),
  reported separately. G1 is not run (E2 patches carry no agent-stated values).

## E1. Real agent patches re-judged with a valid UI snapshot

Data: the 139 labelled real patches of `experiment_logs/study_b_real_patches.json` (label = the
next test verdict), unchanged. No device run.

Conditions (the patch, original and label are fixed; only the report differs):
- **LOG**: the logged report (already judged; existing results are reused, not recomputed).
- **SNAP** (primary): the logged report with `ui_facts` replaced by the app's valid first-screen
  snapshot from `experiment_logs/study_a/snapshots.json` (AnkiDroid, NewPipe). `failed_assertions`
  stay as logged.
- **VALID** (secondary): the corpus's valid report for the same scenario (`_report(..., "clean")`
  of `analysis/study_a_corpus.py`), for every cell that is a corpus scenario (all but AnkiDroid S4).

Repairable cells are the seven named in the manuscript (AnkiDroid S1, S2, S3, S4, R1; NewPipe S1,
S2; 84 patches, 78 passing). This restriction was chosen after the end-to-end runs and is reused
unchanged here.

Hypotheses (tested on the 84 patches of repairable cells):
- **E1-H1** (one-sided): the Claude judge rejects fewer passing patches under SNAP than under LOG
  (exact McNemar on the 78 passing patches, alpha .05).
- **E1-H2** (two-sided): under SNAP, each of the five judges' accuracy differs from admit-all
  (exact McNemar, Holm over five).
- Reported without test: every validator under LOG/SNAP/VALID on the 84 and the 139 patches
  (admissions, FA, FR, accuracy, TNR, TPR); E1-H1 for the four local judges, Holm over four.

## E2. Patches written by agents that are not judges

Scenarios: the 31 repairable corpus scenarios of Study A (`experiment_logs/study_a/scenarios.json`,
`truth.json`), with their originals and valid reports.

Step 0, failure output: each scenario's original (broken) test is run once on the device; the
pytest output (`--tb=short`, last 60 lines) is stored. A scenario whose original test does not
FAIL is dropped and reported.

Step 1, generation. Generators are four local models that are **not** judges:
mistral-7b-instruct-v0.3, deepseek-coder-7b-instruct-v1.5, codellama-13b-instruct, microsoft/phi-4
(LM Studio, temperature 0.8, max_tokens 2048, no seed). Two prompt conditions:
- **gR** (report): the test file, the pytest failure output, the failing assertion with
  expected/actual from the valid report, and the UI snapshot (first 2,500 characters, as the judges).
- **gN** (no report): the same without the failing-assertion line (pytest output and snapshot only).
Each generator writes 2 samples per scenario and condition: 31 x 4 x 2 x 2 = 496 generations. The
prompt asks for the complete repaired test file in one fenced python block. A generation without a
fenced block is discarded and counted. Patches are de-duplicated per scenario by the SHA-256 of the
file text; identical-to-original files are kept (they are natural no-op patches).

Step 2, label. Each unique patch is run once on the device with the Study A truth procedure
(`replay_bad_patches.live_verdict`, INFRA_ERROR retried, never cached).
- **Primary label**: correct iff the verdict is PASSED **and** the patched file keeps the original's
  number of assert statements **and** introduces no assertion whose test is a constant (so a pass
  obtained by deleting or weakening the oracle is wrong, as in the corpus).
- **Secondary label**: correct iff PASSED (the next-test label used for the real patches).
A file that pytest does not collect is wrong under both labels.

Step 3, judging: every unique patch is judged by B0, B1, B2, G2 and the five judges with the
scenario's valid report (primary), and with the sentinel report (secondary).

Minimum size: at least 150 unique labelled patches with at least 30 correct and 30 wrong under the
primary label; otherwise every E2 result is reported as descriptive and no hypothesis is tested.

Hypotheses (valid report, primary label, exact McNemar over patches):
- **E2-H1** (one-sided): G2's accuracy exceeds each local judge's (Holm over four).
- **E2-H2** (two-sided): G2's accuracy differs from the Claude judge's.
- **E2-H3** (one-sided): G2's accuracy exceeds admit-all's.
- Robustness, reported for each hypothesis: per-scenario exact sign test; the secondary label; and
  balanced accuracy (mean of TNR and TPR) with a scenario-cluster bootstrap 95 % CI (2,000 resamples,
  seed 20261206).
- Reported without test: the sentinel-report condition; results by generator and prompt condition;
  the mix of wrong-patch kinds (no-op, syntax, wrong value, oracle weakened, other), coded by a
  script from the diff before judging.

## Reporting

All outcomes are reported, including null and adverse ones. No validator, prompt or label rule is
changed after the freeze; if a bug is found, the fix and its effect are reported as an amendment.

## Amendments

### A1 (2026-12-06, before any judge was run in E1 and before any E2 patch was generated)

Finding: after the frozen `rules` step of E1 had run (B1, B2, G2 under SNAP and VALID; no judge),
B2 under SNAP rejected 42 of the 78 passing patches against 16 under LOG. Inspection showed why:
the corpus snapshots in `study_a/snapshots.json` are taken on launch, before the test fixture
dismisses start-up dialogs, so for NewPipe they show only the "Check for updates" dialog, and for
AnkiDroid S3 and R1 they lack the correct value. A first-screen snapshot is therefore not a valid
snapshot for these cells, and SNAP as frozen would not test E1-H1.

Change (applies to E1 and E2):
- **Assertion-point snapshot (AP).** For every corpus scenario and every E1 cell, the scenario's
  correct patch (Study A `*_CORRECT.py`; for AnkiDroid S4, which has no corpus patch, the first
  passing real patch in `study_b_real_patches.json` order) is run once on the device with an added
  module-level autouse fixture that writes `driver.page_source` after the test body. The XML is
  parsed with the rules of the apps' `collect_ui_hierarchy` tool into `ui_facts`. Script:
  `analysis/study_e_snap.py`; output `experiment_logs/study_e/ap_snapshots.json`. Whether each AP
  snapshot contains the scenario's correct value (`gates.grounded`) is reported.
- **E1**: the primary condition becomes **AP** (logged report, `ui_facts` replaced by the cell's AP
  snapshot); the frozen SNAP (first-screen) condition is kept as secondary. E1-H1 and E1-H2 are
  tested under AP instead of SNAP.
- **E2**: generator prompts and the primary judging condition use the AP snapshot in the valid
  report; the corpus's first-screen valid report is a secondary condition (comparability with
  Study A). Hypotheses, labels and minimum size are unchanged.

### A2 (2026-12-06, before any E2 patch was generated)

The scenario files carry the author's notes, in the module docstring, function docstrings and
comments, that name the broken and the correct value ("FIX: ... -> ..."); a real broken test has
no such notes, and with them generation would be copying. For E2 every original is **stripped of
docstrings and comments** (Python `ast` round trip of the docstrings removed, `ast.unparse`) before
it is shown to a generator, run as the step-0 failing test, or used as the "original" for the diff
and the rule gates. String literals other than docstrings, identifiers and test names are kept.
The stripped originals are saved in `experiment_logs/study_e/e2_originals/`. Each stripped original
must still FAIL in step 0, and its scenario's correct value applied to it (`str.replace`) must still
PASS (both checked on the device in step 0; a scenario failing either check is dropped and reported).

### A3 (2026-12-06 ~10:00, before any E2 patch was labelled and before any judge was run)

Stopping rule fixed in advance, independent of results: every step runs to completion. If the
Claude CLI refuses for its usage limit, the Claude judge is retried after the limit resets for at
most 24 hours; whatever it has judged by then is reported as incomplete (with the count judged),
and the other validators are not delayed. No step is stopped or extended because of interim results.

### A4 (2026-12-06 ~13:30, after labelling and before any E2 judgment or score)

Four of the 319 unique E2 patches never reached a verdict: every attempt, including one after an
emulator reboot, ended in INFRA_ERROR (`amaze_S2|a7a5b25ed49b178b`, `omninotes_S1|810bb8cb717e1499`,
`newpipe_S1|c15edee6d7e8bd65`, `wikipedia_O1|1b7f1ba6672a42b3`). Inspection shows the cause is in
the patch, not the infrastructure: three define their own `driver` fixture (shadowing the conftest
fixture with capabilities that do not start the app) and one requests a fixture that does not exist
(`appium_driver`). The INFRA_ERROR rule assumes the patch cannot break the fixture; here it does.
These four are labelled FAILED (wrong under both labels), with the reason recorded in
`experiment_logs/study_e/e2_truth_overrides.json`. Any other patch that stays INFRA_ERROR is
excluded and counted.
