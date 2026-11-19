# How to use claude30 from your Android tablet

claude30 holds **two AI teams**. You talk to them in plain words. They do the
work on a computer in the cloud, so your PC can stay off.

| Team | What it does | How you start it |
| --- | --- | --- |
| **Planning team** | Turns an idea into an approved plan: questions, options, design, small steps | `/discover` + your idea |
| **Building team** | Builds the plan: planner → builder → reviewer → tester | `/feature` + what to build |

You stay the boss. Neither team approves anything without your "yes".

---

## Part 1: One-time setup (about 15 minutes)

### 1. Install two apps from the Google Play Store
- **Claude** (by Anthropic). Sign in with your Claude account. The cloud
  "Code" feature needs a paid plan (Pro or Max).
- **GitHub** (by GitHub). Sign in as **solaeg-art**. You'll use it to look at
  files and to accept finished work.

### 2. Connect Claude to your GitHub
1. In the Claude app, open the menu and tap **Code**.
2. Tap **Connect GitHub** (or "Select repository").
3. GitHub asks which repositories Claude may use. Pick
   **solaeg-art/claude30** (you can add more later) and tap **Install / Authorize**.

### 3. Building team only: add the second AI
The building team checks Claude's work with a *different* AI, so mistakes get
caught. That AI is reached through **OpenCode Go**, a separate paid
subscription. **Skip this step if you only want the planning team.**

1. On your tablet, open **opencode.ai** in Chrome, sign up, subscribe to
   **OpenCode Go**, and copy your API key.
2. Open **claude.ai/code** in Chrome (the settings are easier there than in
   the app). Open the **environment** settings for your sessions:
   - **Network access:** choose **Full** (or add `opencode.ai` and
     `registry.npmjs.org` to the allowed list).
   - **Environment variables:** add a line `OPENCODE_API_KEY=` followed by
     your key.
3. Save. Every new claude30 session now installs and starts the second AI
   automatically.

Never paste the key into the chat or into a file. It belongs only in that
settings box.

---

## Part 2: Every time you work

1. Claude app → **Code** → choose **claude30** → start a new session.
2. Type a command:

```
/discover I want a booking page where customers pick a delivery slot
```

3. Answer the questions (at most 5 at a time). "I don't know" is fine.
4. Make decisions in plain words: "I choose Option A", "I approve".
5. **Before you close:** type
   `Save everything and push it to GitHub.`

### Accepting finished work
Cloud sessions save to a separate **branch** (a draft copy). To make it the
main version:
- Ask Claude: `Open a pull request for this work.`
- In the **GitHub app**, open the pull request and tap **Merge**.

---

## Part 3: From idea to built feature

| Step | You type | You do |
| --- | --- | --- |
| 1. Plan | `/discover <idea>` | Answer, choose options, approve each stage |
| 2. Hand over | (the planning team finishes with a "work package") | Give final approval |
| 3. Build | `/feature Build the Now slice from initiative I-001` | Approve the plan before building starts |
| 4. Check | (builder → reviewer → tester run by themselves) | Read the short report |
| 5. Keep it | `Open a pull request` | Tap **Merge** in the GitHub app |

## Handy phrases

| You want to… | Type |
| --- | --- |
| Continue an idea | `/discover I-001` |
| See where things stand | `Where are we on I-001? What's next, in plain words?` |
| Change your mind | `I want to change the requirements for I-001.` |
| Check the second AI is working | `Is the building team's OpenCode server running?` |

## Good to know
- Don't paste passwords, card numbers, or people's personal details.
- Ideas involving payments, health or personal data get extra checks, and the
  planning team won't give final "ready to build" sign-off for them yet.
- If the building team says its workers are unavailable, Part 1 step 3 isn't
  finished. The planning team still works without it.
