const assert = require("node:assert/strict");
const attempts = require("./attempts.json");

const byCheck = Map.groupBy(attempts, attempt => attempt.check);
const summary = [...byCheck].map(([check, records]) => {
  const ordered = records.toSorted((a, b) => a.attempt - b.attempt);
  return {
    check,
    finalResult: ordered.at(-1).result,
    failedAttempts: ordered.filter(record => record.result === "failed").map(record => record.attempt),
  };
});

assert.deepEqual(summary, [
  { check: "checkout", finalResult: "passed", failedAttempts: [] },
  { check: "orders", finalResult: "passed", failedAttempts: [1] },
]);
console.log("orders: passed on retry; failed attempt 1 retained");
console.log("checkout: passed; no failed attempts");
