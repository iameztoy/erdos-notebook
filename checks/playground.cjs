// Exhaustively compare the interface logic with interval sums from prefix differences.
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const context = {document: { getElementById: () => null }};
vm.runInNewContext(readFileSync(join(__dirname, "../docs/assets/notebook.js"), "utf8"), context);

function expected(numbers, limit) {
  const sums = [0];
  const result = [];
  for (const n of numbers) sums.push(sums.at(-1) + n);
  for (let end = 2; end <= numbers.length; ++end) {
    for (let start = Math.max(0, end - limit); start < end - 1; ++start) {
      const total = sums[end] - sums[start];
      if (numbers.includes(total)) result.push(numbers.slice(start, end).join("+") + "=" + total);
    }
  }
  return result.sort();
}

for (let mask = 0; mask < 65536; ++mask) {
  const numbers = [];
  for (let i = 0; i < 16; ++i) if (mask & 1 << i) numbers.push(i + 1);
  for (const limit of [3, Infinity]) {
    const actual = Array.from(context.violations(numbers, limit), row => row.terms.join("+") + "=" + row.sum);
    assert.deepEqual(actual.sort(), expected(numbers, limit));
  }
}
console.log("Passed all 65,536 sets under both rules.");
