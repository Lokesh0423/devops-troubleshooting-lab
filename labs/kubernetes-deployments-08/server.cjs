const http = require('node:http');
const { existsSync } = require('node:fs');

function makeServer({ started, dependencyDown }) {
  return http.createServer((request, response) => {
    const statuses = {
      '/startupz': started() ? 200 : 503,
      '/readyz': started() && !dependencyDown() ? 200 : 503,
      '/livez': 200,
    };
    response.writeHead(statuses[request.url] ?? 404);
    response.end();
  });
}

if (require.main === module) {
  let initialized = false;
  setTimeout(() => { initialized = true; }, 8000);
  makeServer({
    started: () => initialized,
    dependencyDown: () => existsSync('/tmp/lab-dependency-down'),
  }).listen(8080, '0.0.0.0');
}

module.exports = { makeServer };
