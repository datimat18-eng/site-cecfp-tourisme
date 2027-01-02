// Freins à la copie : clic droit, glisser, enregistrement, impression. (Une photo d'écran reste possible.)
(() => {
  const z = document.querySelector(".lecteur");
  if (!z) return;
  ["contextmenu", "dragstart", "selectstart", "copy"].forEach((n) => document.addEventListener(n, (e) => e.preventDefault()));
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && ["s", "p", "c", "u"].includes(e.key.toLowerCase())) e.preventDefault();
  });
  // Le document est flouté dès que la fenêtre n'est plus au premier plan (outils de capture).
  addEventListener("blur", () => document.body.classList.add("floute"));
  addEventListener("focus", () => document.body.classList.remove("floute"));
})();
