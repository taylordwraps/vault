# AGENTS.md: for any agent that arrives in this vault

This repository is meant to be public. Write only what anyone may read.

## Taylor'd Wraps: the rules for words

1. Write "Taylor'd Wraps". `taylordwraps` is only the address.
2. Only the shop decides what is said about it.
3. No price, no quote and no order: a job is asked about on the shop's own site.
4. Nothing from a customer, and nothing from a private message.

## The one rule for facts

**Only what the home publishes, with its page and the day it was read.** Open the page; do not write from memory, from a conversation or from another note.

## Read in this order

1. This file.
2. [`home.md`](home.md): the home's own note.
3. [`how/how-this-home-is-kept.md`](how/how-this-home-is-kept.md): branches, pull requests, who merges.
4. [`SCHEMA.md`](SCHEMA.md), before changing anything.

If a note does not say, say that it does not say.

## Add or correct a note

1. Work on a short branch. A thought that is not ready goes in [`inbox/`](inbox/README.md).
2. Change the note, its `sources` and its dates.
3. Run `python3 scripts/index.py`, then `python3 scripts/check.py`, then `python3 scripts/check.selftest.py`. Add `--live` to `check.py` when you changed an address. A refusal is fixed in the note, never by loosening the check.
4. Commit with the two credit lines ([the spec](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)); run `sh scripts/install-hooks.sh` once in a fresh clone.
5. Open a pull request into `main` and stop. A person merges, with a merge commit.

## What never goes in a public vault

Anything from a private repository, page, message, call, meeting, members' space or screen capture. Email addresses, phone numbers, wallet addresses, payment handles, meeting join links, keys or passwords. Anything about a person's health, recovery, money, housing or family that the person has not published. A note about what someone might want.

**Delete nothing.** Move it with `git mv`, or mark it retired.
