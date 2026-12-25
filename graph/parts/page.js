(function () {
"use strict";
var DATA = JSON.parse(document.getElementById("data").textContent);
var NODES = DATA.nodes, LINKS = DATA.links, POS = DATA.positions, BY = {}, IN = {}, OUT = {};
NODES.forEach(function (n) { BY[n.id] = n; IN[n.id] = []; OUT[n.id] = []; });
LINKS.forEach(function (l) { OUT[l.from].push(l); IN[l.to].push(l); });
var $ = function (id) { return document.getElementById(id); };
var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
var fold = function (s) { return s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); };

/* ---- kinds, and the mark for each ---- */
var KINDS = [
  ["question", "Question", "Questions", "ink", "Something we want to know."],
  ["idea", "Idea", "Ideas", "cyan", "A possible explanation."],
  ["finding", "Finding", "Findings", "yellow", "Something that was measured or seen. A full diamond is well supported, a half one is fair, an empty one is weak, and one with a cross is withdrawn."],
  ["test", "Test of ours", "Tests of ours", "cyan", "Something we tried, with the number of tries."],
  ["maker", "Text maker or cipher", "Text makers and ciphers", "magenta", "A program or method that makes fake text."],
  ["source", "Source", "Sources", "ink", "A paper, blog, forum post or page by someone else."],
  ["page", "Page or drawing", "Pages and drawings", "cyan", "A page of the book, or a group of pages. f35v means leaf 35, back. The letter r means front."],
  ["book", "Look-alike book", "Look-alike books", "magenta", "Another old book or picture that looks a bit like it."],
  ["dataset", "Data", "Data", "ink", "Texts, counts or photos that can be measured."],
  ["task", "Open task", "Open tasks", "yellow", "Something still to be done."]
];
var KIND = {}; KINDS.forEach(function (k) { KIND[k[0]] = { one: k[1], many: k[2], colour: k[3], means: k[4] }; });
var DIAMOND = "M12 1.8 22.2 12 12 22.2 1.8 12Z";
var SHAPE = {
  question: [["o", "M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20Z"], ["o", "M9 9.2a3 3 0 1 1 4.3 2.7c-.9.5-1.3 1-1.3 2.1M12 17.4v.1"]],
  idea: [["f", "M7 3h10l5 9-5 9H7l-5-9Z"]],
  test: [["o", "M12 3 22 21H2Z"], ["o", "M12 10v5M12 18v.1"]],
  maker: [["f", "M4 4h16v16H4Z"]],
  source: [["o", "M5 2h9l5 5v15H5Z"], ["o", "M9 12h6M9 16h6"]],
  page: [["o", "M4 20C3 9 9 3 21 3c0 12-6 18-17 17Z"], ["o", "M4 20 14 10"]],
  book: [["o", "M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1c3-2 7-2 10-1V5c-3-1-7-1-10 1Z"], ["o", "M12 6v14"]],
  dataset: [["o", "M4 6c0-2.500 16-2.500 16 0v12c0 2.500-16 2.500-16 0Z"], ["o", "M4 6c0 2.500 16 2.500 16 0M4 12c0 2.500 16 2.500 16 0"]],
  task: [["o dash", "M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20Z"], ["o", "M12 8v8M8 12h8"]],
  "finding:well supported": [["f", DIAMOND]],
  "finding:fair": [["o", DIAMOND], ["f", "M12 1.8V22.2L1.8 12Z"]],
  "finding:weak": [["o", DIAMOND]],
  "finding:withdrawn": [["o dash", DIAMOND], ["o", "M9 9l6 6M15 9l-6 6"]]
};
function shapeOf(n) { return SHAPE[n.kind === "finding" ? "finding:" + n.sure : n.kind]; }
function markSvg(shape, colour) {
  return '<svg class="mark c-' + colour + '" viewBox="0 0 24 24" aria-hidden="true">' + shape.map(function (p) { return '<path class="' + p[0] + '" d="' + p[1] + '"/>'; }).join("") + "</svg>";
}
function mark(n) { return markSvg(shapeOf(n), KIND[n.kind].colour); }
function icon(name) { return '<span class="sg-icon" aria-hidden="true">' + ICONS[name] + "</span>"; }
function bad(n) { return n.status === "failed" || n.status === "withdrawn"; }
function badWord(n) { return n.status === "withdrawn" ? "Withdrawn" : n.kind === "idea" ? "Failed or not accepted" : "Did not pass"; }

/* ---- link words: [when this thing points out, when something points at it, line style] ---- */
var TYPES = {
  "supports": ["Supports", "What counts for it", "for"],
  "argues against": ["Argues against", "What counts against it", "against"],
  "corrects": ["Corrects", "Corrected by", "corrects"],
  "repeats": ["Repeats or agrees with", "Repeated or agreed by", ""],
  "tests": ["Tests or tries out", "Tested or tried out by", ""],
  "found by": ["Where it comes from", "What came from it", ""],
  "explains": ["Helps with", "What helps with it", ""],
  "looks like": ["Looks a bit like", "Looks a bit like it", ""],
  "uses": ["Uses", "Used by", ""],
  "still open": ["Still open for", "Work still open", ""]
};
var ORDER = Object.keys(TYPES);
var SURE = ["well supported", "fair", "weak", "withdrawn"];
var SUREWORD = { "well supported": "Well supported", "fair": "Fair", "weak": "Weak", "withdrawn": "Withdrawn" };

/* ---- state ---- */
var state = { q: "", kinds: new Set(), sure: new Set(), hideBad: false, open: new Set(), all: false };
var folded = new Set(), view = "start", current = "q-main", wholePick = null, scrolls = {}, lastHash = null;
var TEXT = {};
NODES.forEach(function (n) { TEXT[n.id] = fold([n.name, n.text, n.number, n.sure, n.stance, n.answer, n.result, n.date, n.read, n.source_type, n.short_for, n.short_against, n.terms, KIND[n.kind].one, bad(n) ? badWord(n) : "", n.unsettled ? "unsettled" : "", n.untested ? "untested" : ""].filter(Boolean).join(" ")); });
function shows(n, skipSearch) {
  if (state.hideBad && bad(n)) return false;
  if (state.kinds.size && !state.kinds.has(n.kind)) return false;
  if (state.sure.size && !(n.kind === "finding" && state.sure.has(n.sure))) return false;
  if (skipSearch || !state.q) return true;
  return fold(state.q).split(/\s+/).filter(Boolean).every(function (w) { return TEXT[n.id].indexOf(w) >= 0; });
}

/* ---- pieces ---- */
function labels(n) {
  var o = [];
  if (n.kind === "finding" && n.sure !== "withdrawn") o.push('<span class="sg-label' + (n.sure === "weak" ? " later" : "") + '">' + SUREWORD[n.sure] + "</span>");
  if (bad(n)) o.push('<span class="sg-label magenta later">' + badWord(n) + "</span>");
  if (n.unsettled) o.push('<span class="sg-label yellow later">Unsettled</span>');
  if (n.untested) o.push('<span class="sg-label yellow later">Untested idea</span>');
  if (n.held_back) o.push('<span class="sg-label later">Held back: we name the drawing only</span>');
  return o.join("");
}
function facts(n) {
  var f = [];
  var add = function (k, v) { if (v) f.push([k, esc(v)]); };
  add("Where it stands", n.stance); add("Answer so far", n.answer); add("What came out", n.result); add("Number", n.number);
  if (n.kind === "finding") {
    add("How sure", SUREWORD[n.sure] + (n.unsettled ? ", and unsettled" : ""));
    add("Found by", { "us": "Us", "others": "Others", "us and others": "Us and others", "our reading of others": "Our reading of what others wrote" }[n.found_by]);
    add("Checked by a person?", n.person_checked === "no" ? "No. AI did this work." : n.found_by === "us and others" ? "Not our part of it. AI did that. We did not check the rest." : "We do not know. We only report what was written.");
  }
  if (n.kind === "test") {
    add("Tries", n.tries_note || (n.tries + " of the " + DATA.tries_total + " rows in our list of tries (" + ranges(n.rows) + ")"));
    add("Checked by a person?", "No. AI did this work.");
  }
  add("What counts for it", n.short_for); add("What counts against it", n.short_against);
  add("Kind of source", n.source_type); add("Date", n.date); add("How much of it was read", n.read); add("Terms of use", n.terms);
  f.push(["Written down in", n.where.map(function (w) { var u = DATA.about.documents[w]; return u ? '<a href="' + u + '">' + esc(w) + "</a>" : esc(w) + " (not in this repository)"; }).join(", ")]);
  return "<dl class=\"facts\">" + f.map(function (x) { return "<dt>" + x[0] + "</dt><dd>" + x[1] + "</dd>"; }).join("") + "</dl>";
}
function ranges(rows) {
  var o = [], s = null, p = null;
  rows.concat([null]).forEach(function (r) { if (s !== null && r !== p + 1) { o.push(s === p ? "row " + s : "rows " + s + " to " + p); s = null; } if (s === null) s = r; p = r; });
  return o.join(", ");
}
function groupsOf(n) {
  var g = [];
  ORDER.forEach(function (t) {
    [[IN[n.id], "from", 1], [OUT[n.id], "to", 0]].forEach(function (s) {
      var L = s[0].filter(function (l) { return l.type === t; });
      if (L.length) g.push({ title: TYPES[t][s[2]], cls: TYPES[t][2], incoming: s[2], type: t, items: L.map(function (l) { return { n: BY[l[s[1]]], why: l.why }; }) });
    });
  });
  return g;
}
function card(n, extra) {
  return '<button type="button" class="sg-card" data-go="' + n.id + '"' + (view === "item" && current === n.id ? ' aria-current="true"' : "") + '><span class="title">' + mark(n) + "<span>" + '<span class="sg-vh">' + KIND[n.kind].one + ": </span>" + esc(n.name) + "</span></span>" + (extra || "") + "</button>";
}

/* ---- start ---- */
function counted(id, type) { return IN[id].filter(function (l) { return l.type === type && BY[l.from].kind === "finding" && !bad(BY[l.from]); }).length; }
function blocks(cls, k) { var s = ""; for (var i = 0; i < k; i++) s += "<i></i>"; return '<span class="blocks ' + cls + '" aria-hidden="true">' + s + "</span>"; }
function drawStart() {
  var ideas = NODES.filter(function (n) { return n.overview && !(state.hideBad && bad(n)); }).sort(function (a, b) { return a.overview - b.overview; });
  var h = '<div class="wrap start"><h1 tabindex="-1">What do we know about the Voynich manuscript?</h1>' +
    '<p class="lede">It is a book from the early 1400s in a script nobody can read. This map shows the questions, the ideas, and what counts for and against each one.</p>' +
    '<div class="sg-note"><b>Please note</b><ul>' + DATA.about.plain.map(function (p) { return "<li>" + esc(p) + "</li>"; }).join("") + "</ul></div>" +
    '<button type="button" class="mainq" data-go="q-main"><b>' + mark(BY["q-main"]) + "<span>" + esc(BY["q-main"].name) + "</span></b><span>" + esc(BY["q-main"].answer) + "</span></button>" +
    '<ul class="ideas" aria-label="Ideas">' + ideas.map(function (n) {
      var a = counted(n.id, "supports"), b = counted(n.id, "argues against");
      return "<li>" + card(n, '<span class="meta">' + labels(n) + "<span>" + esc(n.stance) + "</span></span>" +
        '<span class="fa"><b class="for">For: ' + a + "</b>" + blocks("for", a) + '<span class="words">' + esc(n.short_for) + "</span>" +
        '<b class="against">Against: ' + b + "</b>" + blocks("against", b) + '<span class="words">' + esc(n.short_against) + "</span></span>") + "</li>";
    }).join("") + "</ul>" +
    '<p class="dim small">The squares and rings count findings on this map, without the withdrawn ones. They do not show how strong each finding is, so more of them does not mean an idea is right.</p>' +
    "<h2>Smaller questions</h2><div class=\"sg-list\">" + NODES.filter(function (n) { return n.kind === "question" && n.id !== "q-main"; }).map(function (n) { return card(n, '<span class="snip">' + esc(n.answer) + "</span>"); }).join("") + "</div>" +
    "<h2>What the shapes mean</h2><ul class=\"key\">" + KINDS.map(function (k) { return "<li>" + markSvg(SHAPE[k[0] === "finding" ? "finding:well supported" : k[0]], k[3]) + "<span><b>" + k[1] + ".</b> " + k[4] + "</span></li>"; }).join("") + "</ul>" +
    "<h2>What the lines mean</h2><ul class=\"key\"><li><span class=\"line for\"></span><span><b>Thick, unbroken.</b> Counts for it.</span></li><li><span class=\"line against\"></span><span><b>Dashed.</b> Counts against it.</span></li><li><span class=\"line corrects\"></span><span><b>Double.</b> Corrects an older claim.</span></li><li><span class=\"line\"></span><span><b>Thin.</b> Any other link. The words beside it say which.</span></li></ul>" +
    "<h2>How sure we are</h2><ul><li><b>Well supported:</b> seen in more than one check, or by more than one group.</li><li><b>Fair:</b> one decent measurement, or one source.</li><li><b>Weak:</b> a hint, a rough check, or a source we hardly read.</li><li><b>Withdrawn:</b> we or its author no longer stand by it. It stays on the map.</li></ul>" +
    "<h2>Words used here</h2><ul><li><b>Sign:</b> one written shape. The signs are typed with ordinary letters, such as y and q. The letters are labels, not sounds.</li><li><b>The tie:</b> the last sign of a word tells you something about the first sign of the next word. Its size is given in bits. More bits means a stronger tie.</li><li><b>Style A and style B:</b> two ways of writing in the book, named Currier A and Currier B after the man who saw them.</li><li><b>Text maker:</b> a program or method that makes fake text, to see what it can copy.</li><li><b>Unsure space:</b> a gap where the person typing the text was not sure there is a space.</li><li><b>Held back:</b> pages we keep shut for one last test.</li></ul></div>";
  $("v-start").innerHTML = h;
}

/* ---- one item ---- */
function drawItem() {
  var n = BY[current], hidden = 0;
  var gs = groupsOf(n).map(function (g) {
    var items = g.items.filter(function (x) { var ok = !(state.hideBad && bad(x.n)); if (!ok) hidden++; return ok; });
    return Object.assign({}, g, { items: items });
  }).filter(function (g) { return g.items.length; });
  var left = [], right = [], lh = 0, rh = 0;
  gs.forEach(function (g) {
    var size = 1 + Math.min(g.items.length, state.open.has(g.title) ? 999 : 5);
    if (g.cls === "for" && g.incoming) { left.push(g); lh += size; }
    else if (g.cls === "against" && g.incoming) { right.push(g); rh += size; }
    else if (lh <= rh) { left.push(g); lh += size; } else { right.push(g); rh += size; }
  });
  function draw(g) {
    var open = state.open.has(g.title), show = open ? g.items : g.items.slice(0, 5);
    return '<section class="lg ' + g.cls + '"><h2>' + esc(g.title) + ' <span class="dim">' + g.items.length + '</span></h2><div class="sg-list">' +
      show.map(function (x) { return card(x.n, '<span class="why">' + esc(x.why) + "</span>" + (labels(x.n) ? '<span class="meta">' + labels(x.n) + "</span>" : "")); }).join("") + "</div>" +
      (g.items.length > 5 ? '<button type="button" class="sg-btn" data-more="' + esc(g.title) + '" aria-expanded="' + open + '">' + (open ? "Show fewer" : "Show all " + g.items.length) + "</button>" : "") + "</section>";
  }
  $("v-item").innerHTML = '<div class="sg-topbar"><button type="button" class="sg-btn icon" id="goback" aria-label="Back" title="Back">' + icon("back") + '</button><span class="title">' + KIND[n.kind].one + "</span></div>" +
    '<div class="wrap"><div class="sg-switch mapswitch" role="group" aria-label="How much of the map"><button type="button" aria-pressed="true">Near this</button><button type="button" data-hash="#/whole" aria-pressed="false">Whole map</button></div>' +
    '<div class="item"><div class="hub' + (bad(n) ? " bad" : "") + '"><h1 tabindex="-1">' + mark(n) + "<span>" + esc(n.name) + "</span></h1>" +
    (labels(n) ? '<div class="labels">' + labels(n) + "</div>" : "") + '<p class="claim">' + esc(n.text) + "</p>" + facts(n) +
    (n.url ? '<a class="sg-btn second" href="' + esc(n.url) + '" rel="noopener noreferrer" target="_blank">' + icon("open_outside") + "<span>" + (n.kind === "source" ? "Open the source" : "Open its web page") + '<span class="sg-vh"> (opens a new tab)</span></span></a>' : "") + "</div>" +
    '<div class="links"><div class="side left">' + left.map(draw).join("") + '</div><div class="side right">' + right.map(draw).join("") + "</div></div>" +
    (hidden ? '<p class="dim">' + hidden + " failed or withdrawn " + (hidden === 1 ? "thing is" : "things are") + " hidden by your filter.</p>" : "") + "</div></div>";
}

/* ---- list ---- */
function longText(n) {
  return '<article class="sg-card" data-id="' + n.id + '"><h3 class="title">' + mark(n) + "<span>" + esc(n.name) + '</span></h3><span class="meta">' + labels(n) + '</span><p class="claim small">' + esc(n.text) + "</p>" + facts(n) +
    (n.url ? '<p><a href="' + esc(n.url) + '" rel="noopener noreferrer" target="_blank">' + esc(n.url) + "</a></p>" : "") +
    groupsOf(n).map(function (g) { return "<h4>" + esc(g.title) + "</h4><ul>" + g.items.map(function (x) { return '<li><a href="#/item/' + x.n.id + '">' + esc(x.n.name) + "</a>" + (bad(x.n) ? " (" + badWord(x.n).toLowerCase() + ")" : "") + ". " + esc(x.why) + "</li>"; }).join("") + "</ul>"; }).join("") + "</article>";
}
function snippet(n) { return n.kind === "source" ? n.text + " " + n.source_type.charAt(0).toUpperCase() + n.source_type.slice(1) + ", " + (n.date === "not noted" ? "date not noted" : n.date) + "." : n.text; }
function drawList() {
  var hits = NODES.filter(function (n) { return shows(n); }), h = "";
  KINDS.forEach(function (k) {
    var L = hits.filter(function (n) { return n.kind === k[0]; });
    if (!L.length) return;
    var shut = folded.has(k[0]) && !state.q;
    h += '<button type="button" class="sg-group" data-fold="' + k[0] + '" aria-expanded="' + !shut + '">' + markSvg(SHAPE[k[0] === "finding" ? "finding:well supported" : k[0]], k[3]) + k[2] + '<span class="n">' + L.length + "</span></button>";
    if (!shut) h += '<div class="sg-list">' + L.map(function (n) { return state.all ? longText(n) : card(n, '<span class="snip">' + esc(snippet(n)) + "</span>" + (labels(n) ? '<span class="meta">' + labels(n) + "</span>" : "")); }).join("") + "</div>";
  });
  if (!hits.length) h = '<div class="sg-empty">' + icon("search") + "Nothing matches your search and filters.<br><button type=\"button\" class=\"sg-btn\" data-clear>Clear search and filters</button></div>";
  $("list").innerHTML = h;
  $("showing").textContent = "Showing " + hits.length + " of " + NODES.length;
  var chips = "";
  state.kinds.forEach(function (k) { chips += chip("kind:" + k, KIND[k].many); });
  state.sure.forEach(function (s) { chips += chip("sure:" + s, SUREWORD[s]); });
  if (state.hideBad) chips += chip("bad", "Failed and withdrawn hidden");
  $("chosen").innerHTML = chips;
  var on = state.kinds.size + state.sure.size + (state.hideBad ? 1 : 0);
  $("openfilters").querySelector("span:last-child").textContent = on ? "Filters " + on : "Filters";
  var done = document.querySelector("[data-closefilters]"); if (done) done.textContent = "Show " + hits.length + " items";
}
function chip(key, word) { return '<button type="button" class="sg-chip" aria-pressed="true" data-off="' + key + '" aria-label="Remove filter: ' + word + '">' + word + "</button>"; }
function drawFilters() {
  var tick = function (name, val, on, html, k) { return '<label class="tick"><input type="checkbox" name="' + name + '" value="' + val + '"' + (on ? " checked" : "") + ">" + html + '<span class="n">' + k + "</span></label>"; };
  $("filters").innerHTML = '<div class="fhead"><h2>Filters</h2><button type="button" class="sg-btn" data-clear>Clear all</button></div>' +
    "<h3>Failed and withdrawn</h3>" + tick("bad", "1", !state.hideBad, "<span>Show failed and withdrawn things</span>", NODES.filter(bad).length) +
    "<h3>Kind of thing</h3>" + KINDS.map(function (k) { return tick("kind", k[0], state.kinds.has(k[0]), markSvg(SHAPE[k[0] === "finding" ? "finding:well supported" : k[0]], k[3]) + "<span>" + k[2] + "</span>", NODES.filter(function (n) { return n.kind === k[0]; }).length); }).join("") +
    "<h3>How sure (findings only)</h3>" + SURE.map(function (s) { return tick("sure", s, state.sure.has(s), markSvg(SHAPE["finding:" + s], "yellow") + "<span>" + SUREWORD[s] + "</span>", NODES.filter(function (n) { return n.sure === s; }).length); }).join("") +
    '<div class="sg-actions"><button type="button" class="sg-btn main" data-closefilters>Show items</button></div>';
}
var phone = window.matchMedia("(max-width: 899px)");
function filtersOpen(open) {
  $("filters").hidden = !open; $("shade").hidden = !open || !phone.matches;
  $("openfilters").setAttribute("aria-expanded", open);
  if (phone.matches) { $("filters").setAttribute("role", "dialog"); $("filters").setAttribute("aria-modal", "true"); } else { $("filters").removeAttribute("role"); $("filters").removeAttribute("aria-modal"); }
  if (open) { drawFilters(); drawList(); $("filters").querySelector("input").focus(); } else $("openfilters").focus();
}
function changed() { drawList(); drawStart(); if (view === "item") drawItem(); if (view === "whole") { if (wholePick && !shows(BY[wholePick])) pick(null); paint(); } }
function clearAll() { state.q = ""; state.kinds.clear(); state.sure.clear(); state.hideBad = false; $("search").value = ""; if (!$("filters").hidden) drawFilters(); changed(); }

/* ---- whole map ---- */
var cv, cx, W = 0, H = 0, T = { x: 0, y: 0, k: 1, s: 1 }, fitK = 1, pointers = new Map(), moved = 0, pinch = null;
var PATHS = {}; Object.keys(SHAPE).forEach(function (k) { PATHS[k] = SHAPE[k].map(function (p) { return [p[0], new Path2D(p[1])]; }); });
var SIZE = { question: 1.5, idea: 1.35, finding: 0.85, test: 1, maker: 0.85, source: 0.75, page: 0.8, book: 0.85, dataset: 0.8, task: 0.95 };
function drawWhole() {
  $("v-whole").innerHTML = '<div class="wrap"><h1 class="sg-vh" tabindex="-1">Whole map</h1><div class="sg-switch mapswitch" role="group" aria-label="How much of the map"><button type="button" data-hash="#/item/' + current + '" aria-pressed="false">Near this</button><button type="button" aria-pressed="true">Whole map</button></div>' +
    '<p class="small" id="maphelp">Drag to move. Pinch, scroll or use the buttons to zoom. Press a shape to see what it is. With a keyboard: arrow keys move, plus and minus zoom, 0 shows it all. The list holds the same things in words.</p>' +
    '<div class="stage"><canvas id="cv" tabindex="0" role="img" aria-label="Map of everything and how it links. The list holds the same things in words." aria-describedby="maphelp"></canvas>' +
    '<div class="zoom"><button type="button" class="sg-btn icon" data-zoom="1.5" aria-label="Zoom in" title="Zoom in">' + icon("add") + '</button><button type="button" class="sg-btn icon" data-zoom="0.667" aria-label="Zoom out" title="Zoom out">' + icon("line") + '</button></div><div class="picked" id="picked" role="status" hidden></div></div></div>';
  cv = $("cv"); cx = cv.getContext("2d");
  cv.addEventListener("pointerdown", function (e) { cv.setPointerCapture(e.pointerId); pointers.set(e.pointerId, [e.offsetX, e.offsetY]); if (pointers.size === 1) moved = 0; pinch = null; });
  cv.addEventListener("pointermove", function (e) {
    var p = pointers.get(e.pointerId); if (!p) return;
    var q = [e.offsetX, e.offsetY];
    if (pointers.size === 1) { T.x += q[0] - p[0]; T.y += q[1] - p[1]; moved += Math.abs(q[0] - p[0]) + Math.abs(q[1] - p[1]); }
    pointers.set(e.pointerId, q);
    if (pointers.size === 2) {
      var a = Array.from(pointers.values()), d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]), m = [(a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2];
      if (pinch) { T.x += m[0] - pinch.m[0]; T.y += m[1] - pinch.m[1]; zoomAt(d / pinch.d, m[0], m[1]); }
      pinch = { d: d, m: m }; moved = 99;
    }
    paint();
  });
  var up = function (e) { var was = pointers.delete(e.pointerId); pinch = null; if (was && e.type === "pointerup" && moved < 8 && !pointers.size) tapAt(e.offsetX, e.offsetY); };
  cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
  cv.addEventListener("wheel", function (e) { e.preventDefault(); zoomAt(Math.exp(-e.deltaY * 0.0015), e.offsetX, e.offsetY); paint(); }, { passive: false });
  cv.addEventListener("keydown", function (e) {
    var s = 60, k = e.key;
    if (k === "ArrowLeft") T.x += s; else if (k === "ArrowRight") T.x -= s; else if (k === "ArrowUp") T.y += s; else if (k === "ArrowDown") T.y -= s;
    else if (k === "+" || k === "=") zoomAt(1.3, W / 2, H / 2); else if (k === "-") zoomAt(1 / 1.3, W / 2, H / 2); else if (k === "0") fit(); else return;
    e.preventDefault(); paint();
  });
  new ResizeObserver(function () { if (view === "whole" && cv.isConnected) { var first = !W; size(); if (first) fit(); paint(); } }).observe(cv);
  W = 0; size(); fit(); pick(wholePick); paint();
}
function size() { var r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1; W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; }
function fit() {
  var xs = NODES.map(function (n) { return POS[n.id][0]; }), ys = NODES.map(function (n) { return POS[n.id][1]; });
  var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys);
  fitK = (W - 40) / (x1 - x0); T.s = (H - 40) / (y1 - y0) / fitK;
  if (T.s < 0.6) { fitK *= T.s / 0.6; T.s = 0.6; }
  T.s = Math.min(T.s, 1.8); T.k = fitK; T.x = W / 2 - fitK * (x0 + x1) / 2; T.y = H / 2 - fitK * T.s * (y0 + y1) / 2;
}
function zoomAt(f, x, y) { var k = Math.max(fitK * 0.8, Math.min(fitK * 14, T.k * f)); f = k / T.k; T.x = x - (x - T.x) * f; T.y = y - (y - T.y) * f; T.k = k; }
function at(id) { return [T.x + T.k * POS[id][0], T.y + T.k * T.s * POS[id][1]]; }
function radius(n) { return SIZE[n.kind] * Math.max(5, Math.min(13, 6 * Math.sqrt(T.k / 0.5))); }
function tapAt(x, y) {
  var best = null, bd = 26;
  NODES.forEach(function (n) { if (!shows(n)) return; var p = at(n.id), d = Math.hypot(p[0] - x, p[1] - y) - radius(n) * 0.6; if (d < bd) { bd = d; best = n.id; } });
  pick(best); paint();
}
function pick(id) {
  wholePick = id; var b = $("picked"); if (!b) return; b.hidden = !id; if (!id) { b.innerHTML = ""; return; }
  var n = BY[id];
  b.innerHTML = "<p>" + mark(n) + " <b>" + esc(n.name) + '</b><br><span class="small dim">' + KIND[n.kind].one + (bad(n) ? ". " + badWord(n) : n.sure ? ". " + SUREWORD[n.sure] : "") + '</span></p><button type="button" class="sg-btn main" data-go="' + id + '">Open</button>';
}
function paint() {
  if (!cv) return;
  var st = getComputedStyle(document.documentElement), c = function (v) { return st.getPropertyValue("--" + v).trim(); };
  var col = { cyan: c("cyan"), yellow: c("yellow"), magenta: c("magenta"), ink: c("ink") }, night = c("night"), dim = c("dim");
  var d = window.devicePixelRatio || 1, near = new Set();
  if (wholePick) { near.add(wholePick); IN[wholePick].forEach(function (l) { near.add(l.from); }); OUT[wholePick].forEach(function (l) { near.add(l.to); }); }
  var vis = {}; NODES.forEach(function (n) { vis[n.id] = shows(n); });
  cx.setTransform(d, 0, 0, d, 0, 0); cx.clearRect(0, 0, W, H);
  LINKS.forEach(function (l) {
    if (!vis[l.from] || !vis[l.to]) return;
    var hot = wholePick && (l.from === wholePick || l.to === wholePick), a = at(l.from), b = at(l.to), s = TYPES[l.type][2];
    cx.globalAlpha = hot ? 1 : wholePick ? 0.08 : 0.28;
    cx.strokeStyle = s === "for" ? col.cyan : s === "against" ? col.magenta : s === "corrects" ? col.yellow : dim;
    cx.lineWidth = hot ? 2.5 : 1; cx.setLineDash(s === "against" ? [6, 4] : []);
    cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]); cx.stroke();
  });
  cx.setLineDash([]);
  NODES.forEach(function (n) {
    if (!vis[n.id]) return;
    var p = at(n.id), r = radius(n); if (p[0] < -20 || p[1] < -20 || p[0] > W + 20 || p[1] > H + 20) return;
    cx.save(); cx.globalAlpha = wholePick && !near.has(n.id) ? 0.3 : 1; cx.translate(p[0] - r, p[1] - r); cx.scale(r / 12, r / 12);
    var key = n.kind === "finding" ? "finding:" + n.sure : n.kind, P = PATHS[key];
    cx.fillStyle = night; cx.fill(P[0][1]);
    cx.strokeStyle = cx.fillStyle = col[KIND[n.kind].colour]; cx.lineWidth = 2.4; cx.lineJoin = "round";
    P.forEach(function (q) { cx.setLineDash(q[0].indexOf("dash") >= 0 ? [3.4, 3.2] : []); if (q[0] === "f") cx.fill(q[1]); cx.stroke(q[1]); });
    if (n.status === "failed") { cx.setLineDash([]); cx.strokeStyle = n.kind === "test" ? col.magenta : night; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(7, 7); cx.lineTo(17, 17); cx.moveTo(17, 7); cx.lineTo(7, 17); cx.stroke(); }
    if (n.id === wholePick) { cx.setLineDash([]); cx.strokeStyle = col.cyan; cx.lineWidth = 2; cx.strokeRect(-4, -4, 32, 32); }
    cx.restore();
  });
  /* names: the big ones always, the rest as you zoom in; none may cover another */
  var boxes = [], zoom = T.k / fitK;
  var rank = function (n) { return n.id === wholePick ? 0 : near.has(n.id) ? 1 : n.id === "q-main" ? 2 : n.overview ? 3 : n.kind === "question" ? 4 : n.kind === "idea" ? 5 : 6; };
  cx.font = "700 13px " + st.getPropertyValue("--sg-font"); cx.textBaseline = "middle";
  NODES.filter(function (n) { return vis[n.id] && (rank(n) < 5 || zoom > 2.2 || (n.kind === "idea" && zoom > 1.5)) && (!wholePick || near.has(n.id) || zoom > 2.2); }).sort(function (a, b) { return rank(a) - rank(b); }).forEach(function (n) {
    var p = at(n.id), r = radius(n), t = n.name.length > 34 ? n.name.slice(0, 32).replace(/\s\S*$/, "") + "..." : n.name, w = cx.measureText(t).width;
    if (p[0] < 0 || p[1] < 0 || p[0] > W || p[1] > H) return;
    var x = p[0] + r + 5; if (x + w > W - 4) x = p[0] - r - 5 - w; if (x < 2) x = Math.max(2, Math.min(W - w - 4, p[0] - w / 2));
    var y = p[1]; if (x < p[0] && x + w > p[0]) y += r + 10;
    var b = [x - 3, y - 9, x + w + 3, y + 9];
    if (boxes.some(function (q) { return b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1]; })) return;
    boxes.push(b); cx.globalAlpha = 0.82; cx.fillStyle = night; cx.fillRect(b[0], b[1], w + 6, 18); cx.globalAlpha = 1; cx.fillStyle = col.ink; cx.fillText(t, x, y);
  });
  cx.globalAlpha = 1;
}

/* ---- settings ---- */
var LOOK = { theme: "device", size: "1", space: "normal", letter: "normal", font: "atkinson" };
try { Object.assign(LOOK, JSON.parse(localStorage.getItem("voynich-map-look") || "{}")); } catch (e) { /* no storage: the choices last until the page is shut */ }
var CHOICES = [
  ["theme", "Colours", [["device", "Follow the device"], ["midnight", "Midnight (dark)"], ["video-light", "Video Light"], ["paper-light", "Paper Light"], ["hc-dark", "High contrast, dark"], ["hc-light", "High contrast, light"]]],
  ["font", "Typeface", [["atkinson", "Atkinson Hyperlegible"], ["system", "The device's own"]]],
  ["size", "Text size", [["0", "Small"], ["1", "Medium"], ["2", "Large"], ["3", "Larger"]]],
  ["space", "Space between lines", [["normal", "Normal"], ["roomy", "Roomy"]]],
  ["letter", "Space between letters", [["normal", "Normal"], ["wide", "Wide"], ["wider", "Wider"]]]
];
var darkMode = window.matchMedia("(prefers-color-scheme: dark)");
function applyLook() {
  var r = document.documentElement;
  r.dataset.theme = LOOK.theme === "device" ? (darkMode.matches ? "midnight" : "video-light") : LOOK.theme;
  r.dataset.size = LOOK.size; r.dataset.font = LOOK.font;
  ["space", "letter"].forEach(function (k) { if (LOOK[k] === "normal") delete r.dataset[k]; else r.dataset[k] = LOOK[k]; });
  if (view === "whole") paint();
}
function drawSettings() {
  $("v-settings").innerHTML = '<div class="wrap"><h1 tabindex="-1">Settings</h1>' + CHOICES.map(function (c) {
    return "<h2>" + c[1] + '</h2><div class="pick" role="group" aria-label="' + c[1] + '">' + c[2].map(function (o) { return '<button type="button" class="sg-btn" data-look="' + c[0] + ":" + o[0] + '" aria-pressed="' + (LOOK[c[0]] === o[0]) + '">' + o[1] + "</button>"; }).join("") + "</div>";
  }).join("") + "<h2>About</h2><p>This map holds " + NODES.length + " things and " + LINKS.length + " links. It was built on " + esc(DATA.about.date_words) + ' from the notes in this repository. How to read it and add to it is in <a href="README.md">README.md</a>. The data is in <a href="graph.json">graph.json</a>.</p>' +
    "<p>The page works with no internet. It sends nothing anywhere. Your choices here stay in this browser.</p>" +
    "<p>It was made with easy reading in mind and aims for WCAG 2.2 level AA (the usual web accessibility standard). It has not been fully tested with screen readers.</p></div>";
}

/* ---- places and moving about ---- */
var PLACES = [["start", "home", "Start"], ["map", "map", "Map"], ["list", "list_pane", "List"], ["settings", "settings", "Settings"]];
function drawPlaces() {
  var here = view === "item" || view === "whole" ? "map" : view;
  $("bottombar").innerHTML = PLACES.map(function (p) { return '<button type="button" data-place="' + p[0] + '"' + (here === p[0] ? ' aria-current="true"' : "") + ">" + icon(p[1]) + p[2] + "</button>"; }).join("");
  $("column").innerHTML = PLACES.map(function (p) {
    var on = p[0] === "list" ? !$("desk").classList.contains("pane-hidden") : here === p[0], word = p[0] === "list" ? (on ? "Hide the list" : "Show the list") : p[2];
    return (p[0] === "settings" ? '<span class="grow"></span>' : "") + '<button type="button" data-place="' + p[0] + '" aria-pressed="' + on + '" aria-label="' + word + '" title="' + word + '">' + icon(p[1]) + "</button>";
  }).join("");
}
function route(first) {
  if (lastHash !== null) scrolls[lastHash] = window.scrollY;
  var m = location.hash.match(/^#\/(\w+)(?:\/([\w-]+))?$/), v = m ? m[1] : "start";
  if (v === "item" && m[2] && BY[m[2]]) { if (current !== m[2]) state.open.clear(); current = m[2]; }
  else if (v === "item") v = "start";
  if (["start", "item", "whole", "list", "settings"].indexOf(v) < 0) v = "start";
  if (v === "list" && !phone.matches) { $("desk").classList.remove("pane-hidden"); v = view === "list" ? "start" : view; }
  view = v; document.body.classList.toggle("view-list", v === "list");
  ["start", "item", "whole", "settings"].forEach(function (x) { $("v-" + x).hidden = x !== v; });
  if (v === "start") drawStart(); else if (v === "item") drawItem(); else if (v === "whole") drawWhole(); else if (v === "settings") drawSettings();
  drawPlaces();
  Array.prototype.forEach.call(document.querySelectorAll("#list [data-go]"), function (b) { if (v === "item" && b.dataset.go === current) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
  document.title = (v === "item" ? BY[current].name : { start: "Start", whole: "Whole map", list: "List", settings: "Settings" }[v]) + " - Voynich map";
  lastHash = location.hash; window.scrollTo(0, scrolls[lastHash] || 0);
  if (!first) { var h = v === "list" ? $("listtitle") : $("v-" + v).querySelector("h1"); if (h) h.focus({ preventScroll: true }); }
}
function go(hash) { if (location.hash === hash) { route(); return; } delete scrolls[hash]; location.hash = hash; }

document.addEventListener("click", function (e) {
  var b = e.target.closest("button, #shade"); if (!b) return; var s = b.dataset;
  if (b.id === "shade") filtersOpen(false);
  else if (s.go) go("#/item/" + s.go);
  else if (s.hash) go(s.hash);
  else if (s.place === "list" && !phone.matches) { $("desk").classList.toggle("pane-hidden"); drawPlaces(); $("column").querySelector('[data-place="list"]').focus(); }
  else if (s.place) go(s.place === "map" ? "#/item/" + current : "#/" + s.place);
  else if (b.id === "goback") { if (history.length > 1) history.back(); else go("#/start"); }
  else if (s.more) { var t = s.more; if (state.open.has(t)) state.open.delete(t); else state.open.add(t); drawItem(); var x = document.querySelector('[data-more="' + t + '"]'); if (x) x.focus({ preventScroll: true }); }
  else if (s.fold) { if (folded.has(s.fold)) folded.delete(s.fold); else folded.add(s.fold); drawList(); document.querySelector('[data-fold="' + s.fold + '"]').focus(); }
  else if (b.id === "openfilters") filtersOpen($("filters").hidden);
  else if ("closefilters" in s) filtersOpen(false);
  else if ("clear" in s) { clearAll(); if (!document.contains(b)) ($("filters").hidden ? $("search") : $("filters").querySelector("[data-clear]")).focus(); }
  else if (s.off) { var o = s.off.split(":"); if (o[0] === "kind") state.kinds.delete(o[1]); else if (o[0] === "sure") state.sure.delete(o[1]); else state.hideBad = false; if (!$("filters").hidden) drawFilters(); changed(); $("search").focus(); }
  else if (b.id === "writeout") { state.all = !state.all; b.setAttribute("aria-pressed", state.all); drawList(); }
  else if (s.zoom) { zoomAt(+s.zoom, W / 2, H / 2); paint(); }
  else if (s.look) { var l = s.look.split(":"); LOOK[l[0]] = l[1]; try { localStorage.setItem("voynich-map-look", JSON.stringify(LOOK)); } catch (x2) { /* see above */ } applyLook(); drawSettings(); document.querySelector('[data-look="' + s.look + '"]').focus(); }
});
$("filters").addEventListener("change", function (e) {
  var i = e.target; if (i.name === "bad") state.hideBad = !i.checked; else { var set = i.name === "kind" ? state.kinds : state.sure; if (i.checked) set.add(i.value); else set.delete(i.value); }
  changed();
});
var wait; $("search").addEventListener("input", function () { clearTimeout(wait); wait = setTimeout(function () { state.q = $("search").value.trim(); changed(); }, 120); });
document.addEventListener("keydown", function (e) {
  if (e.key === "Escape" && !$("filters").hidden) filtersOpen(false);
  else if (e.key === "Tab" && phone.matches && !$("filters").hidden) {
    var f = $("filters").querySelectorAll("button, input"), a = document.activeElement;
    if (e.shiftKey && a === f[0]) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && a === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  }
});
document.querySelector(".skip").addEventListener("click", function (e) { e.preventDefault(); (view === "list" ? $("listtitle") : $("main")).focus(); });
window.addEventListener("hashchange", function () { route(); });
phone.addEventListener("change", function () { if (!$("filters").hidden) filtersOpen(false); route(true); });
darkMode.addEventListener("change", applyLook);
$("openfilters").insertAdjacentHTML("afterbegin", icon("filter"));
if ("scrollRestoration" in history) history.scrollRestoration = "manual";
applyLook(); drawList(); route(true);
window.voynichMap = { data: DATA, state: state, at: at };
})();
