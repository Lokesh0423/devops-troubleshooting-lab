const assert = require('node:assert/strict');
const { once } = require('node:events');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { makeServer } = require('./server.cjs');

const readContainer = name =>
  JSON.parse(readFileSync(join(__dirname, name)))
    .spec.template.spec.containers[0];

async function main() {
  const bad = readContainer('bad.yaml');
  const good = readContainer('good.yaml');
  assert.deepEqual({
    ...bad,
    livenessProbe: {
      ...bad.livenessProbe,
      httpGet: { ...bad.livenessProbe.httpGet, path: good.livenessProbe.httpGet.path },
    },
  }, good);

  let started = false;
  let dependencyDown = false;
  const server = makeServer({ started: () => started, dependencyDown: () => dependencyDown });
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const probeStatus = async probe => {
    const response = await fetch(`http://127.0.0.1:${server.address().port}${probe.httpGet.path}`);
    await response.arrayBuffer();
    return response.status;
  };
  const check = async (label, container, expected) => {
    const actual = await Promise.all([
      probeStatus(container.startupProbe),
      probeStatus(container.readinessProbe),
      probeStatus(container.livenessProbe),
    ]);
    assert.deepEqual(actual, expected, label);
    console.log(`${label}: startup=${actual[0]} readiness=${actual[1]} liveness=${actual[2]}`);
  };

  try {
    await check('starting (corrected)', good, [503, 503, 200]);
    started = true;
    await check('healthy (original)', bad, [200, 200, 200]);
    dependencyDown = true;
    await check('dependency down (original)', bad, [200, 503, 503]);
    await check('dependency down (corrected)', good, [200, 503, 200]);
    dependencyDown = false;
    await check('recovered (corrected)', good, [200, 200, 200]);
  } finally {
    server.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
