"use strict";

const controls = document.getElementById("submission-controls");
if (controls) {
  const search = document.getElementById("topic-query");
  const dates = controls.querySelectorAll("button[data-date]");
  const list = document.getElementById("submissions");
  const count = document.getElementById("match-count");
  const empty = document.getElementById("no-matches");
  const normalize = s => s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase().replace(/[-’]/g, " ");
  const entries = Array.from(list.children, row => ({
    row,
    number: row.querySelector(".number").textContent,
    words: normalize(row.querySelector(".submission-topic").textContent)
  }));
  let date = "";
  function filterSubmissions() {
    const terms = normalize(search.value.trim()).split(/\s+/);
    let matches = 0;
    for (const {row, number, words} of entries) {
      const selected = !date || date === row.dataset.day;
      const found = terms.every(term => term.startsWith("#") ? number === term :
        number.includes(term) || words.includes(term));
      row.hidden = !(selected && found);
      if (!row.hidden) matches++;
    }
    for (const button of dates) {
      button.setAttribute("aria-pressed", String(date === button.dataset.date));
    }
    count.textContent = matches + " of " + entries.length + " submissions";
    empty.hidden = matches !== 0;
  }
  function clearSubmissions() {
    search.value = "";
    date = "";
    filterSubmissions();
  }
  for (const button of dates) {
    button.addEventListener("click", () => {
      date = button.dataset.date;
      filterSubmissions();
    });
  }
  search.addEventListener("input", filterSubmissions);
  document.getElementById("reset-submissions").addEventListener("click", () => {
    clearSubmissions();
    search.focus();
  });
  document.querySelectorAll('.submission-note a[href^="#problem-"]').forEach(link => {
    link.addEventListener("click", clearSubmissions);
  });
  window.addEventListener("pageshow", filterSubmissions);
  controls.hidden = false;
  filterSubmissions();
}

const knot = document.getElementById("knot");
if (knot) {
  const legends = ["(2, 3)", "(2, 5)", "(3, 4)"];
  let figure = 0;
  document.querySelectorAll("[data-change]").forEach(button => {
    button.hidden = false;
    button.addEventListener("click", () => {
      figure = (figure + Number(button.dataset.change) + legends.length) % legends.length;
      const title = "Torus knot " + legends[figure];
      knot.src = "assets/knot-" + (figure + 1) + ".svg";
      knot.alt = title + " drawn as a bundle of fine curves";
      const index = document.createElement("b");
      index.textContent = "Fig. 0" + (figure + 1);
      document.getElementById("legend").replaceChildren(index, " " + title);
    });
  });
}

// Positive, distinct entries are sorted before testing consecutive positions.
function violations(values, maxLength) {
  const found = [];
  const selected = new Set(values);
  for (let i = 0; i < values.length; i++) {
    let sum = values[i];
    for (let j = i + 1; j < values.length && j < i + maxLength; j++) {
      sum += values[j];
      if (sum > values[values.length - 1]) break;
      if (selected.has(sum)) found.push({terms: values.slice(i, j + 1), sum});
    }
  }
  return found;
}

const experiment = document.getElementById("interactive");
if (experiment) {
  const initial = [1, 2, 4, 8, 15];
  const grid = document.getElementById("numbers");
  const answer = document.getElementById("answer");
  let set = new Set(initial);
  function update() {
    const values = [...set].sort((a, b) => a - b);
    const short = experiment.querySelector("input:checked").value === "short";
    const hits = violations(values, short ? 3 : Infinity);
    for (const button of grid.children) {
      const n = Number(button.textContent);
      button.setAttribute("aria-pressed", String(set.has(n)));
      button.classList.toggle("hit", hits[0]?.sum === n);
      button.classList.toggle("term", hits[0]?.terms.includes(n) ?? false);
    }
    const label = document.createElement("strong");
    const detail = document.createElement("span");
    answer.classList.toggle("conflict", hits.length > 0);
    if (hits.length) {
      label.textContent = hits[0].terms.join(" + ") + " = " + hits[0].sum;
      detail.textContent = hits.length === 1 ? "One forbidden sum lands in the set." :
        hits.length + " forbidden runs. The first is highlighted.";
    } else if (values.length < 2) {
      label.textContent = "Choose at least two integers";
      detail.textContent = "A single member cannot form a run of two.";
    } else {
      label.textContent = "No forbidden sums";
      detail.textContent = short ? "No pair or triple of consecutive members adds up to a selected number." :
        "Every run of two or more members has a sum outside the set.";
    }
    answer.replaceChildren(label, detail);
  }
  for (let i = 1; i <= 16; i++) {
    const button = document.createElement("button");
    button.textContent = String(i);
    button.addEventListener("click", () => {
      if (set.has(i)) set.delete(i);
      else set.add(i);
      update();
    });
    grid.append(button);
  }
  experiment.querySelectorAll("input").forEach(input => input.addEventListener("change", update));
  document.getElementById("clear").addEventListener("click", () => {set.clear(); update();});
  document.getElementById("restart").addEventListener("click", () => {
    set = new Set(initial);
    experiment.querySelector('[value="all"]').checked = true;
    update();
  });
  update();
  experiment.hidden = false;
}
