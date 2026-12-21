function unsupported(events, claims) {
  const ids = new Set(events.map(event => event.id));
  return claims.filter(claim =>
    !Array.isArray(claim.evidence) || claim.evidence.length === 0 ||
    claim.evidence.some(id => !ids.has(id))
  ).map(claim => claim.text);
}

const { events, claims } = require("./fixture.json");
const flagged = unsupported(events, claims);
if (flagged.length !== 1 || flagged[0] !== claims[1].text || unsupported(events, claims.slice(0, 1)).length !== 0) {
  throw new Error("Unexpected fixture results");
}
console.log("Flagged:", flagged[0]);
console.log("Corrected summary: all references exist.");
