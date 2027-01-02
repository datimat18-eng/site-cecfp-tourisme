(() => {
  "use strict";
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const params = new URLSearchParams(location.search);

  // Menu mobile
  const burger = $(".burger");
  burger && burger.addEventListener("click", () => {
    burger.setAttribute("aria-expanded", String($("#menu").classList.toggle("ouvert")));
  });

  // Origine de la visite (?src=...), conservée le temps de l'onglet puis jointe au formulaire
  const src = (params.get("src") || "").replace(/[^a-z0-9_-]/gi, "").slice(0, 40);
  try { if (src) sessionStorage.setItem("src", src); } catch (e) { /* stockage bloqué */ }

  // Compte à rebours
  const r = $(".rebours");
  if (r) {
    const cible = Date.parse(r.dataset.cible);
    const tic = () => {
      let s = Math.floor((cible - Date.now()) / 1000);
      if (s <= 0) { r.textContent = r.dataset.fini; return; }
      const v = { j: Math.floor(s / 86400), h: Math.floor(s / 3600) % 24, m: Math.floor(s / 60) % 60, s: s % 60 };
      for (const k in v) $(`[data-u="${k}"]`, r).textContent = v[k];
      setTimeout(tic, 1000);
    };
    tic();
  }

  // Formulaires
  $$("form[data-form]").forEach((form) => {
    const t0 = form.elements.t0;
    if (t0) t0.value = String(Date.now());
    const source = form.elements.source;
    if (source) {
      try { source.value = sessionStorage.getItem("src") || src; } catch (e) { source.value = src; }
    }
    const profil = form.elements.profil;
    if (profil && profil.tagName === "SELECT") {
      const choisir = () => $$("[data-pour]", form).forEach((el) => { el.hidden = el.dataset.pour !== profil.value; });
      const voulu = params.get("profil");
      if (voulu && [...profil.options].some((o) => o.value === voulu)) profil.value = voulu;
      const niveau = params.get("niveau");
      if (niveau && form.elements.niveau) form.elements.niveau.value = niveau;
      profil.addEventListener("change", choisir);
      choisir();
    }
    form.addEventListener("submit", async (ev) => {
      ev.preventDefault();
      const retour = $(".retour", form);
      const bouton = $("button[type=submit]", form);
      bouton.disabled = true;
      retour.className = "retour";
      retour.textContent = "…";
      try {
        const rep = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        const data = await rep.json();
        if (!rep.ok || !data.ok) throw new Error("refus");
        retour.classList.add("ok");
        retour.textContent = `${retour.dataset.ok} ${data.reference}`;
        form.reset();
        if (t0) t0.value = String(Date.now());
        if (profil && profil.tagName === "SELECT") profil.dispatchEvent(new Event("change"));
      } catch (e) {
        retour.classList.add("ko");
        retour.textContent = retour.dataset.ko;
      }
      bouton.disabled = false;
    });
  });

  // Copier le code de la bannière
  $$("[data-copier]").forEach((b) => b.addEventListener("click", async () => {
    await navigator.clipboard.writeText(document.getElementById(b.dataset.copier).textContent);
    b.textContent = b.dataset.ok;
  }));

  // Visuel « J'y serai » : tout se passe dans le navigateur
  const zone = $("[data-badge]");
  if (zone) {
    const c = $("#b-canvas"), x = c.getContext("2d");
    const logo = new Image();
    let photo = null;
    const texte = (t, y, taille, couleur, poids = 700) => {
      do { x.font = `${poids} ${taille}px Saira, sans-serif`; taille -= 2; } while (x.measureText(t).width > 960 && taille > 18);
      x.fillStyle = couleur;
      x.fillText(t, 540, y);
    };
    const dessiner = () => {
      x.textAlign = "center";
      x.fillStyle = "#0F2D3D"; x.fillRect(0, 0, 1080, 1080);
      ["#FF7040", "#3A9A8C", "#578494"].forEach((col, i) => { x.fillStyle = col; x.fillRect(i * 360, 1056, 360, 24); });
      x.fillStyle = "#fff"; x.beginPath(); x.roundRect(40, 40, 250, 262, 28); x.fill();
      if (logo.complete && logo.naturalWidth) x.drawImage(logo, 52, 52, 226, 238);
      x.textAlign = "right"; x.font = "800 74px Saira, sans-serif"; x.fillStyle = "#FF7040"; x.fillText("2027", 1030, 120);
      x.textAlign = "center";
      x.save(); x.beginPath(); x.arc(540, 420, 230, 0, Math.PI * 2); x.clip();
      x.fillStyle = "#3A6272"; x.fillRect(310, 190, 460, 460);
      if (photo) {
        const m = Math.min(photo.width, photo.height);
        x.drawImage(photo, (photo.width - m) / 2, (photo.height - m) / 2, m, m, 310, 190, 460, 460);
      } else if (logo.complete && logo.naturalWidth) {
        x.fillStyle = "#fff"; x.fillRect(310, 190, 460, 460); x.drawImage(logo, 400, 272, 281, 296);
      }
      x.restore();
      x.lineWidth = 14; x.strokeStyle = "#FF7040"; x.beginPath(); x.arc(540, 420, 230, 0, Math.PI * 2); x.stroke();
      texte(zone.dataset.titre, 765, 110, "#fff", 800);
      texte($("#b-nom").value.trim(), 840, 52, "#FFB399");
      texte($("#b-role").value.trim(), 892, 34, "#dbe7ec", 500);
      texte(zone.dataset.dates, 965, 40, "#fff");
      texte(zone.dataset.adresse, 1018, 28, "#9fd3ca", 500);
    };
    logo.onload = dessiner;
    logo.src = zone.dataset.logo;
    document.fonts.load("800 40px Saira").then(dessiner);
    $("#b-nom").addEventListener("input", dessiner);
    $("#b-role").addEventListener("input", dessiner);
    $("#b-photo").addEventListener("change", async (ev) => {
      const f = ev.target.files[0];
      photo = f ? await createImageBitmap(f) : null;
      dessiner();
    });
    const blob = () => new Promise((ok) => c.toBlob(ok, "image/png"));
    $("#b-dl").addEventListener("click", async () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(await blob());
      a.download = "fiftha-2027-j-y-serai.png";
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    });
    if (navigator.canShare && navigator.canShare({ files: [new File([""], "a.png", { type: "image/png" })] })) {
      const b = $("#b-share");
      b.hidden = false;
      b.addEventListener("click", async () => {
        const file = new File([await blob()], "fiftha-2027.png", { type: "image/png" });
        navigator.share({ files: [file], text: `FIFTHA 2027 – https://www.${zone.dataset.adresse}/?src=jy-serai` }).catch(() => {});
      });
    }
  }
})();
