# Check the build commit in an AI-assisted release review

A mock AI recommendation selects `build-41` for release because its CI status is green. The build passed on a different commit. The requested commit appears in `build-42`, which also passed.

Keep the recommendation separate from the release evidence. Check that the selected build ID resolves to exactly one record, that its commit matches the requested commit, and that the build passed. A match means the candidate can go to human review.

## Reproduce

Run these commands with Node.js 22 from this directory. The mock recommendation is the build ID passed to the command.

```bash
node check.cjs build-41
# HOLD: candidate was built from a different commit (exit 1)

node check.cjs build-42
# MATCH: passed build matches requested commit; review still required (exit 0)

node --test test.cjs
# 4 tests pass
```

The tests also hold ambiguous, missing, and failing builds. All evidence is synthetic. The check compares recorded fields. It does not authenticate a build, verify artifact provenance, call an AI model, or deploy anything.
