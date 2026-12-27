const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

function run(name) {
  const manifest = JSON.parse(fs.readFileSync(path.join(__dirname, name), "utf8"));
  const container = manifest.spec.template.spec.containers[0];
  const env = Object.fromEntries(container.env.map(({ name, value }) => [name, value]));
  const prefix = "mkdir -p /www\nprintf '%s\\n' ok > /www/index.html\n";
  const suffix = "exec httpd -f -p 8080 -h /www";
  assert.ok(container.args[0].startsWith(prefix));
  assert.ok(container.args[0].endsWith(suffix));
  const guard = container.args[0].slice(prefix.length, -suffix.length);
  const output = spawnSync(container.command[0], [...container.command.slice(1), guard], { env, encoding: "utf8" });
  if (output.error) throw output.error;
  return output;
}

const broken = run("bad.yaml");
assert.equal(broken.status, 78);
assert.equal(broken.stderr.trim(), "APP_MODE must be serve");
console.log("Bad config: exit 78, APP_MODE must be serve");
const fixed = run("good.yaml");
assert.equal(fixed.status, 0);
assert.equal(fixed.stdout.trim(), "Starting HTTP server");
console.log("Fixed config: exit 0, reached HTTP server startup");
