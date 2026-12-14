# Prospect agent

A small B2B prospecting agent. Every weekday at 07:00 UTC it reads the target
companies in `targets.csv`, scores each one against the ideal customer profile
in `icp.md` with an LLM, and drafts a first email for the best ones. A web page
shows the leads by score and the drafts to review.

It drafts and never sends. The companies in `targets.csv` are fictional.

## Deploy with Nerdit

Connect [Nerdit](https://nerdit.ai) to your coding agent, then ask:

> Deploy https://github.com/lwi00/prospect-agent on my box, with its
> database, and keep it private.

Your agent creates the Postgres database, deploys the app, and sets up the
daily schedule from `nerdit.toml`.

The app needs a model alias named `fast` on the machine. If there is none,
your agent tells you how to add your provider key. No key goes in this repo.

## What is in the repo

| File | Role |
|---|---|
| `nerdit.toml` | What Nerdit runs: the app, a Postgres database, a model, a daily schedule, a monthly token limit |
| `main.py` | The web page and the scheduled run |
| `migrate.py` | Creates the tables and loads `targets.csv` before each release |
| `icp.md` | Your ideal customer profile, in plain words |
| `targets.csv` | The companies to score |

## Make it yours

Replace `icp.md` and `targets.csv`, push, and ask your agent to redeploy.
