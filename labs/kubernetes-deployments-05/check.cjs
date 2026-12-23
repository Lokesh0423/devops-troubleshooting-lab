const fs = require("node:fs");
const path = require("node:path");

function check(previous, changed, restored) {
  const path = deployment => deployment.spec.template.spec.containers[0].readinessProbe.httpGet.path;
  if (previous.spec.revisionHistoryLimit < 1 || path(previous) !== "/" || path(changed) !== "/missing-health") {
    throw new Error("Expected retained history and a changed readiness path");
  }
  if (JSON.stringify(restored.spec.template) !== JSON.stringify(previous.spec.template)) {
    throw new Error("Previous Pod template was not restored");
  }
  return "Fixture check: / -> /missing-health -> /";
}

const read = name => JSON.parse(fs.readFileSync(path.join(__dirname, name), "utf8"));
const previous = read("good.yaml");
const changed = read("bad.yaml");
console.log(check(previous, changed, read(process.argv[2] || "good.yaml")));
