# Putting the green colours on the hosted test website — short guide for komy

This puts **T-044** (the planner pages in the website's green) on the hosted test website.
Only four page designs change: no database change, no wording change, no setting change.

The copy runs `5407f99` now and moves to `4aedfda` (pull request 37).

**The usual rules:** never paste a password, key, the console login address or the
sending machine's address; type `clear` first and crop screenshots to the black terminal
area only; if anything differs from what a box says, stop and tell the lead in words.

---

## C1. The version now, and the tree is clean

```
clear; cd /root/nakuru-poultry-platform && git rev-parse HEAD && git status --porcelain
```

**You should see:** `5407f9989900c8fe609aaf5b4e06338b7452b819`, then nothing.

## C2. The settings fingerprints, before

```
clear; cd /root/nakuru-poultry-platform/deploy/server && wc -l < app.env && sha256sum .env app.env
```

**You should see:** `25`, then `a3d5c3b5…` for `.env` and `49d8a9a5…` for `app.env`
(the same as this afternoon's sitting).

## C3. The update (one line, a few minutes)

```
clear; cd /root/nakuru-poultry-platform && GIT_SSH_COMMAND="ssh -i /root/.ssh/github_deploy -o StrictHostKeyChecking=accept-new" git pull --ff-only git@github.com:solaeg-art/kenya-poultry.git main && SKIP_PULL=1 bash deploy/server/update.sh
```

**You should see:** the download `5407f99..4aedfda`, the build, **`No migrations to apply`**
(nothing in the database changes), web and worker started, and finally `Updated.`
No `Traceback`, no line saying `error`.

**Stop** at `Permission denied`, `Not possible to fast-forward`, `refusing to merge`, a
`Stopped:` line, or any error. Don't retry.

**Paste back:** whether `Updated.` appeared, whether you saw `No migrations to apply`, and
whether any line said `error` or `Traceback`.

## C4. Version, switch, form, settings and update end time (one paste)

```
clear; cd /root/nakuru-poultry-platform && git rev-parse HEAD; cd deploy/server && docker compose exec -T web python manage.py shell -c "from apps.planner.views import public_on; print('switch on:', public_on())"; curl -s -o /dev/null -w 'form %{http_code}\n' --max-time 15 "https://139-59-189-18.sslip.io/planner/en/"; docker compose ps --format '{{.Service}} {{.State}}'; wc -l < app.env; sha256sum .env app.env; date -u +%FT%TZ; date +%s
```

**You should see, in order:**
- `4aedfda162c7060d8fceaf153cb6adaf61380595`
- `switch on: True`
- `form 200`
- four lines: caddy, db, web, worker, each `running`
- `25`, then the same two codes as C2
- a time and a number: the **update end**, the new day 0 point for the 8-day test (I-001)

## C5. Look at the pages on your tablet

Open `https://139-59-189-18.sslip.io/planner/en/` and `…/planner/sw/` (reload if you see the
old look). You should see the green look from the screenshots: green heading and button,
pale-green bird boxes, cream notes. Make one plan if you like (any made-up farm) and check the
"not enough" box is red-tinted.

**Paste back:** "the colours show", or what looks wrong.

---

**If something goes wrong after C3:** the update changes only page designs, so the planner
keeps working either way. Tell the lead; do not repair by hand.
