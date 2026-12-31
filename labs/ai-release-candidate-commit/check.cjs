const { readFileSync } = require('node:fs');
const { join } = require('node:path');

function reviewCandidate(evidence, candidate) {
  const sha = /^[a-f0-9]{40}$/;
  const requested = evidence.requested_commit;
  if (typeof requested !== 'string' || requested.length !== 40 || !sha.test(requested)) {
    return 'HOLD: requested commit is missing or invalid';
  }

  const matches = evidence.builds.filter(build => build.id === candidate);
  if (!candidate || matches.length !== 1) {
    return 'HOLD: expected exactly one matching build';
  }

  const [build] = matches;
  if (build.commit !== requested) {
    return 'HOLD: candidate was built from a different commit';
  }
  if (build.status !== 'passed') {
    return 'HOLD: candidate build did not pass';
  }

  return 'MATCH: passed build matches requested commit; review still required';
}

if (require.main === module) {
  const evidence = JSON.parse(readFileSync(join(__dirname, 'evidence.json'), 'utf8'));
  const result = reviewCandidate(evidence, process.argv[2]);
  console.log(result);
  process.exitCode = result.startsWith('HOLD') ? 1 : 0;
}

module.exports = { reviewCandidate };
