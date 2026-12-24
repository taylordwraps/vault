#!/usr/bin/env python3
"""Proves that check.py refuses what it should: each case breaks the home note in one way. Nothing is written to disk."""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check, vault


def main():
    slug = vault.HOMES[0]
    good = vault.load(os.path.join(vault.ROOT, "home.md"))
    people = set(good["fields"].get("people") or [])
    assert not check.check_note(good, people, ["Zebedee"]), "home.md is refused before it is broken"
    related = lambda line: lambda t: t.replace("## Related", line + "\n\n## Related", 1)
    fact = lambda line: lambda t: re.sub(r"(\n## (?!Always say|Related)[^\n]*\n\n)", lambda m: m.group(1) + line + "\n\n", t, count=1)
    cases = [("no sources", lambda t: t.replace("sources:", "sauces:", 1), "no sources"),
             ("a fact without a source", fact("- A secret handshake."), "without a source"),
             ("an address that is not listed", fact("- X. ([a](https://example.org/), read 2026-12-24)"), "not listed"),
             ("not public", lambda t: t.replace("audience: public", "audience: members", 1), "audience"),
             ("an email address", related("Write to someone" + "@example.org"), "email"),
             ("a phone number", related("Call (555) 555" + "-0100"), "phone"),
             ("a private name", related("Zebedee was here."), "private list"),
             ("a broken link", related("[[how/nowhere]]"), "no note")]
    if slug in vault.NO_NAMES: cases.append(("a full name", related("Kept by Jane Example."), "shaped like"))
    if slug in vault.NO_PRONOUN: cases.append(("a pronoun nobody stated", related("She decides."), "pronoun"))
    for need in vault.MUST.get(slug, []):
        cases.append((f'the line "{need}" gone', lambda t, need=need: t.replace(need, "x"), "must say"))
    failed = 0
    for what, break_it, expect in cases:
        note = dict(good, text=break_it(good["text"]))
        note["fields"], note["body"] = vault.front(note["text"])
        note["sections"] = vault.sections(note["body"])
        ok = note["text"] != good["text"] and any(expect in b for b in check.check_note(note, people, ["Zebedee"]))
        failed += not ok
        print("ok  " if ok else "FAIL", "refuses", what)
    print(f"selftest: {len(cases) - failed} of {len(cases)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
