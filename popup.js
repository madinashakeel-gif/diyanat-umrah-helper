/* Diyanat Umrah Helper & SAR Calculator
 * Works fully offline. Preferences are stored only in chrome.storage.local
 * (falls back to localStorage when the popup is opened outside Chrome as a file). */
(function () {
  "use strict";

  var DEFAULT_RATE = 76; // PKR per 1 SAR, editable by the user
  var KEYS = { rate: "diyanatRate", check: "diyanatChecklist", family: "diyanatFamily" };

  var hasChromeStorage = typeof chrome !== "undefined" && chrome.storage && chrome.storage.local;

  var store = {
    get: function (key, fallback) {
      return new Promise(function (resolve) {
        if (hasChromeStorage) {
          chrome.storage.local.get([key], function (res) {
            resolve(res && res[key] !== undefined ? res[key] : fallback);
          });
        } else {
          try {
            var raw = localStorage.getItem(key);
            resolve(raw !== null ? JSON.parse(raw) : fallback);
          } catch (e) { resolve(fallback); }
        }
      });
    },
    set: function (key, value) {
      if (hasChromeStorage) {
        var obj = {}; obj[key] = value;
        chrome.storage.local.set(obj);
      } else {
        try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* ignore */ }
      }
    }
  };

  function $(id) { return document.getElementById(id); }

  /* ---------- Tabs ---------- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".tab"));
  function showTab(name) {
    tabs.forEach(function (t) {
      var on = t.dataset.tab === name;
      t.classList.toggle("active", on);
      t.setAttribute("aria-selected", on ? "true" : "false");
    });
    ["calc", "check", "links"].forEach(function (n) {
      var p = $("panel-" + n);
      var on = n === name;
      p.classList.toggle("active", on);
      p.hidden = !on;
    });
  }
  tabs.forEach(function (t) {
    t.addEventListener("click", function () { showTab(t.dataset.tab); });
    t.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      var i = tabs.indexOf(t);
      var next = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
      next.focus(); showTab(next.dataset.tab);
    });
  });

  /* ---------- Calculator ---------- */
  var sarEl = $("sar"), pkrEl = $("pkr"), rateEl = $("rate");
  var rate = DEFAULT_RATE;
  var lastEdited = "sar";
  var family = { adults: 2, children: 0 };

  function parseNum(str) {
    if (typeof str !== "string") return NaN;
    var cleaned = str.replace(/,/g, "").replace(/[^0-9.]/g, "");
    if (cleaned === "" || cleaned === ".") return NaN;
    var n = parseFloat(cleaned);
    return isFinite(n) ? n : NaN;
  }

  function fmt(n, decimals) {
    if (!isFinite(n)) return "";
    return n.toLocaleString("en-US", { minimumFractionDigits: 0, maximumFractionDigits: decimals });
  }

  function round(n, d) { var f = Math.pow(10, d); return Math.round(n * f) / f; }

  function perPersonSar() {
    if (lastEdited === "pkr") {
      var p = parseNum(pkrEl.value);
      return isFinite(p) ? p / rate : NaN;
    }
    return parseNum(sarEl.value);
  }

  function recalc() {
    if (lastEdited === "pkr") {
      var p = parseNum(pkrEl.value);
      sarEl.value = isFinite(p) ? fmt(round(p / rate, 2), 2) : "";
    } else {
      var s = parseNum(sarEl.value);
      pkrEl.value = isFinite(s) ? fmt(round(s * rate, 2), 2) : "";
    }
    updateChips();
    updateFamily();
  }

  function updateChips() {
    var s = lastEdited === "sar" ? parseNum(sarEl.value) : NaN;
    Array.prototype.forEach.call(document.querySelectorAll(".chip"), function (c) {
      c.classList.toggle("selected", isFinite(s) && Number(c.dataset.sar) === s);
    });
  }

  function updateFamily() {
    $("adults").textContent = String(family.adults);
    $("children").textContent = String(family.children);
    var count = family.adults + family.children;
    $("family-count").textContent = count + (count === 1 ? " traveller" : " travellers");
    var s = perPersonSar();
    if (!isFinite(s) || count === 0) { $("family-total").textContent = "—"; return; }
    var totalSar = s * count;
    $("family-total").textContent = fmt(round(totalSar, 2), 2) + " SAR = " + fmt(round(totalSar * rate, 0), 0) + " PKR";
  }

  sarEl.addEventListener("input", function () { lastEdited = "sar"; recalc(); });
  pkrEl.addEventListener("input", function () { lastEdited = "pkr"; recalc(); });

  $("swap").addEventListener("click", function () {
    lastEdited = lastEdited === "sar" ? "pkr" : "sar";
    (lastEdited === "sar" ? sarEl : pkrEl).focus();
  });

  rateEl.addEventListener("input", function () {
    var r = parseNum(rateEl.value);
    if (isFinite(r) && r > 0) {
      rate = r;
      store.set(KEYS.rate, rate);
      recalc();
    }
  });
  rateEl.addEventListener("blur", function () { rateEl.value = fmt(rate, 4); });

  $("rate-reset").addEventListener("click", function () {
    rate = DEFAULT_RATE;
    rateEl.value = fmt(rate, 4);
    store.set(KEYS.rate, rate);
    recalc();
  });

  Array.prototype.forEach.call(document.querySelectorAll(".chip"), function (c) {
    c.addEventListener("click", function () {
      lastEdited = "sar";
      sarEl.value = fmt(Number(c.dataset.sar), 0);
      recalc();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll("[data-step]"), function (b) {
    b.addEventListener("click", function () {
      var key = b.dataset.step;
      var dir = Number(b.dataset.dir);
      var max = 30;
      family[key] = Math.max(0, Math.min(max, family[key] + dir));
      store.set(KEYS.family, family);
      updateFamily();
    });
  });

  /* ---------- Checklist ---------- */
  var CHECKLIST = [
    { group: "Documents", icon: '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/>', items: [
      { id: "passport", t: "Passport", d: "Valid for the whole trip; keep a photocopy" },
      { id: "visa", t: "Umrah Visa", d: "Printed or saved on phone" },
      { id: "tickets", t: "Return Air Tickets", d: "E-ticket printout" },
      { id: "vouchers", t: "Hotel Vouchers", d: "Makkah and Madinah bookings" },
      { id: "transport", t: "Transport Voucher", d: "Airport, hotel and intercity transfers" },
      { id: "photos", t: "Passport-size Photos", d: "A few spare copies" }
    ]},
    { group: "Ihram & Clothing", icon: '<path d="M8 4 4 7l2 3 1-1v11h10V9l1 1 2-3-4-3a4 4 0 0 1-8 0z"/>', items: [
      { id: "ihram", t: "Ihram (2 unstitched sheets)", d: "For men; modest loose clothing for women" },
      { id: "belt", t: "Ihram Belt / Pouch", d: "To keep phone, passport and cash safe" },
      { id: "clothes", t: "Comfortable Clothes", d: "Light, loose and modest" },
      { id: "footwear", t: "Footwear", d: "Comfortable sandals or slippers for long walks" },
      { id: "bag", t: "Small Shoulder Bag", d: "For daily use in the Haram" }
    ]},
    { group: "Health & Toiletries", icon: '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/>', items: [
      { id: "medicine", t: "Essential Medicines", d: "Your regular medicines plus basic first aid" },
      { id: "unscented", t: "Unscented Soap & Toiletries", d: "No perfume while in Ihram" },
      { id: "sanitizer", t: "Hand Sanitizer & Tissues", d: "" },
      { id: "mask", t: "Face Masks", d: "Useful in crowds" }
    ]},
    { group: "Electronics & Money", icon: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>', items: [
      { id: "phone", t: "Mobile Phone & Charger", d: "" },
      { id: "powerbank", t: "Power Bank", d: "Carry it in hand luggage" },
      { id: "adapter", t: "Universal Plug Adapter", d: "Saudi sockets may differ" },
      { id: "money", t: "Cash (SAR) & Debit Card", d: "Inform your bank before travelling" }
    ]},
    { group: "Apps & Contacts", icon: '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>', items: [
      { id: "nusuk", t: "Nusuk App", d: "Install and register before departure" },
      { id: "maps", t: "Offline Maps", d: "Download Makkah and Madinah maps" },
      { id: "contacts", t: "Diyanat Travels Contacts Saved", d: "0330-3786333 and 0334-3786333" }
    ]}
  ];

  var checked = {};
  var allIds = [];
  CHECKLIST.forEach(function (g) { g.items.forEach(function (it) { allIds.push(it.id); }); });

  function renderChecklist() {
    var root = $("checklist");
    root.innerHTML = "";
    CHECKLIST.forEach(function (g) {
      var wrap = document.createElement("div");
      wrap.className = "group";
      var title = document.createElement("div");
      title.className = "group-title";
      title.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + g.icon + "</svg>";
      var tt = document.createElement("span");
      tt.textContent = g.group;
      title.appendChild(tt);
      wrap.appendChild(title);
      g.items.forEach(function (it) {
        var label = document.createElement("label");
        label.className = "item";
        var input = document.createElement("input");
        input.type = "checkbox";
        input.dataset.id = it.id;
        input.checked = !!checked[it.id];
        input.addEventListener("change", function () {
          if (input.checked) checked[it.id] = true; else delete checked[it.id];
          store.set(KEYS.check, checked);
          updateProgress();
        });
        var box = document.createElement("span");
        box.className = "box";
        box.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>';
        var txt = document.createElement("span");
        txt.className = "txt";
        var b = document.createElement("b");
        b.textContent = it.t;
        txt.appendChild(b);
        if (it.d) {
          var small = document.createElement("small");
          small.textContent = it.d;
          txt.appendChild(small);
        }
        label.appendChild(input);
        label.appendChild(box);
        label.appendChild(txt);
        wrap.appendChild(label);
      });
      root.appendChild(wrap);
    });
    updateProgress();
  }

  function updateProgress() {
    var done = allIds.filter(function (id) { return checked[id]; }).length;
    var total = allIds.length;
    var pct = total ? Math.round((done / total) * 100) : 0;
    $("progress-count").textContent = done + " / " + total;
    $("progress-bar").style.width = pct + "%";
    $("progress").setAttribute("aria-valuenow", String(pct));
    $("progress").classList.toggle("done", done === total && total > 0);
    $("progress-msg").textContent = done === total && total > 0
      ? "All set. May your Umrah be accepted."
      : pct + "% ready. Your progress is saved on this device.";
  }

  var resetArmed = false, resetTimer = null;
  $("check-reset").addEventListener("click", function () {
    var btn = $("check-reset");
    if (!resetArmed) {
      resetArmed = true;
      btn.textContent = "Click again to confirm reset";
      resetTimer = setTimeout(function () { resetArmed = false; btn.textContent = "Reset checklist"; }, 3000);
      return;
    }
    clearTimeout(resetTimer);
    resetArmed = false;
    btn.textContent = "Reset checklist";
    checked = {};
    store.set(KEYS.check, checked);
    renderChecklist();
  });

  /* ---------- Init ---------- */
  Promise.all([
    store.get(KEYS.rate, DEFAULT_RATE),
    store.get(KEYS.check, {}),
    store.get(KEYS.family, { adults: 2, children: 0 })
  ]).then(function (vals) {
    var r = Number(vals[0]);
    rate = isFinite(r) && r > 0 ? r : DEFAULT_RATE;
    rateEl.value = fmt(rate, 4);
    checked = vals[1] && typeof vals[1] === "object" ? vals[1] : {};
    if (vals[2] && typeof vals[2] === "object") {
      family.adults = Math.max(0, Math.min(30, Number(vals[2].adults) || 0));
      family.children = Math.max(0, Math.min(30, Number(vals[2].children) || 0));
    }
    recalc();
    renderChecklist();
  });

  // Allow store screenshots to open a specific tab: popup.html?tab=check
  var wanted = new URLSearchParams(location.search).get("tab");
  if (wanted === "check" || wanted === "links") showTab(wanted);
})();
