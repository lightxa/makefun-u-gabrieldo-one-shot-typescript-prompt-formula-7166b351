#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt.

Pure stdlib, deterministic, no network. The entry is a reusable prompt
formula a developer pastes to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass: role, non-negotiable
engineering constraints, a self-verification loop with proof, and
placeholders plus short variants so it adapts to any project.
"""

PART_1 = (
    "ROLE: senior staff TypeScript engineer. Build [APP_NAME]: [FEATURE] "
    "for [USER] on [STACK]. Ship it in ONE pass, zero-bug.\n"
    "\n"
    "HARD RULES (non-negotiable): strict mode on; no any, no @ts-ignore, "
    "no non-null assertion; every function, prop, return fully typed; "
    "validate all inputs at the boundary; every error handled explicitly, "
    "never swallowed; no dead code, no TODO, no placeholder; small pure "
    "functions; pinned deps only; no new dep without one-line "
    "justification.\n"
    "\n"
)

PART_2 = (
    "VERIFY BEFORE SHIPPED: 1) npm run build, zero errors. 2) npm run "
    "lint, zero warnings. 3) npm test passes; cover happy, edge, failure "
    "paths for every new branch. 4) Run the app end to end and confirm "
    "the feature works as specified. 5) Re-read the full diff, fix "
    "everything, re-run all gates from step 1. 6) Proof: paste build, "
    "lint, test output plus files changed. Gate fails: fix, re-run "
    "everything. Never claim shipped on partial output.\n"
    "\n"
    "VARIANTS: MODE=build|fix|review; fix touches only the failing path, "
    "then re-runs all gates."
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
