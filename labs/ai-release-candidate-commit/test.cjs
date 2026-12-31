const assert = require('node:assert/strict');
const { test } = require('node:test');
const { reviewCandidate } = require('./check.cjs');
const evidence = require('./evidence.json');

test('holds a green build from another commit', () => {
  assert.match(reviewCandidate(evidence, 'build-41'), /^HOLD:.*different commit$/);
});

test('accepts a passing build that matches the requested commit for review', () => {
  assert.match(reviewCandidate(evidence, 'build-42'), /^MATCH:/);
});

test('holds an unknown or ambiguous build', () => {
  assert.match(reviewCandidate(evidence, 'missing'), /^HOLD:/);
  const duplicate = { ...evidence, builds: [...evidence.builds, evidence.builds[1]] };
  assert.match(reviewCandidate(duplicate, 'build-42'), /^HOLD:/);
});

test('holds a failed build even when the commit matches', () => {
  const failed = { ...evidence, builds: [{ ...evidence.builds[1], status: 'failed' }] };
  assert.match(reviewCandidate(failed, 'build-42'), /^HOLD:.*did not pass$/);
});
