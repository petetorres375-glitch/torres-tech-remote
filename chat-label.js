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
