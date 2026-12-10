(function () {
  var WA = "971544943416";

  // mobile menu
  var toggle = document.querySelector(".menu-toggle");
  var menu = document.getElementById("menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    menu.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        menu.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  // service tabs
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  function select(tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t); });
    t.addEventListener("keydown", function (e) {
      var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return;
      var n = tabs[(i + d + tabs.length) % tabs.length];
      select(n); n.focus();
    });
  });

  // whatsapp enquiry links
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = "https://wa.me/" + WA + "?text=" + encodeURIComponent("Hello Yalla Tamam, I would like to enquire about: " + a.getAttribute("data-wa"));
    a.target = "_blank";
    a.rel = "noopener";
  });

  // reveal on scroll
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -60px 0px" });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add("in"); });
  }

  // forms: compose a WhatsApp message to the consultant
  document.querySelectorAll("form[data-wa-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var lines = [form.getAttribute("data-wa-form") + " (website)"];
      form.querySelectorAll("input, select, textarea").forEach(function (f) {
        if (f.type === "checkbox" || !f.value.trim()) return;
        var label = form.querySelector('label[for="' + f.id + '"]');
        lines.push((label ? label.textContent : f.name) + ": " + f.value.trim());
      });
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(lines.join("\n"));
      var win = window.open(url, "_blank", "noopener");
      if (!win) location.href = url;
      var note = form.querySelector(".form-note");
      if (note) {
        note.hidden = false;
        note.textContent = "WhatsApp is opening with your details. Just press send and we'll reply shortly.";
      }
    });
  });

  // min date for appointment
  var d = document.getElementById("a-date");
  if (d) d.min = new Date().toISOString().slice(0, 10);

  document.querySelectorAll("[data-year]").forEach(function (s) { s.textContent = new Date().getFullYear(); });
})();
