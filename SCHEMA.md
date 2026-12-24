# What a note carries

One rule comes before the rest: **a fact enters only if anyone can open its source without signing in.** And it is a fact this home says about itself in public.

## The front matter

| Field | What it holds |
|---|---|
| `title` | the home's name, as the home writes it |
| `url` | the page a reader should open first |
| `home` | `taylord-wraps` for the home note, `all` for a note in `how/` |
| `kind` | `home` or `how` |
| `status` | `open` or `being set up` for the home, `in use` for a `how/` note |
| `audience` | always `public` |
| `updated` | the day the note was last read against its sources |
| `short` | the note in one line, used in the index and the digest |
| `people` | optional: names the note uses, all from the home's own public pages |
| `sources` | every address the facts cite, each with `url` and `read`, the day it was read |

## The body

- **A fact is one bullet**, and it ends with where it was read: `([its front page](https://example.org/), read 2026-12-24)`. A blank line stands between facts.
- **`## Always say`** holds the lines that go with every answer about this home. They are the vault's own words, so they carry no source. The digest never drops them.
- **`## Related`** links notes with `[[home]]` or `[[how/how-this-home-is-kept]]`, from the top of the vault.
- Words in “curly quotation marks” are exact.

## What may enter

- This home's public pages: its page on GitHub, its public repositories, its own site, its public changelog.
- Never: anything from a private repository, a private page, a message, a call, a members' space or a screen capture. Never an email address, a phone number, a wallet address, a payment handle or a meeting's join link: point to the home's page that has it.
- No advice and no claims about medicine, law or money.
- When a page and a note differ, the page is right. Read it again, correct the note, and change its dates.
