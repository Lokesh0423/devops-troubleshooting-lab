const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const published = new Set(require("./registry-fixture.json"));
function check(filename) {
  const manifest = JSON.parse(fs.readFileSync(path.join(__dirname, filename), "utf8"));
  const { image } = manifest.spec.template.spec.containers[0];
  return { image, present: published.has(image) };
}

const bad = check("bad.yaml");
const good = check("good.yaml");
assert.equal(bad.present, false);
assert.equal(good.present, true);
console.log("Missing from fixture:", bad.image);
console.log("Present in fixture:", good.image);
