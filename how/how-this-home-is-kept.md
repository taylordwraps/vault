---
title: "How this home is kept"
url: https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md
home: all
kind: how
status: in use
audience: public
updated: 2026-12-24
short: "A helper works on a branch and opens a pull request; a person with the role merges, with a merge commit; nothing is deleted."
sources:
  - url: https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-002-pull-requests-and-promotes.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-003-private-houses-everything-public-lanes-witness.md
    read: 2026-12-24
  - url: https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md
    read: 2026-12-24
---

# How this home is kept

A helper works on a branch and opens a pull request; a person with the role merges, with a merge commit; nothing is deleted.

## A change

- Pull the latest copy, then work on a short branch, from preview where the repository has one and from main where it does not. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- A person with the role reads the pull request and merges it. ([SOP-OPS-001](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-001-how-a-change-travels.md), read 2026-12-24)

- “Helpers may prepare everything up to the merge; a human merges.” ([SOP-OPS-002](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-002-pull-requests-and-promotes.md), read 2026-12-24)

- Merge commits only: a squash folds many commits into one and erases the record of who made each. ([SOP-OPS-002](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-002-pull-requests-and-promotes.md), read 2026-12-24)

## A helper

- A helper never force-pushes, never approves its own pull request and never changes a repository's settings. ([Working with the fleet](https://github.com/drasticstatic/my-template/blob/main/walkthroughs/WORKING-WITH-THE-FLEET.md), read 2026-12-24)

- Every commit says which agent and which model made it, and in which session. ([the attribution spec](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md), read 2026-12-24)

## What may be public

- “A public lane never publishes a file a machine or a person has not read.” ([SOP-OPS-003](https://github.com/drasticstatic/my-template/blob/main/sop-template/repo/OPS/SOP-OPS-003-private-houses-everything-public-lanes-witness.md), read 2026-12-24)

## Related

- [[home]]
