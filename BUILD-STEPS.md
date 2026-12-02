# How to start building the new features

Do these steps once, in order. Each step is small.

---

## Step 1: Buy the second AI (OpenCode Go)

The building team uses a second AI to check Claude's work.

1. On your tablet, open **Chrome**.
2. Go to **opencode.ai**.
3. **Sign up** (make an account).
4. **Subscribe** to **OpenCode Go** (it is paid).
5. Find your **API key** and **copy** it.

Keep the key secret. Never paste it into a chat.

---

## Step 2: Put the key into Claude's settings

1. In **Chrome**, go to **claude.ai/code**.
2. Open a **claude30** session.
3. At the top, tap the **environment** name, then tap **Edit**.
4. Find **Network access**. Add these two, one per line:
   - `opencode.ai`
   - `registry.npmjs.org`
5. Find **Environment variables**. Add one line:
   - `OPENCODE_API_KEY=` and then paste your key right after the `=`
   - Example of the shape (not a real key): `OPENCODE_API_KEY=abc123...`
6. Tap **Save**.

---

## Step 3: Build the blog and academy (first piece)

1. Open the **Claude app** → **Code** → **claude30**.
2. Start a **new** session.
3. Type exactly:

   ```
   /feature Build the Now slice from initiative I-001
   ```

4. Claude shows you a plan. Read it. If it is fine, type: `I approve`.
5. Wait. The builder, reviewer and tester work by themselves.
6. At the end you get a short report.
7. Type: `Open a pull request`.
8. Open the **GitHub app**, find the pull request, tap **Merge**.

---

## Step 4: Fix the sign-in weakness

1. Start a **new** claude30 session.
2. Type exactly:

   ```
   /feature fix the sign-in code race: simultaneous wrong codes must still stop the code after 5 tries
   ```

3. Approve the plan, wait for the report.
4. Type: `Open a pull request`, then tap **Merge** in the GitHub app.

---

## Step 5: Put the new version on your test website (droplet)

1. Open **DigitalOcean** → your **Droplet** → tap **Console**.
2. Type:

   ```
   cd /root/nakuru-poultry-platform
   bash deploy/server/update.sh
   ```

3. When it asks:
   - **Username:** your GitHub username
   - **Password:** a **read-only GitHub token** (not your GitHub password)
4. Wait for the word **Updated.**
5. Open your test website. The new **Learn** pages are there.

### How to make a read-only GitHub token (if you need a new one)

1. Go to **github.com** → your picture → **Settings**.
2. **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
3. Name: `droplet update`. Expiration: **7 days**.
4. Repository access: **Only select repositories** → **kenya-poultry**.
5. Permissions → **Contents** → **Read-only**.
6. Tap **Generate token** and copy it (it starts with `github_pat_`).

---

## Good to know

- **The farm planner cannot be built yet.** The planning toolkit first needs
  its "sensitive-work trial". Nothing for you to do now.
- **If anything shows an error,** copy the message (never a key or token)
  into a Claude session and ask for help.
- **Before you close a session,** type: `Save everything and push it to GitHub.`
