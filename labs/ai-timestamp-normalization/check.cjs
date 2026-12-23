const assert = require("node:assert/strict");
const events = require("./events.json");

function orderEvents(events) {
  return events.map(({ id, time }) => {
    if (!/(Z|[+-]\d{2}:\d{2})$/.test(time) || !Number.isFinite(Date.parse(time))) {
      throw new Error("Timestamp needs an explicit UTC offset: " + id);
    }
    return { id, utc: new Date(time).toISOString() };
  }).sort((a, b) => a.utc.localeCompare(b.utc));
}

const ordered = orderEvents(events);
assert.deepEqual(ordered, [
  {
    "id": "alert",
    "utc": "2026-12-24T09:00:00.000Z"
  },
  {
    "id": "recovery",
    "utc": "2026-12-24T09:03:00.000Z"
  }
]);
assert.throws(() => orderEvents([{ id: "bad", time: "2026-12-24T09:00:00" }]), /explicit UTC offset/);
console.log(ordered);
