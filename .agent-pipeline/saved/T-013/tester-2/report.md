# T-013 tester pass 2 — preparation report

Preparation only. No request was made to the hosted copy, no server change was
made, no script was edited, and this pass is not evidence for any acceptance
criterion. Files written only under `.agent-pipeline/logs/T-013/tester-2/`.

## What changed in the guide

`guide.md` is the tester-1 guide revised as follows.

1. **Step 4 is now exact, tap-by-tap fixtures for AC1.** It creates, in the
   back office and the ordinary pages, the smallest set the code needs:
   - pickup agrovet party (a group cannot exist without one);
   - supplier party (only a supplier can post a price and open an order);
   - helper party (the signed-in helper whose pages are timed);
   - a feed product only if the catalogue has no usable one;
   - a group with the pickup agrovet;
   - one open order opened by the supplier;
   - one made-up farmer registered by the helper into the group.

   The farmer is required because `policy.orders` shows a helper only open
   orders of groups whose farmers have chosen that helper (`HelperChoice`,
   created by `registration.register`). Without it the helper sees "No orders."
   The guide states the expected result and the paste-back for each sub-step,
   gives the `/test-phones/` code-reading procedure for every party sign-in,
   and marks records to reuse if a partial earlier attempt left them.

2. **Step 7 no longer generates a secret.** It reads the existing root-only
   `/root/spike004-secret` into `SECRET` with `cat`, checks presence, length and
   format without printing it, appends the one `GUNICORN_CMD_ARGS` line, and
   unsets the variable. The "store it in the cloud settings" part is removed
   (already done); the guide says if the checks fail, stop rather than generate
   a new secret.

3. **The LEAD table is filled** where the code/scripts settle it (helper phone,
   timed sign-in phone, load prefix, fixture phones), and the remaining human
   decisions are marked `[ask lead]` (exact spike commit, burst-account
   confirmation, who removes the cloud values).

4. Small consistency fixes: steps 1–3 are labelled done/kept for reference;
   step 6 uses the public fetch URL and the lead-named reviewed commit (not the
   pass-1 commit `ca0a38f`, which predates the F-1/F-2 fix); step 4b gives the
   optional 20 reserved burst accounts; step 15 keeps the before-state put-back
   and leaves cloud-value removal to the lead.

## Fixture list (made-up only)

| Fixture | Name | Phone | Notes |
| --- | --- | --- | --- |
| Helper | `Spike004 Helper` (contact `Spike004 Helper Contact`) | `+254799200101` | kind helper, role helper; signs in and accepts terms |
| Supplier | `Spike004 Feeds` (contact `Spike004 Supplier Contact`) | `+254799200102` | kind supplier, role supplier; signs in, accepts terms, posts price, opens order |
| Pickup agrovet | `Spike004 Agrovet` (contact `Spike004 Agrovet Contact`) | `+254799200103` | kind agrovet, role pickup agrovet; no sign-in needed |
| Group | `Spike004 Group` (area `Spike004 Area`) | — | pickup agrovet `Spike004 Agrovet` |
| Product | `Spike004 Feed` (input type `feed`, class `Feed`, unit `bags`) | — | only if no usable Feed/non-prescription product exists |
| Open order | product/group above, locked price 1000, delivery cost 100, delivery date today + 10 days, minimum 1 | — | opened by the supplier; stays open 7 days |
| Farmer | `Spike004 Farmer`, county Nairobi, location Spike004, segment Layer, 100 birds, English | `+254799200104` | registered by the helper into `Spike004 Group`; no farmer reply needed |
| Reserved burst accounts (20) | `Spike004 Burst 01`…`20` | `+254799400001`–`+254799400020` | each must be an existing helper-role account; see `burst-phones.txt` |

Load sign-in numbers (unknown, no account): `+254799310000`–`+254799310015`
(prefix `+2547993100`). Timed sign-in phone (unknown, no account):
`+254799320001`.

## Open `[ask lead]` items

1. **Exact spike commit for step 6.** The lead owns git. The branch tip
   `ca0a38f` is the pass-1 spike; the reviewed F-1/F-2 fix is the working tree
   described by `builder-2.patch` and needs a new commit/push. The guide tells
   komy to use the commit the lead names and not `ca0a38f`.
2. **Burst reserved accounts.** Confirm the count/list and whether the 20
   helper-role accounts already exist. If not, komy must create them (guide step
   4b); the burst script needs an existing account per phone. If the lead wants
   a smaller repeat, the phones file can be trimmed, but that would depart from
   the approved Open question 6 default of 10 limit + 10 exact bursts.
3. **Who removes the `SPIKE004_SECRET` cloud-session value at the end.** The
   guide leaves this to the lead and says not to touch the test-phones password.
4. **The before-state commit for put-back** is already recorded from step 2;
   the guide still shows it as a LEAD placeholder for the lead to fill with the
   recorded value. No new decision needed, but the lead should fill it before
   sending step 15.

## Script-argument changes for the hosted run

No script source was changed. The scripts are used with these arguments (paths
and env values are passed by the tester at run time; secrets and the
test-phones password stay in the environment, never on the command line):

- `hosted_timing.py --base-url https://139-59-189-18.sslip.io --mode baseline --rounds 10 --helper-phone +254799200101 --signin-phone +254799320001 --phones-path /test-phones/`
- `hosted_timing.py --base-url https://139-59-189-18.sslip.io --mode hold --hold-rounds 10 --hold-grace 20 --helper-phone +254799200101 --signin-phone +254799320001 --phones-path /test-phones/`
- `hosted_load.py --base-url https://139-59-189-18.sslip.io --mode sequential --out seq.json --helper-phone +254799200101 --signin-phone-prefix +2547993100 --phones-path /test-phones/`
- `hosted_load.py --base-url https://139-59-189-18.sslip.io --mode concurrent --out conc.json --helper-phone +254799200101 --signin-phone-prefix +2547993100 --phones-path /test-phones/`
- `hosted_load.py --base-url https://139-59-189-18.sslip.io --mode compare --compare-with seq.json --current conc.json --out cmp.json`
- `hosted_bursts.py --base-url https://139-59-189-18.sslip.io --mode simultaneous --limit-bursts 10 --exact-bursts 10 --phones-file .agent-pipeline/logs/T-013/tester-2/burst-phones.txt --phones-path /test-phones/`

Key points:

- The `--helper-phone` default is the demo-seed helper `+254799100005`, which is
  not on the hosted copy; it must be overridden with `+254799200101`.
- `--hold-grace 20` is needed because the script default (3 s) is too short for
  komy to read `limit.count` and paste it before the fifth request. The guide
  says the tester pauses about 20 seconds.
- `--hold-rounds 10` gives one counted request per timed page per hold, so 10
  holds gives the required 10 counted requests per page; the tester adds holds
  if any timed request falls outside a window.
- The burst `--phones-file` lists 20 reserved existing helper accounts; the
  script's `--helper-phone` fallback is not used when the file is present.
- Do **not** pass `--phones-no-password` for the hosted copy.

Because no script was edited, no re-dry-run was needed. A local dry-run is not
possible in this pass anyway: there is no local copy running in this session.
