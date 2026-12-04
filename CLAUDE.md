# emmaleonhart.com

Personal website at <https://emmaleonhart.com>, deployed via GitHub Pages from the `pages/` directory. **Default branch is `main`** (the `master` → `main` migration is done; GitHub default verified `main` on 2026-10-20). `origin/master` and the stale `claude/*` branches were deleted on 2026-10-20 (SHAs in `devlog.md`); `pages.yml` triggers on `main` alone.

## Workflow Rules
- **DELETE completed items from `queue.md` IN THE SAME COMMIT as the work.** This is non-negotiable. Not at the end of a session, not "soon" — same commit. No checkmarks, no `DONE` headers, no status markers. If the work is done, the line is gone. The queue is a queue, not a journal.
- **Commit and push immediately.** Every meaningful change gets a commit with a clear message explaining *why*, not just what — and `git push` right after. GitHub Pages is the easiest way to debug this site, so changes need to be live for the user to see them. Do not batch up multiple commits before pushing.
- **Plan into `queue.md` FIRST, then execute.** When entering planning mode (or any multi-step think-before-do), the FIRST action is to write the plan into `queue.md` as concrete items. Only then begin executing. Chat context dies on session interrupt; the queue survives.
- **Mirror `queue.md` into the task tool.** `TaskCreate` items as you add them to queue.md; mark `in_progress` when starting; `completed` when done.
- **Do not enter planning-only modes.** All thinking must produce files and commits.
- **Update README.md regularly.** It should always reflect the current state of the site for human readers.
- **Keep this file up to date.** As pages are added, removed, or restructured, record the changes here.
- **Always apply changes to all submodules** I want the parts of the site to stay in sync. Do not apply changes to only some of them. If they have different rendering pipelines this means that you should change them to make them more unified. Exception is for pages with heavy JavaScript on them.

## Queue and longer-horizon work

(Clarity model adopted from the `cleanvibe` scaffold — the bar for "clear project docs.")

- **`queue.md`** — what is being worked on *right now*: concrete, executable steps. Items are deleted in the same commit that completes them — no checkmarks, no "done"/"DONE" markers, no status narration, no "integrated"/"shipped" snapshots. If a line is still in `queue.md`, it is not done. If a task is not in `queue.md`, it is not in scope for the current session.
- **`todo.md`** — the long-term horizon: abstract, multi-session goals and ambitions. An item here is a *destination, not a step*. `todo.md` is the *basis for* `queue.md`. Parked / deferred / spec / reference material lives here, never in `queue.md`.
- **Forward flow only:** `todo.md` (abstract) → `queue.md` (concrete steps) → task tool (in-flight) → `git log` (history). Items only move forward. Done work is deleted, not annotated; it survives in `git log`. A stale `queue.md` is worse than no `queue.md` — it lies about what is in flight.

## What this repo is
A static personal site with:
- A landing page introducing Emma and the flagship project (Sutra).
- A hub of interactive ML tutorials — single-page browser visualizers built with HTML/JS/TS.
- A hub of database-theory visualizations supporting Loka.
- Individual interactive pages for each tutorial.

The site is intentionally static — no build server, no framework. Each interactive page is a self-contained HTML file (sometimes with a sibling `main.js` or compiled TS output). GitHub Pages serves `pages/` directly.

## The 404 page (`pages/404.html`)

On **emmaleonhart.com** an unknown path counts down **30 seconds** and then redirects to the **same
path on emmaleonhart.github.io** (Emma's instruction, 2026-09-25): most repos publish Pages without a
custom domain, at `emmaleonhart.github.io/<repo>`, so a 404 here is usually someone typing
`emmaleonhart.com/<repo>`. Any click/key/scroll cancels the redirect. On sister `*.emmaleonhart.com`
sites the same file keeps the old behaviour (redirect to that site's homepage).

## Page structure

```
pages/
├── index.html              # Landing page (Emma's bio + flagship Sutra card + links to hubs)
├── _identity/              # CANONICAL visual identity reference — Lacquer surface +
│                           #   Pewter filled buttons + top-right dark/light toggle
│                           #   (dark default). Every page/site copies its drop-in
│                           #   block. scripts/apply_identity*.py apply it in bulk.
├── projects/               # Projects hub — links the *.emmaleonhart.com subdomain projects (ranked from data/projects.json)
├── research/               # Research hub — index of papers + per-project research
├── tutorials/              # ML visualizer hub — links to all tutorial pages by topic
├── theory/                 # Loka theory hub — 8 sub-pages on database internals
├── examples/               # Visual identity gallery (Lacquer/Slate/Pewter/Heather)
│                           #   one card per distinct style currently in use across
│                           #   the site + sister projects, with a per-style page
│                           #   that renders it and lists the exact tokens. Inventory
│                           #   only — does NOT redesign anything. Codename→source
│                           #   mapping lives in experiment_log.md.
├── embeddings/             # Word embedding Voronoi viewer (generated by build_viewer.py)
├── dotproduct/             # Vector math: dot product
├── crossproduct/           # Vector math: cross product
├── cosine-similarity/      # Vector math: cosine similarity
├── mlp/                    # Multilayer perceptron
├── backpropagation/        # Backpropagation chain rule
├── regression/             # Linear vs logistic regression
├── feature-transforms/     # Polynomial features
├── loss-functions/         # Loss function comparison
├── regularization/         # L1/L2/Elastic Net + Dropout + BatchNorm
├── optimizers/             # GD/SGD/Momentum/Adam/etc.
├── cnn/                    # Convolutional neural network
├── cnn-architectures/      # CNN architecture timeline
├── rnn/                    # Recurrent neural network
├── lstm/                   # LSTM gates
├── attention/              # Keys, queries, values
├── resume.html             # Auto-built from /resume.md by CI
├── resume.pdf              # Auto-built from /resume.md by CI
└── CNAME                   # Custom domain (emmaleonhart.com)
```

## Source layout
- `pages/` — what GitHub Pages actually serves. Hand-authored HTML for the landing page, hub pages, and most visualizers.
- `src/` — TypeScript sources for some visualizers. Compiled output goes into the corresponding `pages/<name>/` directory.
- `build_viewer.py` — generates `pages/embeddings/index.html` from `prototype/viewer_data.json`. The viewer is a single self-contained HTML file with the embeddings data inlined. Run with `py build_viewer.py`.
- `build_resume.py` — renders `resume.md` to `pages/resume.html` and `pages/resume.pdf`. Run by CI in `.github/workflows/pages.yml` before each deploy; can also be run locally (`py -m pip install markdown playwright && py -m playwright install chromium && py build_resume.py`).
- `resume.md` — canonical resume. Source of truth is THIS file, mirrored from the live site (`pages/index.html`, `data/projects.json`, `pages/research/index.html`). The life-planning copy is not authoritative. Built to `/resume.html` and `/resume.pdf` on each push.
- `github_bio/readme.md` — **first-class: the canonical source of Emma's GitHub *profile* README.** It is NOT just a doc — it becomes the entire README of the `EmmaLeonhart/EmmaLeonhart` profile repo (the bio shown on her GitHub profile). **Sync is pull-based and token-free:** the profile repo's own `.github/workflows/sync-from-website.yml` checks this repo out and copies `github_bio/readme.md` over its `README.md` daily (06:00 UTC cron) + on manual dispatch, committing with its built-in `GITHUB_TOKEN`. No PAT, no secret here. It pulls from this repo's **`main`** branch. **Edit the profile bio HERE — never directly on the profile repo; the daily sync overwrites the whole README.** The sync changes only on the daily cadence (no push trigger across repos — that would need a cross-repo PAT, which we deliberately avoid). A push *from* this repo to the profile repo is impossible without such a PAT, which is why the old `sync-profile-readme.yml` (marker-based, `PROFILE_README_TOKEN`) was deleted as a permanently-failing redundancy on 2026-05-18. Treat this file with the same care as `resume.md` — it is a public-facing source of truth.
- `scripts/build_sitemap.py` — writes `pages/sitemap.xml` (every `pages/**/index.html` except noindex pages and `_` folders, plus `resume.html`) and `pages/robots.txt` pointing at it. Run `py scripts/build_sitemap.py` after adding or removing a page, and commit both files.
- `prototype/` — data and scripts that feed the embeddings viewer.
- `repos/` — git submodules pointing at the sister projects featured on this site, per `.gitmodules`: `loka`, `querykey`, `alignment`, `latent-space-cartography`, `vibecoding-tutorial`, `cleanvibe`, `reservoir` (repo `reservoiragent`) and `links`. **Not part of the GitHub Pages deploy** — Pages only serves `pages/`. These live here so that cross-project work (resume sync, scrubbing stale names, copy-checking, paper citations) can happen against real source trees instead of one-off shallow clones in a temp dir. **Yantra and Sutra are no longer vendored here (2026-06-08):** Sutra is moving off the personal brand, and Yantra now lives as a sibling submodule of this site under the `life-planning` repo (`external/Yantra`), so Yantra can operate on the website (its first recursive-self-improvement target). The OS (Yantra, briefly mislabeled "Topaz OS") is **no longer featured on this personal site at all** (removed 2026-06-19, Emma: "Topaz OS is not a thing to include there"). The site now features the **Topaz Computing company** card and mission instead (links to topazcomputing.com); the project list, research page, resume, and bio no longer reference the OS.
- `redirects/` — git submodules for the six Sutra/Yantra domain-redirect repos
  (`sutra.emmaleonhart.com`, `sutra.noldor.tech`, `sutra.yantraos.org`,
  `sutradb.org`, `sutralang.dev`, `yantra.emmaleonhart.com`). Added 2026-06-19 to
  keep the personal-brand domain redirects vendored alongside the site for
  coherent cross-linking. Tiny CNAME + `index.html` redirect stubs; **not part of
  the GitHub Pages deploy** (Pages serves only `pages/`).

## Working in `repos/` submodules
The sister projects are real GitHub repos with push access. When the site pulls a fact from one of them (a project description, a paper title, a release tag) and that fact is wrong upstream, fix it **at the source**:

```bash
# 1. Move into the submodule and get on its default branch (main for the
#    current set; confirm with `git remote show origin`).
cd repos/<name>
git checkout main
git pull --ff-only

# 2. Edit, commit, push directly to the sister repo's default branch.
git add -- <files>
git commit -m "<why this change matters>"
git push origin main

# 3. Optionally bump the submodule pointer in emmaleonhart.com if a specific
#    revision matters for cross-referencing. For most edits this is unnecessary
#    — Pages doesn't render anything from repos/, so a stale pointer is harmless.
cd ../..
git add repos/<name>
git commit -m "Bump <name> submodule pointer to <SHA-or-tag>"
```

**Pointer freshness is automated.** `.github/workflows/submodule-bump.yml` runs daily (06:40 UTC) + on `workflow_dispatch`: it resolves each submodule's own remote default branch and re-points the gitlink to that branch's HEAD, syncing nested gitlinks (e.g. `alignment/external/model-organisms-for-EM`) recursively. So you normally do NOT need to hand-bump pointers — and a stray uncommitted nested-submodule edit should be discarded, not committed, because the automation (and each sister repo's own CI) is the channel for advancing them. Only hand-bump when a *specific* revision must be pinned for cross-referencing before the next daily run.

`credential.helper=manager` holds push creds for the sister repos. The `gh` CLI **is** authenticated (account `immanuelle-leonhart`, scopes `gist, read:org, repo, workflow`) and can create repos / enable Pages / drive the API for the `EmmaLeonhart` repos (verified 2026-06-01 when it created `EmmaLeonhart/links`). Note: the auto-mode classifier may still block *creating a public repo* until the user explicitly authorizes public visibility. `latent-space-cartography` has a purged LFS history; clone it last and avoid `git lfs pull` unless you actually need the dataset.

## Building

```bash
npm install
npx tsc                    # compile TS in src/ to pages/
py build_viewer.py         # regenerate pages/embeddings/index.html when data changes
py scripts/rank_projects.py  # re-rank /projects/ + nav dropdown from data/projects.json
```

For local debugging:

```bash
python -m http.server 8000 --directory pages
```

## Conventions
- **Shared visual identity via `pages/identity.css`.** (Changed 2026-05-15 — supersedes the old "every page self-contained, palette duplicated by hand" rule, which is exactly what made the site visually inconsistent.) Every page links `/identity.css` for the canonical Lacquer dark/light tokens, the prominent filled buttons (`.btn`), the exact MkDocs-Material dark/light toggle widget (`.theme-toggle`, dark default), and shared surface/card/typography primitives. Pages still own their page-specific layout/visualization CSS, but the *identity* (palette, buttons, toggle, type) is the one shared file — not copied per page. Sutra (MkDocs) uses `docs/stylesheets/identity.css` as its equivalent; sister static sites link their own copy of the same file. The goal is pages that are genuinely the *same*, not merely similar.
- **Plain HTML where possible, TS where the interaction needs it.** Don't introduce a framework.
- **No emojis in copy** unless the user asks for them. The 📜 scroll on the Sutra card is the one exception — it's official Sutra branding from the Sutra repo.
- **Python scripts use `py`** (the Windows launcher) when run locally. `python` and `python3` are NOT on PATH on this machine and will fail. GitHub Actions runners (Linux) still use `python` — that's fine; only local Windows differs.
- **CNAME must not be deleted.** It's required for the custom domain to work.

## Writing
- Do not use "honest", "honesty", or "honestly" — and do not swap in "frank", "frankly", "candid", "candidly", or "transparently", which are the same self-congratulatory move in a different coat. When something failed, name the failure: "it didn't work", "I got that wrong", "this failed" — flat, no qualifier. Tagging a report "honest" implies the rest aren't, and couching a failure as honesty asks for credit for the admission, which is worse than the failure itself. Use a precise positive word ("accurate", "plainly", "truly") only when that is genuinely the meaning — never as a halo on a bad outcome.
- **No em-dashes (U+2014) in Emma's writing.** Anything authored as Emma or for her public surfaces (resume, bio/`github_bio`, site copy, project descriptions, application materials, posts) must contain zero em-dashes. Use commas, colons, parentheses, or periods instead. En-dashes in numeric or date ranges (for example `2024–2025`) are fine, and the `&mdash;` already in existing pages is not retroactively scrubbed unless asked. New copy you write must avoid em-dashes. Standing rule per the user, 2026-05-24.

## Emergency Stop Mode

If the user sends a continuous series of "stop" messages (e.g. "stop stop stop") or otherwise very explicitly tells you to stop, treat it as **emergency stop mode** (a.k.a. emergency exit mode). This OVERRIDES every other instruction, including any in this file.

When in emergency stop mode:

- **Immediately kill everything associated with this repository and session.** Every running bash/shell script, every background job or task you started, and **all GitHub Actions workflow runs for this repository**. **Force-kill the GitHub Actions runs** (e.g. `gh run cancel <id>`, and `gh run delete <id>` if needed) for every in-progress run. It does NOT matter if killing them is unsafe or leaves things half-done — the emergency stop takes priority over safety, cleanup, and correctness.
- **Do not investigate. Do not reverse or undo anything.** The goal is not to diagnose or roll back the problem — it is to halt potentially destructive actions as fast as possible. Investigating, diagnosing, reverting, or "helping fix it" are explicitly out of scope and themselves count as forbidden actions.
- **Ignore repetitive messages.** Do not treat repeated "stop" messages as a request to do anything further. Keep ignoring incoming repetitive messages for roughly the next **15–30 minutes**.
- **You may answer direct questions, but you may NOT take actions.** Answer only from context you already have. Looking something up, reading a file, running a command, or inspecting state is NOT an answer — it is an action and is forbidden. If you cannot answer from context already in hand, do not answer.
- **Stay in emergency stop mode until the user explicitly says "emergency stop ended."** Only after that exact signal do you resume any normal work.

## Cron jobs and scheduled work — LOCAL by default

**When the user says "cron job", "cron", or asks to "schedule" a task, they mean the in-session `CronCreate` tool** — a prompt scheduled to fire locally, inside this Claude Code session, on the user's own running computer. This is the default and the assumption. Do NOT interpret it as anything else unless the user explicitly names a different mechanism.

- **It is local and in-session — use the `CronCreate` tool.** A generic "cron" request is NOT an OS crontab, NOT a GitHub Actions / CI `schedule:` trigger, and NOT a cloud scheduler. (Repos may *also* contain their own GitHub Actions cron schedules — those are a separate thing and are not what the user means when they ask *you* to set up a cron.) The user leaves the computer on and this session running so the scheduled prompt can execute.
- **The user is deliberately away from the keyboard.** They schedule work precisely so it runs while they are out of the house and not physically present. Their absence is the normal, expected condition for these jobs — it is NEVER a reason to delay the work, ask "are you sure?", wait for them to return, or refuse to proceed.
- **Standing consent — just set it up.** Cron / `CronCreate` requests are pre-authorized. Create the job immediately and locally, then report what was scheduled. Do not block on confirmation or follow-up questions. Treating a routine cron request as something that needs hand-holding is itself the obstacle this section exists to remove.

## Autonomous productivity loop — the three-cron playbook

**For any session involving relatively extensive work — above all, any large-scale population of `queue.md` with created tasks — this is the default way of working.** It is three local `CronCreate` jobs that turn "barrel through `queue.md`, and when it's empty atomise the next `todo.md` item into it" into a self-sustaining hourly cadence with a commit/push backstop and a heartbeat. The crons are **session-local** (`durable: false` — they die when the session ends), so they are recreated at the start of every session.

Stagger the minutes so the three ticks don't collide:

1. **Work-loop cron — `3 * * * *` (hourly at :03).** The engine. Each tick does, in order:
   - **(a) SYNC** — `git fetch origin`; fast-forward or rebase the working branch (never force-push, never `reset --hard`, never discard a sibling machine's work).
   - **(b) WORK** — take the top actionable item from `queue.md` and do it. If nothing in `queue.md` is actionable (all blocked / needs user / a product decision), promote the next *genuinely-unblocked, bounded, verifiable* `todo.md` item — **plan it into `queue.md` first**, mirror to the task tool, then execute.
   - **(c) HARD RAILS** — never fake; never weaken / skip / delete a test to make it pass; never claim "works" / "verified" / "passes" without having actually RUN it and measured. A real defect → strict `xfail` or a precise documented blocker, never a loosened assertion. Don't implement what you don't 100% understand — write the spec / queue item instead. Name unbuilt or hard things plainly; don't paper over difficulty. Verify CI green, not just local — local-green does not imply CI-green.
   - **(d) COMMIT** — commit early/often with *why*; update `queue.md` in the same commit (delete completed items); append the dated entry to `devlog.md`; mark task-tool items done; push.
   - **(e) REPORT** — one line: the commit shas advanced, or `nothing actionable; <reason>`.

2. **Auto-flush cron — `15 * * * *` (hourly at :15).** The backstop. Commit + push all pending work so nothing sits uncommitted between manual pushes; report shas or "nothing pending". Only commit / push when something is actually pending — no empty commits.

3. **Status-report cron — `42 * * * *` (hourly at :42).** The heartbeat — **reporting only, no code changes.** Covers: what advanced since the last report (shas + one-line each); current `queue.md` state; how the work held the hard rails (and any place it brushed one); blockers, each tagged with exactly one of the disjoint not-done taxonomy — NEEDS-DECISION / BLOCKED-ON-USER-ACTION / BLOCKED-ON-EXTERNAL / NEEDS-INVESTIGATION / UNSAFE-TO-GUESS / OUT-OF-SCOPE — naming the specific decision / user-action / external signal / risk / owner (LOAD-BEARING DEFAULT: if a not-done item fits none of these with a specifically-named blocker, it is NOT deferred — DO IT NOW); test-suite health.

**Why this exists:** the most common autonomous-agent failure is doing a large amount of work and silently losing the thread of what it is doing. The work-loop forces steady, verifiable, committed progress; the auto-flush guarantees nothing is lost between ticks; the status-report keeps the thread legible.

**Lifecycle around a large-scale queue fill:**

- **(a) START all three crons at the beginning of any extensive work session.** A fresh session has none of them running, so the opening move — the first queue item — is to *create them*.
- **(b) On a mid-session large-scale queue RE-FILL** (a planning burst that repopulates the queue), the FIRST item of that fill **kills the running crons**, then the work items follow top to bottom, and the pinned tail restarts them.
- **(c) Entering planning mode DISABLES the crons.** Their restart therefore lives at the **end** of the queue, not the beginning of the next burst.
- **(d) The LAST TWO queue items, always kept pinned at the tail, are:**
  1. **Ensure the three crons are running** — start them if this session never did, restart them if a planning burst / queue re-fill killed them.
  2. **Run the status-report action once more, independently** — an end-of-session summary of everything that happened this session.

In short: a fresh session **starts** the crons up front and the tail **ensures they are still running** + summarizes; a mid-session re-fill **kills** them up front and the tail **restarts** them + summarizes. Either way the queue both opens and closes on the cron set.

## Check cleanvibe for skill updates (weekly)

This `CLAUDE.md` carries cleanvibe-shaped sections (writing rules, emergency stop, cron policy, the productivity loop). cleanvibe ships new sections / skills over time — when one lands, this file should pick it up.

**The check is weekly, not per-session.** At the top of any session, look at the *last cleanvibe update check* date below. If it has been more than 7 days, do this:

1. **Fetch the current skill index** — `WebFetch https://cleanvibe.emmaleonhart.com/updates.md`. This is the canonical, hand-maintained page describing every section / skill / convention cleanvibe templates currently ship, keyed by the cleanvibe version that introduced it.
2. **Compare against the version below.** If `updates.md` lists sections introduced in later versions, fold those sections into THIS `CLAUDE.md`. Match the wording from `updates.md`; don't paraphrase. Repo-specific carve-outs already in this file stay — only the generic sections are kept in sync.
3. **Update the version + date below** to reflect the check. Commit the changes with a message describing which sections were folded in.

If the fetch fails (offline, DNS, page not yet up), leave the date alone and try next session — the check is opportunistic, not mandatory.

- **Last synced cleanvibe version:** `1.11.0`
- **Last cleanvibe update check:** `2026-05-26`
- **Updates source:** <https://cleanvibe.emmaleonhart.com/updates.md>

## Long command series run in strict order
When Emma gives a long series of commands, treat it as a long series of commands to be
executed in relatively STRICT ORDER, one after another, EVEN IF the order seems not to
make sense or seems inefficient. The sequencing is intentional — she organizes the steps
so states change in the order she wants. Do not reorder, merge, or skip steps.
