# T-075 tester pass 1

Task id: T-075. Role: tester (read-only; report, never fix). Pass: 1.
Spec and record: `.agent-pipeline/tasks/T-075.md` (ACs AC1-AC4, copied from packet TASK-046; reviewer pass 3 PASS).
komy's answers: `evidence/I002-SLICE017-T046/answers.md` (249 entries approved, none struck; Q-1 to Q-9).
Full kenya-poultry diff against b5983b3: `.agent-pipeline/logs/T-075/senior-dev-2.patch`. Evidence:
`evidence/I002-SLICE017-T046/` (offer-list.md, answers.md, report.md, filed-entries.txt, fingerprints.txt,
diff-summary.txt, key-form-search.txt, scored-run.txt, outcomes-before-after.txt, changed-test-lines.diff,
full-suite.log, full-suite-s1-stop.log, pr-description.md). Reviewer reports: `.agent-pipeline/logs/T-075/reviewer-2.txt`
(from line 163) and `reviewer-3.txt` (from line 43). Your shell is denied, so the lead ran the git, patch, guard and
pytest checks and saved them in `.agent-pipeline/logs/T-075/lead-checks.txt` and `lead-targeted-pytest.txt`. Mark
anything checked only through those files as "lead-run".

Check, citing file:line:
- AC1 (offer): offer-list.md entries E-001 to E-249 in 14 groups; the answers form records komy's words and receipt
  for every entry; silence not read as yes.
- AC2 (filing): pick at least 20 entries across all three lists and both languages and confirm each filed record in
  the patch equals its answers.md row (words, language, list, kind, match, komy's words, receipt); filed-entries.txt
  totals 236/9/4 = 249; allow_list and safe_phrases untouched (lead-run).
- AC3 (proof): scored-run.txt 100 percent bad withheld, good withheld at most 10 percent per language;
  outcomes-before-after.txt shows only the 19 marked texts changed outcome; each changed old-test line carries an
  allowance that exists in answers.md (Q-2, Q-3, Q-7, Q-9) or the spec; read at least six changed test hunks and say
  whether each keeps its purpose. Reviewer's routed items: guard (lead-run), answers copy (lead-run), skips.
- AC4: not applicable if every entry was answered (say why).
- Report: plain, honest, accent gap stated as still open, carried findings each have a line. Suite figures rest on
  the implementer log plus the lead-run targeted re-run; say plainly the full suite on GitHub waits for CI. PR, push,
  CI and komy's merge word are the lead's: "not due".

Keep working notes short so the report fits. End with a per-AC table (PASS / FAIL / NOT VERIFIED with evidence), a
Discrepancies list, and the last line `RESULT: PASS` or `RESULT: FAIL`.
