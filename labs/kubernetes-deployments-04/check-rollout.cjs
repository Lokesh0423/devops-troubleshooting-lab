const { readFileSync } = require("node:fs");
const { join } = require("node:path");

function check(before, after) {
  const { replicas, strategy, selector, template } = after.spec;
  const { maxSurge, maxUnavailable } = strategy.rollingUpdate;
  const same = (left, right) => JSON.stringify(left) === JSON.stringify(right);

  if (strategy.type !== "RollingUpdate" || maxSurge !== 1 || maxUnavailable !== 0) {
    throw new Error("Expected maxSurge=1 and maxUnavailable=0");
  }
  if (replicas !== before.spec.replicas || !same(selector, before.spec.selector)) {
    throw new Error("Replica count and selector must stay unchanged");
  }
  if (same(template, before.spec.template)) {
    throw new Error("Pod template did not change");
  }
  return `Desired replicas: ${replicas}. Surge allowance: ${maxSurge}. Unavailable allowance: ${maxUnavailable}.`;
}

const read = name => JSON.parse(readFileSync(join(__dirname, name), "utf8"));
console.log(check(read("v1.yaml"), read("v2.yaml")));
