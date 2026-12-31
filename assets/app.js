// Tarti Mashma — small client helpers: daily riddle, random, search/filter, hints/answer.
(function () {
  "use strict";

  // Progressive hints + answer reveal on riddle pages.
  document.querySelectorAll("[data-reveal]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var target = document.getElementById(btn.getAttribute("data-reveal"));
      if (target) { target.classList.add("open"); btn.style.display = "none"; }
    });
  });

  // Daily riddle on the home page: same riddle for everyone on a given
  // Israel-calendar day, rotating through the collection.
  var dailyBox = document.getElementById("daily-riddle");
  if (dailyBox) {
    fetch("/data.json").then(function (r) { return r.json(); }).then(function (riddles) {
      if (!riddles.length) return;
      var today = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Jerusalem" }).format(new Date());
      var dayNum = Math.floor(Date.parse(today + "T00:00:00Z") / 86400000);
      var pick = riddles[((dayNum % riddles.length) + riddles.length) % riddles.length];
      dailyBox.innerHTML =
        '<span class="badge">החידה היומית</span>' +
        '<h2><a href="/hidot/' + pick.slug + '/">' + pick.title + "</a></h2>" +
        '<p class="riddle-text">' + pick.riddle + "</p>" +
        '<a class="btn" href="/hidot/' + pick.slug + '/">לרמזים ולתשובה</a>';
    }).catch(function () { dailyBox.style.display = "none"; });
  }

  // Random riddle button.
  var randomBtn = document.getElementById("random-riddle");
  if (randomBtn) {
    randomBtn.addEventListener("click", function () {
      fetch("/data.json").then(function (r) { return r.json(); }).then(function (riddles) {
        if (!riddles.length) return;
        var pick = riddles[Math.floor(Math.random() * riddles.length)];
        window.location.href = "/hidot/" + pick.slug + "/";
      });
    });
  }

  // Search + category/difficulty filter over the riddle grid.
  var search = document.getElementById("search");
  var catSel = document.getElementById("filter-category");
  var diffSel = document.getElementById("filter-difficulty");
  var cards = Array.prototype.slice.call(document.querySelectorAll("[data-card]"));
  function applyFilter() {
    var q = search ? search.value.trim() : "";
    var cat = catSel ? catSel.value : "";
    var diff = diffSel ? diffSel.value : "";
    var visible = 0;
    cards.forEach(function (card) {
      var ok = (!q || card.getAttribute("data-text").indexOf(q) !== -1) &&
               (!cat || card.getAttribute("data-category") === cat) &&
               (!diff || card.getAttribute("data-difficulty") === diff);
      card.style.display = ok ? "" : "none";
      if (ok) visible++;
    });
    var empty = document.getElementById("no-results");
    if (empty) empty.style.display = visible ? "none" : "block";
  }
  [search, catSel, diffSel].forEach(function (el) {
    if (el) el.addEventListener("input", applyFilter);
  });
})();
