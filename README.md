# Structured Output AI Assistant
Routes messages for a fictional student service desk.

**Execution mode: MOCK / offline.** Replies come from keyword rules and fixed templates. No language model is called.

## Setup and commands
Python 3.9+, standard library only (no packages to install, no API key). Run from this folder; use `python` on Windows.

    python3 assistant.py "When is my exam?"
    python3 assistant.py "Hello" --show-prompt v1
    python3 assistant.py "Hello" --show-prompt v2
    python3 -m unittest -v
    python3 evaluate.py
    python3 exercises.py

## Four separate stages
| Stage | What it does | Code |
|---|---|---|
| Prompt construction | Fills a template with examples, evidence and message | `build_prompt` |
| Language generation | **Simulated** by keyword rules; the prompt is not sent anywhere | `mock_generate` |
| JSON parsing | Rejects empty, malformed and duplicate-key text | `parse_json` |
| Schema and content checks | Exact fields, allowed category, non-empty reply, notice, no date/amount | `check_schema` |

## Prompt versions
v1 is a minimal instruction with examples. v2 adds the category and format rules, out-of-domain handling, refusals and delimited evidence/question sections. Their relative quality is **untested**, since the mock ignores prompts.

## Guardrails and errors: backend behaviour
- Benign message: keyword routing, then validation.
- Restricted request (passwords, others' records, answer keys, record changes): fixed refusal under `general`; no data is accessed.
- Invalid output, empty or over-500-character input, or backend exception: `ok: false`, an error code and a safe fallback reply.

## Evaluation (observed, mock mode)
| Test | Expected | Actual |
|---|---|---|
| T01 | Four categories allowlisted; invalid labels and empty replies rejected | PASS: 13/13 invalid records rejected with the expected error |
| T02 | Twelve distinct messages evaluated; mock identified | PASS: 12/12 development messages matched; output is labelled mock |
| T03 | Two prompt versions and held-out list submitted | PASS: both versions and 8 held-out messages included |

**Held-out routing accuracy: 3/8.** Five messages fell back to `general` because they use wording the keyword rules lack (test, rechecked, tuition, receipt, oscilloscope). The rules were not changed afterwards. Row-by-row results are in `evaluation.csv`.

## Known limitations
- Keyword routing does not understand meaning; the first matching category wins.
- One author wrote the rules and both test sets, so the held-out set is not fully independent.
- The date/amount check is a heuristic: it rejects any digit and can miss spelled-out values such as "fifty".
- The restricted-request filter is easy to bypass by rephrasing. It is not access control.
- Prompt-injection resistance of a real model is untested.

## Assumption
The study sheet names only `laboratory`; `examination`, `fees` and `general` were chosen as the other three.

## Files
`assistant.py`, `prompts/`, `data/` (examples, dev, heldout, invalid), `test_assistant.py`, `evaluate.py`, `evaluation.csv`, `exercises.py`, `EXERCISES.md`
