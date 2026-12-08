#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry (variant 2).

Pure stdlib, deterministic, no network. Variant 2 takes a different
angle from variant 1: a principal engineer / release-captain role,
contract-first design, a Result-based error taxonomy, and a five-step
proof loop that ends with an evidence pack instead of a pasted log.
"""

PART_1 = (
    "ROLE: principal engineer and release captain. Build [PRODUCT] for "
    "[AUDIENCE] on [PLATFORM]: [GOAL]. One pass, production-ready.\n"
    "\n"
    "CONTRACT FIRST: design the public API and data shapes before any "
    "implementation; every type explicit, no any, no as-casts, no "
    "ts-ignore, no ts-expect-error; narrow unknown inputs at the "
    "boundary into Result<T, E> or a discriminated union; classify "
    "errors (user, network, bug); handle or log each; keep pure logic "
    "apart from I/O; no global mutable state; pin deps and commit the "
    "lockfile.\n"
    "\n"
)

PART_2 = (
    "PROOF LOOP (repeat until green): 1) tsc --noEmit clean. 2) eslint "
    "--max-warnings 0 clean. 3) vitest covers happy, edge, and failure "
    "cases for every new branch. 4) Smoke-test the real user flow "
    "(Playwright or curl). 5) Re-read your own diff twice and delete "
    "anything unused. Ship only with the evidence pack: build log, lint "
    "log, test report, smoke result, files changed. Any failed gate "
    "restarts the loop from step 1.\n"
    "\n"
    "DIALS: SCOPE=full|mvp|harden; RISK=low|high sets test depth."
)

ENTRY = PART_1 + PART_2


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
