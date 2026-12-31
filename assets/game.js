// Tarti Mashma picture-riddle game.
// Data is embedded in the page as JSON (#game-data): slug, phrase, difficulty,
// hints, explanation, image. Score + streak + round progress persist in localStorage.
(function () {
  "use strict";
  var dataEl = document.getElementById("game-data");
  var root = document.getElementById("game");
  if (!dataEl || !root) return;
  var RIDDLES = JSON.parse(dataEl.textContent);
  var POINTS = { "קל": 10, "בינוני": 20, "קשה": 30 };
  var HINT_COST = { "קל": 2, "בינוני": 4, "קשה": 6 };
  var LEVELS = ["הכול", "קל", "בינוני", "קשה"];
  var FINAL = { "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ", "ך": "כ" };

  function load(key, fallback) {
    try { var v = localStorage.getItem(key); return v ? JSON.parse(v) : fallback; }
    catch (e) { return fallback; }
  }
  function save(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) {}
  }
  function norm(s) {
    return s.replace(/[םןףץך]/g, function (c) { return FINAL[c]; }).replace(/\s+/g, " ").trim();
  }
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  var state = load("tartey-game", { score: 0, streak: 0, bestStreak: 0, level: "הכול", done: {}, roundScore: 0 });
  var current = null;
  var hintsUsed = 0;
  var locked = false;

  function pool() {
    var p = RIDDLES.filter(function (r) { return state.level === "הכול" || r.difficulty === state.level; });
    if (!p.length) { state.level = "הכול"; p = RIDDLES.slice(); }
    return p;
  }
  function remaining() {
    return pool().filter(function (r) { return !state.done[r.slug]; });
  }

  var levelPicker = RIDDLES.length > 1
    ? '<div class="level-picker" role="group" aria-label="בחירת רמת קושי">' +
        LEVELS.map(function (l) {
          return '<button type="button" class="level-btn" data-level="' + l + '">' + l +
            (POINTS[l] ? ' <span class="pts">' + POINTS[l] + ' נק׳</span>' : '') + '</button>';
        }).join("") +
      '</div>'
    : '';
  root.innerHTML =
    '<div class="game-bar">' + levelPicker +
      '<div class="scoreboard">' +
        '<span class="score-item">⭐ <strong id="g-score">0</strong> נקודות</span>' +
        '<span class="score-item">🔥 רצף <strong id="g-streak">0</strong></span>' +
        '<span class="score-item muted" id="g-progress"></span>' +
      '</div>' +
    '</div>' +
    '<div id="g-stage"></div>';

  var stage = document.getElementById("g-stage");

  function renderBar() {
    document.getElementById("g-score").textContent = state.score;
    document.getElementById("g-streak").textContent = state.streak;
    var p = pool();
    var doneCount = p.length - remaining().length;
    document.getElementById("g-progress").textContent = "פתרת " + doneCount + " מתוך " + p.length + " בסבב";
    root.querySelectorAll(".level-btn").forEach(function (b) {
      b.classList.toggle("active", b.getAttribute("data-level") === state.level);
    });
  }

  root.querySelectorAll(".level-btn").forEach(function (b) {
    b.addEventListener("click", function () {
      state.level = b.getAttribute("data-level");
      save("tartey-game", state);
      renderBar();
      nextRiddle();
    });
  });

  function boxesHtml(phrase) {
    return phrase.split(" ").map(function (word) {
      var cells = word.split("").map(function () {
        return '<input class="letter" type="text" inputmode="text" autocomplete="off" ' +
               'autocapitalize="off" spellcheck="false" maxlength="1" aria-label="אות">';
      }).join("");
      return '<span class="word">' + cells + '</span>';
    }).join('<span class="word-gap" aria-hidden="true"></span>');
  }

  function showRiddle(r) {
    current = r;
    hintsUsed = 0;
    locked = false;
    var shareText = encodeURIComponent(
      "חידת תרתי משמע בציור 🎨 איזה ביטוי מסתתר כאן? נסו לפתור:\n" +
      location.origin + "/tziyur/" + r.slug + "/");
    stage.innerHTML =
      '<article class="card game-card">' +
        '<div class="game-meta"><span class="badge diff">' + r.difficulty + '</span>' +
        '<span class="badge">שווה ' + POINTS[r.difficulty] + ' נקודות</span></div>' +
        '<div class="scene"><img src="' + r.image + '" alt="ציור חידה" loading="lazy"></div>' +
        '<p class="game-question">איזה ביטוי מסתתר בציור?</p>' +
        '<div class="boxes" id="g-boxes" dir="rtl">' + boxesHtml(r.phrase) + '</div>' +
        '<p class="feedback" id="g-feedback" aria-live="polite"></p>' +
        '<div class="hint-area" id="g-hints"></div>' +
        '<div class="actions game-actions">' +
          '<button type="button" id="g-check">בדיקה ✓</button>' +
          '<button type="button" class="btn ghost" id="g-hint">💡 רמז (−' + HINT_COST[r.difficulty] + ' נק׳)</button>' +
          '<button type="button" class="btn ghost" id="g-giveup">מוותר/ת, להראות תשובה</button>' +
          '<a class="btn whatsapp" target="_blank" rel="noopener" href="https://wa.me/?text=' + shareText + '">שיתוף בוואטסאפ</a>' +
        '</div>' +
        '<div class="answer" id="g-answer"></div>' +
      '</article>';
    wireBoxes();
    document.getElementById("g-check").addEventListener("click", check);
    document.getElementById("g-hint").addEventListener("click", showHint);
    document.getElementById("g-giveup").addEventListener("click", giveUp);
    var first = stage.querySelector(".letter");
    if (first && window.matchMedia("(pointer:fine)").matches) first.focus();
  }

  function letters() {
    return Array.prototype.slice.call(stage.querySelectorAll(".letter"));
  }

  function wireBoxes() {
    var inputs = letters();
    inputs.forEach(function (input, i) {
      input.addEventListener("input", function () {
        var v = input.value.replace(/[^א-ת]/g, "");
        if (v.length > 1) { // paste / fast typing: spread across boxes
          var chars = v.split("");
          chars.forEach(function (c, k) { if (inputs[i + k]) inputs[i + k].value = c; });
          var next = inputs[Math.min(i + chars.length, inputs.length - 1)];
          if (next) next.focus();
          return;
        }
        input.value = v;
        input.classList.toggle("filled", !!v);
        if (v && inputs[i + 1]) inputs[i + 1].focus();
      });
      input.addEventListener("keydown", function (e) {
        if (e.key === "Backspace" && !input.value && inputs[i - 1]) {
          e.preventDefault();
          inputs[i - 1].value = "";
          inputs[i - 1].classList.remove("filled");
          inputs[i - 1].focus();
        } else if (e.key === "Enter") {
          e.preventDefault();
          check();
        } else if (e.key === "ArrowLeft" && inputs[i + 1]) {
          inputs[i + 1].focus();
        } else if (e.key === "ArrowRight" && inputs[i - 1]) {
          inputs[i - 1].focus();
        }
      });
    });
  }

  function guess() {
    var words = [];
    stage.querySelectorAll(".word").forEach(function (w) {
      words.push(Array.prototype.map.call(w.querySelectorAll(".letter"), function (i) { return i.value; }).join(""));
    });
    return words.join(" ");
  }

  function feedback(msg, ok) {
    var el = document.getElementById("g-feedback");
    el.textContent = msg;
    el.className = "feedback " + (ok ? "good" : "bad");
  }

  function finish(won, award) {
    locked = true;
    state.done[current.slug] = true;
    if (won) {
      state.score += award;
      state.roundScore += award;
      state.streak += 1;
      state.bestStreak = Math.max(state.bestStreak, state.streak);
    } else {
      state.streak = 0;
    }
    save("tartey-game", state);
    renderBar();
    letters().forEach(function (i) { i.disabled = true; });
    ["g-check", "g-hint", "g-giveup"].forEach(function (id) {
      var b = document.getElementById(id);
      if (b) b.style.display = "none";
    });
    var ans = document.getElementById("g-answer");
    ans.classList.add("open");
    ans.innerHTML =
      (won ? '<div class="celebrate" aria-hidden="true">🎉🎈⭐🎈🎉</div>' : "") +
      "<strong>הביטוי: " + current.phrase + "</strong><p>" + current.explanation + "</p>" +
      '<div class="actions"><button type="button" id="g-next">' +
      (remaining().length ? "לחידה הבאה ←" : "לסיכום הסבב 🏁") + "</button></div>";
    document.getElementById("g-next").addEventListener("click", nextRiddle);
    document.getElementById("g-next").focus();
  }

  function check() {
    if (locked || !current) return;
    var g = guess();
    if (g.replace(/\s/g, "").length < current.phrase.replace(/\s/g, "").length) {
      feedback("עוד לא מילאת את כל האותיות 🙂", false);
      return;
    }
    if (norm(g) === norm(current.phrase)) {
      var award = Math.max(1, POINTS[current.difficulty] - hintsUsed * HINT_COST[current.difficulty]);
      feedback("נכון! +" + award + " נקודות 🎉", true);
      finish(true, award);
    } else {
      feedback("לא בדיוק… נסו שוב, בלי עונש 💪", false);
      var boxes = document.getElementById("g-boxes");
      boxes.classList.remove("shake");
      void boxes.offsetWidth;
      boxes.classList.add("shake");
    }
  }

  function showHint() {
    if (locked || !current) return;
    var area = document.getElementById("g-hints");
    if (hintsUsed >= current.hints.length) {
      feedback("אין עוד רמזים לחידה הזו", false);
      return;
    }
    var div = document.createElement("div");
    div.className = "hint open";
    div.textContent = "💡 " + current.hints[hintsUsed];
    area.appendChild(div);
    hintsUsed += 1;
    if (hintsUsed >= current.hints.length) {
      document.getElementById("g-hint").style.display = "none";
    }
  }

  function giveUp() {
    if (locked || !current) return;
    feedback("לא נורא, בפעם הבאה!", false);
    finish(false, 0);
  }

  function showSummary() {
    var p = pool();
    stage.innerHTML =
      '<article class="card game-card summary">' +
        '<div class="celebrate" aria-hidden="true">🏆🎉🏆</div>' +
        "<h2>סיימת את הסבב!</h2>" +
        "<p>רמה: <strong>" + state.level + "</strong> · חידות בסבב: <strong>" + p.length + "</strong></p>" +
        "<p>נקודות בסבב: <strong>" + state.roundScore + "</strong> · סך הכול: <strong>" + state.score + "</strong></p>" +
        "<p>הרצף הכי ארוך שלך: <strong>" + state.bestStreak + "</strong> 🔥</p>" +
        '<div class="actions"><button type="button" id="g-again">לשחק שוב 🔁</button>' +
        '<a class="btn whatsapp" target="_blank" rel="noopener" href="https://wa.me/?text=' +
        encodeURIComponent("סיימתי סבב חידות תרתי משמע בציורים עם " + state.roundScore + " נקודות! נסו גם: " + location.origin + "/") +
        '">שיתוף התוצאה בוואטסאפ</a></div>' +
      "</article>";
    document.getElementById("g-again").addEventListener("click", function () {
      p.forEach(function (r) { delete state.done[r.slug]; });
      state.roundScore = 0;
      save("tartey-game", state);
      renderBar();
      nextRiddle();
    });
  }

  function nextRiddle() {
    var startSlug = root.getAttribute("data-start");
    if (startSlug) {
      root.removeAttribute("data-start");
      var first = RIDDLES.filter(function (r) { return r.slug === startSlug; })[0];
      if (first) { showRiddle(first); return; }
    }
    var left = remaining();
    if (!left.length) { showSummary(); return; }
    showRiddle(shuffle(left)[0]);
  }

  renderBar();
  nextRiddle();
})();
