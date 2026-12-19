"""Puts the free-preview request form on the page itself instead of a button that leaves the site.

Used only when a page is written for real (--live). Preview files (index-new.html) stay form-free on purpose:
the gym-page builder copies the home page's buttons from them.
The form posts to the same Google Form (and Sheet) as before; see go/preview*.html for the form links.
Entry ids are the same in the English, Spanish and Portuguese forms."""
import re

ENTRIES = (("name", 2093905100, "text", "name"), ("biz", 1516198487, "text", "organization"),
           ("tel", 451547875, "tel", "tel"), ("mail", 1128627022, "email", "email"))
CONSENT = 839754311

LANGS = {
    "en": dict(fid="1FAIpQLSe9Xucx4KqaCHqp62Z2TmA3tRwI-O77IjmjcrV0r4tRnrTgDQ", go="preview", btn="Get my free preview →",
              title="Get your free preview", name="Your name", biz="Business name", tel="Business phone", mail="Business email",
              yes="I understand and agree",
              ok="I understand the preview is free (up to 3 free previews) and I only pay if I approve my card.",
              send="Send", err="That did not send. Check your connection and try again, or call (201) 772-2106.",
              done="Thank you! Your request was sent. Pedro will be in touch."),
    "es": dict(fid="1FAIpQLScDyj7xsNEY3DBLDp5y_NnzQwlPdLnkK-IpMWxir2WLx-Osew", go="preview-es", btn="Quiero mi vista previa gratis →",
              title="Pida su vista previa gratis", name="Su nombre", biz="Nombre del negocio", tel="Teléfono del negocio",
              mail="Correo electrónico del negocio", yes="Entiendo y acepto",
              ok="Entiendo que la vista previa es gratis (hasta 3 vistas previas gratis) y que solo pago si apruebo mi tarjeta.",
              send="Enviar", err="No se pudo enviar. Revise su conexión e inténtelo de nuevo, o llame al (201) 772-2106.",
              done="¡Gracias! Su solicitud fue enviada. Pedro se pondrá en contacto con usted."),
    "pt": dict(fid="1FAIpQLSci34r3UKFniEJPr5lT5RY4uCyv5wOJzK1blzPpewtEyOfbTg", go="preview-pt", btn="Quero a minha pré-visualização grátis →",
              title="Peça a sua pré-visualização grátis", name="O seu nome", biz="Nome do negócio", tel="Telefone do negócio",
              mail="E-mail do negócio", yes="Compreendo e aceito",
              ok="Compreendo que a pré-visualização é grátis (até 3 pré-visualizações grátis) e que só pago se aprovar o meu cartão.",
              send="Enviar", err="Não foi possível enviar. Verifique a sua ligação e tente novamente, ou ligue para (201) 772-2106.",
              done="Obrigado! O seu pedido foi enviado. O Pedro entrará em contacto consigo."),
}

CSS = """<style>
.pform{display:grid;gap:10px;max-width:440px;margin:24px 0 14px;padding:20px;background:#fff;border:1px solid var(--line);border-radius:18px;text-align:left;scroll-margin-top:90px}
.cta-band .pform{margin-inline:auto}
.pform-title{font-size:18px;color:var(--ink)}
.pform label{display:grid;gap:4px;font-size:14px;font-weight:600;color:var(--ink)}
.pform input:not([type=checkbox]){font:inherit;font-size:16px;font-weight:400;width:100%;padding:11px 12px;border:1.5px solid #d3dae6;border-radius:10px}
.pform .pform-ok{display:flex;gap:10px;align-items:flex-start;font-weight:400}
.pform-ok input{width:18px;height:18px;flex:none}
.pform p{margin:0;font-size:14px}
.pform-err{color:#b91c1c}
.pform-done{font-weight:700;color:var(--ink)}
</style>
"""
JS = """<script>
// Preview request form: answers go to the same Google Form (and Sheet) as before, without leaving the page.
// Where the visitor came from: a tagged link (?from=fb, ig, tt, google, yt, li, qr) or else the site that sent them. Kept for this visit only.
var cameFrom = (function () {
  var tags = { fb: "fb", ig: "ig", yt: "yt", li: "li", qr: "qr", tt: "tt", google: "gg" };
  var tag = tags[new URLSearchParams(location.search).get("from")] || "";
  if (!tag) {
    var m = /^https?:\\/\\/([^\\/]+\\.)?(facebook\\.com|fb\\.com|instagram\\.com|youtube\\.com|youtu\\.be|linkedin\\.com|lnkd\\.in|tiktok\\.com)(\\/|$)/.exec(document.referrer);
    if (m) tag = { "facebook.com": "fb", "fb.com": "fb", "instagram.com": "ig", "youtube.com": "yt", "youtu.be": "yt", "linkedin.com": "li", "lnkd.in": "li", "tiktok.com": "tt" }[m[2]];
  }
  if (!tag && /^https?:\\/\\/(www\\.)?google\\.[a-z]{2,3}(\\.[a-z]{2})?(\\/|$)/.test(document.referrer)) tag = "gg";
  try { if (tag) sessionStorage.setItem("ttrFrom", tag); else tag = sessionStorage.getItem("ttrFrom") || ""; } catch (x) {}
  return tag;
})();
// The answers must match the choices of "How did you hear about us?" in each form, letter for letter.
var heard = { en: { fb: "Facebook", ig: "Instagram", yt: "YouTube", li: "LinkedIn", qr: "Flyer or QR code", gg: "Google", tt: "TikTok" },
  es: { fb: "Facebook", ig: "Instagram", yt: "YouTube", li: "LinkedIn", qr: "Volante o código QR", gg: "Google", tt: "TikTok" },
  pt: { fb: "Facebook", ig: "Instagram", yt: "YouTube", li: "LinkedIn", qr: "Folheto ou código QR", gg: "Google", tt: "TikTok" } };
document.querySelectorAll(".pform").forEach(function (f) {
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var btn = f.querySelector("button"), err = f.querySelector(".pform-err");
    btn.disabled = true; err.hidden = true;
    var body = new URLSearchParams(new FormData(f)), lang = /preview-(es|pt)-sent/.exec(f.dataset.sent);
    var source = heard[lang ? lang[1] : "en"][cameFrom];
    if (source) body.set("entry.1708589220", source);
    fetch(f.action, { method: "POST", mode: "no-cors", body: body }).then(function () {
      f.querySelectorAll("label, button").forEach(function (el) { el.style.display = "none"; });
      f.querySelector(".pform-done").hidden = false;
      // Cloudflare Web Analytics counts page views by path: show a sent request there as /go/preview-sent (then put the address back).
      try { var here = location.href; history.pushState(null, "", f.dataset.sent); history.replaceState(null, "", here); } catch (x) {}
    }, function () { btn.disabled = false; err.hidden = false; });
  });
});
</script>
"""


def _form(t, form_id):
    fields = "".join(f'<label>{t[k]}<input name="entry.{e}" type="{ty}" autocomplete="{a}" required/></label>' for k, e, ty, a in ENTRIES)
    return (f'<form class="pform" id="{form_id}" method="post" target="_blank" '
            f'data-sent="/go/{t["go"]}-sent" action="https://docs.google.com/forms/d/e/{t["fid"]}/formResponse"><b class="pform-title">{t["title"]}</b>{fields}'
            f'<label class="pform-ok"><input type="checkbox" name="entry.{CONSENT}" value="{t["yes"]}" required/><span>{t["ok"]}</span></label>'
            f'<button class="btn btn-p" type="submit">{t["send"]}</button>'
            f'<p class="pform-err" role="alert" hidden>{t["err"]}</p><p class="pform-done" role="status" hidden>{t["done"]}</p></form>')


def add(html, lang):
    """The first and last big "free preview" buttons become the form; every other preview link jumps to the first form."""
    t = LANGS[lang]
    assert 'class="pform"' not in html, "form already added"
    btn = re.compile(r'<a class="btn btn-p" href="/go/%s\.html" rel="noopener nofollow" target="_blank">%s</a>' % (t["go"], re.escape(t["btn"])))
    found = list(btn.finditer(html))
    assert len(found) >= 2, f"expected 2+ preview buttons, found {len(found)}"
    for x, form_id in ((found[-1], "preview-form-2"), (found[0], "preview-form")):  # last first keeps positions valid
        html = html[:x.start()] + "</div>\n" + _form(t, form_id) + '\n<div class="cta">' + html[x.end():]
    html = html.replace('<div class="cta">\n</div>\n<form', "<form")
    html = re.sub(r'href="/go/%s\.html"( rel="noopener nofollow")?( target="_blank")?' % t["go"], 'href="#preview-form"', html)
    assert "/go/%s.html" % t["go"] not in html
    return html.replace("</head>", CSS + "</head>", 1).replace("</body>", JS + "</body>", 1)


CHAT = {
    "en": dict(btn="Get my free preview →", title="Get your free preview",
               a="Tap the <b>chat bubble</b> in the corner and tell our assistant your name, your business name, your phone and your email. It takes about a minute.",
               vet="Veteran-owned? Tell the assistant.", call="Prefer a person? Call or text"),
    "es": dict(btn="Quiero mi vista previa gratis →", title="Pida su vista previa gratis",
               a="Toque la <b>burbuja de chat</b> en la esquina y dígale a nuestro asistente su nombre, el nombre de su negocio, su teléfono y su correo. Toma como un minuto.",
               vet="¿Es veterano? Dígaselo al asistente.", call="¿Prefiere hablar con una persona? Llame o escriba al"),
    "pt": dict(btn="Quero a minha pré-visualização grátis →", title="Peça a sua pré-visualização grátis",
               a="Toque no <b>balão de chat</b> no canto e diga ao nosso assistente o seu nome, o nome do negócio, o telefone e o e-mail. Demora cerca de um minuto.",
               vet="É veterano? Diga ao assistente.", call="Prefere falar com uma pessoa? Ligue ou envie mensagem para"),
}


def _chat_box(t, box_id):
    return (f'<div class="pform chat-box" id="{box_id}"><b class="pform-title">{t["title"]}</b><p>{t["a"]}</p><p>{t["vet"]}</p>'
            f'<p>{t["call"]} <a href="tel:+12017722106">(201) 772-2106</a>.</p></div>')


def add_chat(html, lang="en"):
    """Like the live gym pages since 2026-12-17: the free-preview buttons open the chat bubble (CallDirector widget +
    chat-label.js) instead of a form, and the two "form" spots become short instructions.
    The old add() above still writes the removed Google-Form version; do not use it for new pages."""
    t = CHAT[lang]
    btn = re.compile(r'<a class="btn btn-p" href="/go/preview(?:-es|-pt)?\.html" rel="noopener nofollow" target="_blank">%s</a>' % re.escape(t["btn"]))
    found = list(btn.finditer(html))
    assert len(found) >= 2, f"expected 2+ preview buttons, found {len(found)}"
    for x, box_id in ((found[-1], "preview-form-2"), (found[0], "preview-form")):
        html = html[:x.start()] + "</div>\n" + _chat_box(t, box_id) + '\n<div class="cta">' + html[x.end():]
    html = html.replace('<div class="cta">\n</div>\n<div class="pform', '<div class="pform')
    html = re.sub(r'href="/go/preview(?:-es|-pt)?\.html"( rel="noopener nofollow")?( target="_blank")?', 'href="#preview-form"', html)
    assert not re.search(r"/go/preview(-es|-pt)?\.html", html)
    scripts = ('<script src="https://app.calldirector.ai/widget.js" data-widget="73598327" async></script>\n'
               '<script src="/chat-label.js" defer></script>')
    return html.replace("</head>", CSS + "</head>", 1).replace("</body>", scripts + "</body>", 1)
