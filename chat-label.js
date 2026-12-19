// Label next to the CallDirector chat bubble, so visitors notice it.
(function () {
  var text = { es: "¿Vista previa gratis? Escríbanos", pt: "Pré-visualização grátis? Fale connosco" }
    [(document.documentElement.lang || "en").slice(0, 2)] || "Free preview? Chat with us";
  var tries = 0, timer = setInterval(function () {
    var bubble = document.querySelector('[id^="ultra-fast-widget-bubble"]');
    if (!bubble) { if (++tries > 60) clearInterval(timer); return; }
    clearInterval(timer);
    var label = document.createElement("button");
    label.type = "button";
    label.textContent = text;
    label.style.cssText = "position:fixed;right:92px;bottom:28px;z-index:999998;max-width:calc(100vw - 112px);padding:12px 18px;border:2px solid #f26a21;border-radius:999px;background:#fff;color:#0f172a;font:700 15px/1.25 'Plus Jakarta Sans',system-ui,sans-serif;box-shadow:0 8px 24px rgba(15,23,42,.22);cursor:pointer";
    document.body.appendChild(label);
    // On phones it covers the preview form, so show it briefly and leave just the bubble.
    if (window.matchMedia("(max-width: 600px)").matches) setTimeout(function () { label.remove(); }, 8000);
    // Once the chat has been opened the label has done its job.
    bubble.addEventListener("click", function () { label.remove(); });
    label.addEventListener("click", function () { bubble.click(); });
  }, 500);
})();

// "Free preview" buttons: open the chat right away (the bubble is the form), instead of only scrolling to the instructions.
(function () {
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#preview-form"]');
    if (!a) return;
    var bubble = document.querySelector('[id^="ultra-fast-widget-bubble"]');
    if (!bubble) return; // widget not loaded (blocked or slow): fall back to scrolling to the instructions
    e.preventDefault();
    bubble.click();
    var nav = document.querySelector("nav.top");
    if (nav) nav.classList.remove("open");
  });
})();

// Phone menu button in the header.
(function () {
  var nav = document.querySelector("nav.top"), btn = document.querySelector(".menu-btn");
  if (!nav || !btn) return;
  function set(open) { nav.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open)); }
  btn.addEventListener("click", function () { set(!nav.classList.contains("open")); });
  nav.querySelectorAll(".links a").forEach(function (a) { a.addEventListener("click", function () { set(false); }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") set(false); });
  window.addEventListener("resize", function () { if (window.innerWidth > 1100) set(false); });
})();
