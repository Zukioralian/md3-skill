Eval results

What exists
Trigger evals in trigger-evals.json: 15 should-trigger prompts, 13 should-not-trigger prompts, and 7 near-miss cases with expected behavior. Targets are at least 90 percent activation on should-trigger and at least 95 percent silence on should-not-trigger, each prompt run several times.

Transfer evals in transfer-evals.json: 14 tasks in stacks the skill gives no templates for, 15 global assertions, weighted scoring, and held-out stacks and tasks that stay out of public examples. Each task runs with and without the skill, in isolation, judged blind from screenshots, state matrix, audit table, and script results. Compare assertion pass rate, blocker count, tokens, and time.

Measured so far
No pass rate has been measured yet. Publishing a number here before a blind run exists would be decoration, so this file records the one comparison that has actually been run and leaves the pass rate empty until it is real.

Neutral task comparison, 2 January 2027. One task given to three skills with no form hints: photo editor settings in egui, rust-orange seed #B4552D, light and dark themes, narrow and wide windows, elements named neutrally so each skill derived the forms itself. Competitors were hamen/material-3-skill 1.2.0 and skydashnet/material-design-3-ui-skill. The reference was Google documentation, including the scroll fields guidelines and the Material 2026 roundup. Popularity and star counts were not scored.

| Category | md3 | hamen | skydashnet |
|---|---:|---:|---:|
| Transfer to an unfamiliar stack | 9 | 5 | 6 |
| Currency against Google Q4 2026 | 7 | 10 | 7 |
| Color and tokens | 8 | 9 | 6 |
| Component anatomy | 8 | 7 | 6 |
| Expressive forms | 9 | 9 | 6 |
| Layout and adaptivity | 8 | 9 | 8 |
| Motion | 9 | 8 | 5 |
| Accessibility | 8 | 7 | 8 |
| Audit and verifiability | 9 | 8 | 7 |
| Install and distribution | 6 | 9 | 9 |

Verdict at the time: 8 of 10 as a judgment, not an average. The method and audit carried it; missing scroll field, carousel, and date picker anatomy, no scheme generator, no version table, and thin distribution pulled it down. Those gaps were addressed in 0.2.0, which is a claim about coverage, not a new score. The comparison has not been re-run since.

How to run and report
Run trigger prompts in fresh sessions so activation is measured, not remembered. Run transfer tasks with and without the skill on the same model and budget, keep held-out tasks held out, and judge blind. Report per task: assertions passed and failed, blockers, tokens, and time, for both conditions. A single run is an anecdote with numbers; report run count beside every rate. Update this file in the same commit as any eval set change, so results never describe a set that no longer exists.
