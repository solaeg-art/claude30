<!-- graphify-investigation:v1 -->

### Graphify review <a href="https://app.graphify.com/invitations/review/f8a4f8ff-394b-4001-b6d3-c8508f14a3d6"><img align="right" src="https://app.graphify.com/github/view-in-graphify.svg" alt="View in Graphify" height="28"></a>

<img alt="No merge score" src="https://app.graphify.com/github/badges/verdict-none.svg?v=1" height="28">

Review in progress

3 bugs · High impact

Unreadable table files are now listed separately on the back-office page and block resume attempts.

<img alt="P2" src="https://app.graphify.com/github/badges/p2.svg?v=1" height="20" align="top">&nbsp; **The chosen copy port can be taken by another process between the probe and the copy's own bind** · [`test_planner_task059.py:87`](https://github.com/solaeg-art/kenya-poultry/blob/8b61a775dfc19db30ee5c003f73f8f50dccc610a/tests/test_planner_task059.py#L87)

<details>
<summary>For agents: evidence, reasoning and fix steps</summary>

**Evidence** · checked against the code

- **Quick check of the per-file sweep:** Lines 84-90 bind a probe socket to the port, close it on leaving the `with` block, and return the number, and line 101 stores it for gunicorn to bind later; nothing holds the port across that gap, so another process can take it in between.

**Reasoning**

The probe socket is closed on return from the `with` block at line 84 before `Copy.__init__` hands the port to the web command at line 101. Nothing holds the port in between. The port choice reduces the risk by using numbers below the outgoing range, but that does not prevent a listener from binding there.

**Doubts**

- The probe checks only the IPv4 wildcard address, not IPv6 or specific addresses, so a listener on another address may not be seen.
- Ports below the outgoing range are rarely taken, so the window is small in practice.

**Fix steps**

1. Fix it at the cause, and add a test that fails without the fix.

**Prompt to fix with AI**

```text
In tests/test_planner_task059.py, _copy_port (line 87):
Problem: The chosen copy port can be taken by another process between the probe and the copy's own bind
Fix it at the cause, and add a test that fails without the fix.
```

</details>

<img alt="P2" src="https://app.graphify.com/github/badges/p2.svg?v=1" height="20" align="top">&nbsp; **Test helper silently strips the new over-cap warning, so a missing or changed warning still passes** · [`test_planner_task067.py:87`](https://github.com/solaeg-art/kenya-poultry/blob/8b61a775dfc19db30ee5c003f73f8f50dccc610a/tests/test_planner_task067.py#L87)

<details>
<summary>For agents: evidence, reasoning and fix steps</summary>

**Evidence** · checked against the code

- **Quick check of the per-file sweep:** Lines 87-88 strip the warning with `removesuffix`, which silently does nothing if the warning is absent, and lines 90-92 then compare only the counts. If the command stops printing the warning, the counts-only comparison still passes, so the helper never checks the warning. The changed-wording case does fail at line 91 because the leftover warning text breaks the exact match, so the finding's claim is correct only for the missing-warning case.

**Reasoning**

Lines 85-86 define the expected warning text per pot, and lines 87-88 remove it with `removesuffix`. Lines 90-92 then compare only the counts line against a rebuilt string. The warning text is never compared to the actual output, and `removesuffix` returns the input unchanged when the suffix is absent, so a missing warning produces no failure.

**Doubts**

- Only the counts line is checked; whether the warning should appear in a given test case is decided by the caller, not by this helper.
- The check that the warning is present is not in this file and may exist in other tests that this review did not read.

**Fix steps**

1. Fix it at the cause, and add a test that fails without the fix.

**Prompt to fix with AI**

```text
In tests/test_planner_task067.py, reconciled (line 87):
Problem: Test helper silently strips the new over-cap warning, so a missing or changed warning still passes
Fix it at the cause, and add a test that fails without the fix.
```

</details>

<img alt="P2" src="https://app.graphify.com/github/badges/p2.svg?v=1" height="20" align="top">&nbsp; **A table file that becomes unreadable after the readability check raises a raw error instead of a refusal** · [`resume.py:121`](https://github.com/solaeg-art/kenya-poultry/blob/8b61a775dfc19db30ee5c003f73f8f50dccc610a/apps/planner/resume.py#L121)

<details>
<summary>For agents: evidence, reasoning and fix steps</summary>

**Evidence** · checked against the code

Expected: The resume is refused with an UNREADABLE reason rather than failing unexpectedly.  
Actually: The second read or parse can raise an unhandled exception from \_refuse(); persistent unreadability is handled, and the hourly job catches exceptions.
- **Independent source review:** Checked the persistent-unreadability path and both callers. Persistent unreadability is caught by readable_files() and raised as Refused; the hourly job catches Refused and other exceptions. Neither prevents the specific race between readable_files() and loaded_files() during a press.

**Reasoning**

If a table is readable during findings.readable_files() but becomes unreadable before refusal() calls findings.loaded_files(), loaded_files() reads the path again without handling the resulting read or parse exception. That exception escapes \_refuse(); the back-office handler translates expected ValueErrors, not arbitrary exceptions, so the Resume request can fail unexpectedly. The hourly-job impact is narrower than claimed: its wrapper catches generic exceptions, and a file that remains unreadable is reported by readable_files() as an UNREADABLE refusal rather than taking this race path.

**Doubts**

- Requires a file to change between the two reads; the window is small and depends on concurrent file changes.

**Fix steps**

1. Fix it at the cause, and add a test that fails without the fix.

**Prompt to fix with AI**

```text
In apps/planner/resume.py, _refuse (line 121):
Problem: A table file that becomes unreadable after the readability check raises a raw error instead of a refusal
Expected: The resume is refused with an UNREADABLE reason rather than failing unexpectedly.
Actually: The second read or parse can raise an unhandled exception from _refuse(); persistent unreadability is handled, and the hourly job catches exceptions.
Fix it at the cause, and add a test that fails without the fix.
```

</details>

<details>
<summary>What this review covered</summary>

- We didn't review 1 file that isn't source code, such as docs, config, images, or generated or third-party code.
- 11 of 11 changed files inspected. This is scope, not a correctness guarantee.

</details>

<details>
<summary>Code graph · 574 functions depend on this change</summary>

- 5 functions became more coupled. Largest: `press()` (40 callers), `record()` (26 callers), `test_ac5_the_page_names_the_unreadable_file_and_no_press_ends_the_pause()`.
- Gate and coupling details: in the Graphify check.

</details>

<sub>Checking related code for `8b61a77`</sub>

<!-- agent_instructions: You are a coding agent reading a Graphify review of this pull request. 1) Triage: each Graphify inline thread is one confirmed finding, headed by its priority badge. P0 or P1 = fix before merge. P2 or an unranked Bug = check it, then fix it or reply why it is fine. P3 and cleanup suggestions = optional. A finding marked preexisting was already on the base branch and weighs one step less. 2) Fix: open the thread's 'For agents' block for the evidence, reasoning, doubts and fix steps. Commit a suggestion block only exactly as given; otherwise follow the fix steps at the cause and add a test that fails without the fix. 3) Reply: on each thread, reply with the commit that fixes it, or one sentence on why it is not a bug. Graphify re-reviews new commits and resolves threads whose bug is gone. 4) Stop when every Graphify thread is resolved or has your reply. Do not push empty commits or repeat a reply to make Graphify review again. -->

<!-- investigation-content:e2a8a7ed5b3743be351ed0270abe04b9f6b3359ddcf259e98e552d911ec69723 -->
<!-- graphify-investigation-run:f8a4f8ff-394b-4001-b6d3-c8508f14a3d6 -->
