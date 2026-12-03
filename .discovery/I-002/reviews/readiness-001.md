# Review - readiness pass 001

> Written by the independent reviewer only, into `reviews/<gate>-<NNN>.md`.
> Inputs are the frozen candidate, the review charter, the project's own
> guidance, and prior numbered findings, never the author's working
> transcript. The reviewer never edits the artifact under review and never
> approves it. A later pass closes every earlier finding by number.

Gate: readiness
Pass: 001
Reviewer-role: independent-challenger
Fresh-context: yes
Candidate: baselines/handoff/v001
Candidate-hash: sha256:8be4acaebf6fd57c7098d78acfcfaf9c29295207cc61cd3e7b9b9e219ced8fdc
Inputs: .discovery/I-002/baselines/handoff/v001/ (07-execution-handoff.md, decisions/DEC-007.md, decisions/DEC-012.md, MANIFEST.md); the approved parents named in it (requirements v012, design v002, delivery v002 under .discovery/I-002/baselines/); .discovery/I-002/MANIFEST.md (to check the cited answers, receipts and risk acceptances only); charter .discovery/_toolkit/roles/independent-challenger.md; .discovery/_toolkit/discovery-flow.md (Gate 6, independent review rules); template .discovery/_toolkit/templates/initiative/REVIEW.md; CLAUDE.md; platform repository /home/user/nakuru-poultry-platform read-only at caa931d8 (refs and HEAD read from .git; compose.yaml, setup.sh, update.sh, Caddyfile, check.yml, config/, apps/core/buildchecks.py, apps/core/codes.py, apps/web/urls.py, tests/test_server_deploy_files.py). No earlier readiness pass exists. No drafts or author reasoning were used.
Verdict: NOT READY
Residual-risks: none

Checks that hold: repository, target branch and immutable base SHA are present, and HEAD, local main and origin/main in the clone all read caa931d839459d1e98657627053669b0752766c0; the blocking-questions list is empty and Q-089 (the only blocking question for this slice) is answered with a receipt; each task has 3 to 6 criteria and traces to SLICE-001, its requirements and its VER ids; every criterion names an environment, fixtures, tolerance, method and evidence owner; no source file or estimate is prescribed; stop conditions S1 to S9 match DEC-012, DEC-007, Q-072 a and delivery v002; the linked residual risks (RISK-003, RISK-012, RISK-203, RISK-208) are accepted by komy as risk-owner in MANIFEST.md; the sensitive fail-closed limit is stated. The findings below are where the planner would still have to guess, or where a criterion cannot show what the slice claims.

## Findings

### F-001 - [high] TASK-001 AC1 cannot fail for the reason SPIKE-004 exists: the existing suite never runs under threads
- Where: .discovery/I-002/baselines/handoff/v001/artifacts/07-execution-handoff.md, TASK-001 AC1 (and Outcome, Smallest-viable-slice); S1 first bullet
- Problem: AC1 runs the existing CI command a second time with "the thread and timeout values present in the test process's environment". Those values are gunicorn settings. The CI command is `python -m pytest --create-db` (.github/workflows/check.yml at caa931d8), which runs Django's in-process test client in one thread. A read-only search of the repository at caa931d8 finds no test that starts gunicorn, a live server or any threads. So nothing in run 2 reads the values, and run 2 is bound to equal run 1. RISK-203 ("platform code that is not thread-safe") and DEC-012 Option A's named risk ("to be tested by SPIKE-004 running the full existing test suite under the new settings") are not tested by AC1 at all. The only threaded run of platform code in the slice is TASK-002's small load: a few sequential timed requests while 4 requests sit idle on the stand-in. That probes slot exhaustion, not thread safety.
- Why it matters: SPIKE-004's "yes" decides whether DEC-012 Option A holds, and every later slice rests on it. As written, the recorded evidence would say "full suite passes under the thread settings" when the suite never ran under threads. komy, as risk-owner, would take the go-ahead believing RISK-203's main treatment was carried out.
- Requested change: Make the thread-safety half of SPIKE-004 rest on something observable that actually runs platform code in a threaded web process with more than one request at a time. Or, if the approved design's method cannot do that, say so plainly in the packet: name what AC1 does and does not show, and send the gap to the lead so komy (architect or risk-owner) can decide whether SPIKE-004's "yes" may rest on TASK-002 alone. The packet must not call AC1 a run "under threads" unless it is one.

### F-002 - [high] The temporary waiting address cannot be reached without changing an existing file or the settings-module choice, and the packet forbids or leaves open each way
- Where: 07-execution-handoff.md, Packet "Prohibited-paths"; TASK-002 In-scope, Out-of-scope ("changes to ... platform code"), Delegated-choices ("how the waiting address ... are built, within Q-089 A"); S4
- Problem: On the hosted test copy the URL list is fixed by `ROOT_URLCONF = "config.urls_hosted_staging"` in config/settings/hosted_staging.py, and the installed apps and middleware are fixed in config/settings/base.py. All of config/settings/ and config/urls.py are "never changed on any branch or copy". The only remaining ways to make a new address answer are: (a) edit another existing file on the never-merged spike branch, such as config/urls_hosted_staging.py, apps/web/urls.py or config/wsgi.py; (b) point DJANGO_SETTINGS_MODULE in the copy's app.env at a new settings module; or (c) wrap the app from a gunicorn configuration file passed through the environment. TASK-002 Out-of-scope rules out "changes to ... platform code", which covers (a). The hosted-copy rule allows only "new lines for the web process's thread and timeout values ... plus the temporary waiting address", so it is unclear whether (b) or (c) is allowed. The packet never says which existing file, if any, the spike-only build may change.
- Why it matters: The execution planner has to pick between breaking a stated out-of-scope line, reading the hosted-copy rule loosely, or stopping under S4 or S9. Each of these is a scope decision the packet should already have made. A wrong guess either breaks CON-001 as the packet words it, or stalls the hosted half of SPIKE-004.
- Requested change: State, within Q-089 A, exactly what the spike-only build and the hosted copy may change so that the waiting address answers: which existing files, if any, may differ on the never-merged spike branch, and whether the copy's server-side settings file may carry a settings-module or gunicorn-configuration line. Then make TASK-002 Out-of-scope, Prohibited-paths and AC6's put-back check agree with that statement.

### F-003 - [high] TASK-003's sentence set does not have to include the number forms the approved requirements say plans contain, and the leftover gap is filed under the wrong risk
- Where: 07-execution-handoff.md, TASK-003 AC1 and Delegated-choices ("the sentences themselves within AC1"); "Accepted non-blocking uncertainties", bullet "Coverage of the sentence set"
- Problem: AC1's minimums cover four broad form classes and nine named words. Requirements v012 "Kinds of number in a plan" (which FR-003 points to) lists the numbers a plan will actually carry: sizes with units and "by" ("manure shed 3 m by 2 m", "60 square metres", "1 m high", "10 m downhill"), ages and periods ("at 18 weeks", "for 3 weeks"), step counts ("Step 3 of 8"), and the farmer's own budget band repeated back ("KES 200,000 to 500,000", that is, ranges and thousands separators). AC1 requires none of these, nor decimals or other fractions, nor common Kenyan Swahili money and large-number words such as "laki". A set can meet AC1 and score 100 percent while leaving out forms the check will meet in SLICE-002. The packet then says the remaining coverage gap is "inside RISK-012 as accepted". It is not. RISK-012 is about the check blocking too many good plans. A form the reader does not recognise is simply not compared, so a wrong number in that form gets through. That is RISK-003 (an invented number reaches the farmer) and NFR-006's 100-percent-withheld rule.
- Why it matters: SPIKE-002 is a stop-or-go gate for DEC-007. A "yes" on an easy set would build SLICE-002 and later slices on a reader that has not been tried on the plan's real number kinds. The person writing the set (possibly the builder) has to guess which forms count.
- Requested change: Carry the applicable kinds from requirements v012 "Kinds of number in a plan" into AC1 as required form classes in both languages, at minimum sizes with units and "by", ages and periods, "X of Y" step counts, ranges, figures with thousands separators, and the Swahili large-number words a budget repeated back would use. Name the remaining coverage gap against the risk it really feeds (RISK-003 and NFR-006), and say whether komy's existing acceptance covers it or it goes to him through the lead.

### F-004 - [medium] TASK-002's loaded run gives no time window or rerun rule, so one network delay can turn a working design into a "no"
- Where: 07-execution-handoff.md, TASK-002 AC1, AC2, AC3, AC6; S1 third bullet; S8
- Problem: AC2 needs at least 10 timed requests for each of 4 request types, "made while 4 requests are held" for 60 seconds. The sign-in phone step also needs a form-protection token fetched first. At up to 2 seconds per request, 40 or more sequential requests may not fit inside one 60-second hold. The packet does not say whether requests made after the hold ends count, whether the hold may be repeated, or whether requests may run in parallel. The tolerance is "every request at or under 2.0 seconds" from a client across the internet, with no rerun rule. A single slow request caused by the network during the loaded run is a SPIKE-004 "no" (S1), which sends the work back to planning and needs a new sponsor answer. The same delay during the baseline only makes the run invalid (S8).
- Why it matters: The criterion that decides DEC-012 can be failed by network noise and not by the platform. The planner would have to invent the window rule and the repeat rule, and those decide the outcome.
- Requested change: State how the timed requests relate to the hold window (inside one hold, across repeated holds, or in parallel), and whether a loaded run may be repeated and how repeated results combine into yes, no or invalid. Keep the 2-second limit from VER-202 unchanged.

### F-005 - [medium] A residual risk is described but not registered or owned, and the packet says in the same paragraph that there is none
- Where: 07-execution-handoff.md, "Approvals and residual-risk acceptance", last paragraph; TASK-002 Blast-radius
- Problem: The packet says "No new residual risk is introduced by this packet". It then says the waiting address is reachable from the internet while switched on and "could be used to fill request slots on the hosted test copy for that time", and that "whether that needs a risk entry is for komy as risk-owner, through the lead". That is an open question about risk acceptance, not a named residual risk with an acceptance owner. MANIFEST.md has no risk entry or acceptance for it. RISK-203 and RISK-208 do not cover a test-only address on a test copy.
- Why it matters: The charter requires residual risks to be named with their human acceptance owner before handoff. Left like this, the packet would be authorized with the question still open, and an outside party filling the slots during the measurement would quietly invalidate or skew TASK-002.
- Requested change: Settle it before the packet is re-frozen. Either show that an existing accepted risk covers it, or have the lead register it for komy as risk-owner so a later readiness pass can list it under READY WITH ACCEPTED RISKS. Remove the contradiction.

### F-006 - [low] TASK-001 AC1 requires the two sets of passed tests to be equal, but new tests are allowed on the branch
- Where: 07-execution-handoff.md, TASK-001 AC1; Delegated-choices ("test and evidence layout")
- Problem: Run 2 is at the spike branch head. If that branch adds any new test file (allowed: "new tests"), run 2 passes more test ids than run 1, so "equals" fails for a harmless reason.
- Why it matters: The tester must either fail a good run or reinterpret the criterion.
- Requested change: State the comparison over the tests that exist at Base-sha (none newly failing, skipped, deselected or missing), with new tests reported separately.

### F-007 - [low] "The busy answer" has no observable form
- Where: 07-execution-handoff.md, TASK-002 AC3, In-scope; S1 fourth bullet
- Problem: The fifth request must "get the busy answer", but the packet does not say what tells it apart from any other quick reply (status, a marker in the body), and the approved wording is out of scope. It is not listed as a delegated choice either.
- Why it matters: The tester cannot check "turned away" against a fixed oracle, and an error page returned quickly would look like a pass.
- Requested change: Name the observable that identifies the busy answer, or list choosing it as a delegated choice that must be recorded before the run.

### F-008 - [low] What state the hosted copy is left in after TASK-002 is not decided
- Where: 07-execution-handoff.md, TASK-002 Rollback ("thread values removed or kept as recorded (decided with SLICE-002)"), AC6
- Problem: SLICE-002 has no packet yet, so at the end of TASK-002 nobody named decides whether the thread values stay on the hosted copy, and AC6 does not check either state.
- Why it matters: komy, guided by an AI session, would have to choose on the spot. The copy then runs settings the evidence does not describe.
- Requested change: State the end state (or who decides it, and when) and include it in AC6's put-back check.

### F-009 - [low] Fixture corrections after the scored run are judged by no one in particular
- Where: 07-execution-handoff.md, TASK-003 AC1 tolerance; S2 ("a genuine fixture mistake is corrected only as TASK-003 AC1 allows")
- Problem: After the first scored run an expected value may be changed "to correct a fixture mistake, listed with its reason", but the packet does not say who confirms that a change fixes the set rather than fitting it to the reader. The builder may be the one writing the set.
- Why it matters: This is the one way around S2's "no expected value is changed to match the reader", and nobody independent checks it.
- Requested change: Name who confirms each post-run correction (someone other than the reader's builder, or komy), and record that confirmation in TASK-003's evidence.

## Closure of earlier findings
> One row per finding from every earlier pass. Closure is exactly one of fixed,
> withdrawn, disputed (the note answers the author's reason) or accepted-risk
> (the note cites the RISK-NNN a human accepted with pex.sh risk accept).

| Finding | Pass | Closure | Note |
| --- | --- | --- | --- |
