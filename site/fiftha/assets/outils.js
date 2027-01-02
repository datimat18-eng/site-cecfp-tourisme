// QR codes : badges (référence) et carte de visite numérique. Tout reste dans le navigateur.
(() => {
  const dessiner = (zone, texte) => {
    const q = qrcode(0, "M");
    q.addData(unescape(encodeURIComponent(texte)));
    q.make();
    const img = new Image(220, 220);
    img.src = q.createDataURL(8, 2);
    img.alt = "QR code";
    zone.replaceChildren(img);
  };
  document.querySelectorAll("[data-qr]").forEach((z) => dessiner(z, z.dataset.qr));
  const carte = document.getElementById("carte-visite");
  if (carte) {
    const v = (n) => carte.elements[n].value.replace(/[\r\n]+/g, " ").replace(/([\\;,])/g, "\\$1").trim();
    carte.addEventListener("input", () => {
      const z = document.getElementById("carte-qr");
      if (!v("nom")) return z.replaceChildren();
      dessiner(z, ["BEGIN:VCARD", "VERSION:3.0", `N:${v("nom")}`, `FN:${v("nom")}`, `ORG:${v("org")}`, `TITLE:${v("role")}`,
        `TEL:${v("tel")}`, `EMAIL:${v("email")}`, "NOTE:FIFTHA 2027", "END:VCARD"].join("\n"));
    });
    carte.addEventListener("submit", (e) => e.preventDefault());
  }
})();
