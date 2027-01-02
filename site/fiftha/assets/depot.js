// Transforme le PDF en images dans le navigateur de l'organisateur, puis envoie les images seules.
import * as pdfjs from "./vendor/pdf.min.mjs";
pdfjs.GlobalWorkerOptions.workerSrc = new URL("./vendor/pdf.worker.min.mjs", import.meta.url).href;
const form = document.getElementById("depot");
const etat = document.getElementById("avancement");
const envoyer = async (champs) => {
  const fd = new FormData();
  fd.append("jeton", form.dataset.jeton);
  for (const [k, v] of Object.entries(champs)) fd.append(k, v);
  const r = await fetch("docs-admin.php", { method: "POST", body: fd });
  const d = await r.json();
  if (!d.ok) throw new Error("refus du serveur");
  return d;
};
form.addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const bouton = form.querySelector("button");
  bouton.disabled = true;
  try {
    etat.textContent = "Lecture du PDF…";
    const pdf = await pdfjs.getDocument({ data: await form.elements.pdf.files[0].arrayBuffer(), isEvalSupported: false,
      standardFontDataUrl: new URL("./vendor/standard_fonts/", import.meta.url).href }).promise;
    if (pdf.numPages > 200) throw new Error("200 pages au maximum");
    const { id } = await envoyer({ action: "nouveau", titre: form.elements.titre.value, categorie: form.elements.categorie.value, acces: form.elements.acces.value });
    for (let n = 1; n <= pdf.numPages; n++) {
      etat.textContent = `Page ${n} sur ${pdf.numPages}…`;
      const page = await pdf.getPage(n);
      const base = page.getViewport({ scale: 1 });
      const vue = page.getViewport({ scale: Math.min(1400 / base.width, 2800 / base.height) });
      const c = document.createElement("canvas");
      c.width = Math.floor(vue.width);
      c.height = Math.floor(vue.height);
      await page.render({ canvasContext: c.getContext("2d"), viewport: vue }).promise;
      const image = await new Promise((ok) => c.toBlob(ok, "image/jpeg", 0.88));
      await envoyer({ action: "page", id, n, image });
    }
    await envoyer({ action: "terminer", id });
    location.href = "docs-admin.php";
  } catch (e) {
    etat.textContent = "Échec : " + e.message;
    bouton.disabled = false;
  }
});
