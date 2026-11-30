/* ---------------------------------------------------------------------------------------------------
   TIC MASTER — protection des captures d'écran (V2.9) · Aupairworld MADA
   ---------------------------------------------------------------------------------------------------
   Réglée par le SUPER ADMIN dans Paramètres → Capture d'écran, séparément pour
   les administrateurs et pour les élèves.

   Ce qu'un navigateur sait réellement faire, et ce que ce script fait :
     ✔ bloquer la copie, le couper, le glisser-déposer et le menu contextuel ;
     ✔ bloquer l'impression et « Enregistrer en PDF » (sauf pages imprimables) ;
     ✔ réagir à la touche Impr. écran / aux raccourcis macOS : alerte + presse-papier vidé ;
     ✔ masquer l'écran dès que la page passe en arrière-plan (aperçu des tâches Android) ;
     ✔ afficher un filigrane nominatif qui rend toute fuite traçable.

   ⚠ Limite honnête : aucun site web ne peut empêcher le système Android/iOS
   (bouton « Capture d'écran », combinaison matérielle, appareil photo) de
   photographier l'écran. Ce sont des gênes réelles et une trace, pas une
   garantie absolue — c'est dit tel quel au fondateur dans les Paramètres.
   --------------------------------------------------------------------------------------------------- */
(function () {
  "use strict";

  var body = document.body;
  if (!body || body.getAttribute("data-capture-guard") !== "1") { return; }

  var impressionAutorisee = body.getAttribute("data-capture-print") === "1";
  var utilisateur = body.getAttribute("data-username") || "compte";
  var dernierMessage = 0;

  /* ---------------- 1. Bandeau d'alerte ---------------- */
  var bandeau = document.createElement("div");
  bandeau.className = "capture-alert";
  bandeau.setAttribute("role", "alert");
  bandeau.setAttribute("aria-live", "assertive");
  bandeau.innerHTML =
    '<span class="capture-alert-ic" aria-hidden="true">⛔</span>' +
    '<span>Les captures d’écran et les copies sont désactivées sur cette plateforme.</span>';
  body.appendChild(bandeau);

  function alerte(texte, duree) {
    var maintenant = Date.now();
    if (maintenant - dernierMessage < 400) { return; }   // pas de rafale de messages
    dernierMessage = maintenant;
    bandeau.querySelector("span:last-child").textContent = texte;
    bandeau.classList.add("is-visible");
    window.clearTimeout(alerte.minuteur);
    alerte.minuteur = window.setTimeout(function () {
      bandeau.classList.remove("is-visible");
    }, duree || 3200);
  }

  /* ---------------- 2. Filigrane nominatif ---------------- */
  var filigrane = document.createElement("div");
  filigrane.className = "capture-watermark";
  filigrane.setAttribute("aria-hidden", "true");
  body.appendChild(filigrane);

  function horodatage() {
    var d = new Date();
    var deux = function (n) { return (n < 10 ? "0" : "") + n; };
    return deux(d.getDate()) + "/" + deux(d.getMonth() + 1) + "/" + d.getFullYear() +
           " " + deux(d.getHours()) + ":" + deux(d.getMinutes());
  }

  function dessinerFiligrane() {
    var texte = utilisateur + " · " + horodatage() + " · TIC MASTER";
    var motif = "url(\"data:image/svg+xml;utf8," + encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="240">' +
      '<text x="12" y="130" fill="rgba(148,163,184,0.14)" font-size="15" ' +
      'font-family="system-ui,sans-serif" transform="rotate(-24 12 130)">' +
      texte.replace(/&/g, "&amp;").replace(/</g, "&lt;") +
      "</text></svg>") + "\")";
    filigrane.style.backgroundImage = motif;
  }
  dessinerFiligrane();
  window.setInterval(dessinerFiligrane, 60000);

  /* ---------------- 3. Copie, coupe, menu contextuel, glisser ---------------- */
  ["copy", "cut", "contextmenu", "dragstart", "selectstart"].forEach(function (type) {
    document.addEventListener(type, function (evenement) {
      // Les champs de saisie restent utilisables (mot de passe, recherche…).
      var cible = evenement.target;
      if (cible && (cible.closest("input, textarea, select, [contenteditable='true']"))) { return; }
      evenement.preventDefault();
      if (type !== "selectstart") {
        alerte("Copie, coupe et menu contextuel désactivés.");
      }
    }, true);
  });

  /* ---------------- 4. Impression et PDF ---------------- */
  if (!impressionAutorisee) {
    document.addEventListener("beforeprint", function (evenement) {
      evenement.preventDefault();
      alerte("Impression et export PDF désactivés sur cette page.");
      return false;
    });
  }

  function videPressePapier() {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(" ").catch(function () {});
      }
    } catch (e) { /* navigateur sans API presse-papier : rien à faire */ }
  }

  /* ---------------- 5. Raccourcis clavier de capture ---------------- */
  document.addEventListener("keydown", function (evenement) {
    var touche = (evenement.key || "").toLowerCase();
    var meta = evenement.metaKey || evenement.ctrlKey;

    // Impr. écran (Windows / Linux) — aussi « Impr. écran » + Alt
    var toucheCapture = evenement.key === "PrintScreen" || touche === "printscreen" ||
                        evenement.code === "PrintScreen";
    // macOS : ⌘⇧3, ⌘⇧4, ⌘⇧5, ⌘⇧6
    var raccourciMac = evenement.metaKey && evenement.shiftKey &&
                       ["3", "4", "5", "6"].indexOf(evenement.key) !== -1;

    if (toucheCapture || raccourciMac) {
      videPressePapier();
      evenement.preventDefault();
      alerte("Capture d’écran détectée et bloquée.", 4200);
      return false;
    }

    // Ctrl/⌘ + S (enregistrer), P (imprimer), U (source), C (copier)
    if (meta && !evenement.shiftKey && ["s", "p", "u", "c", "a"].indexOf(touche) !== -1) {
      if (touche === "p" && impressionAutorisee) { return; }   // bulletin : impression permise
      var cible = evenement.target;
      if (cible && cible.closest("input, textarea, [contenteditable='true']")) { return; }
      if (touche === "a") { return; }        // sélectionner tout reste inoffensif
      evenement.preventDefault();
      alerte(touche === "c" ? "Copie désactivée." : "Raccourci désactivé.");
      return false;
    }

    // F12 / Ctrl+Maj+I : outils de développement
    if (evenement.key === "F12" ||
        (meta && evenement.shiftKey && ["i", "j", "c"].indexOf(touche) !== -1)) {
      evenement.preventDefault();
      alerte("Inspection du code désactivée.");
      return false;
    }
  }, true);

  /* ---------------- 6. Masquage quand la page passe en arrière-plan ---------------- */
  var voile = document.createElement("div");
  voile.className = "capture-shield";
  voile.setAttribute("role", "dialog");
  voile.setAttribute("aria-modal", "true");
  voile.setAttribute("aria-label", "Contenu masqué");
  voile.innerHTML =
    '<div class="capture-shield-card">' +
    '  <div class="capture-shield-logo" aria-hidden="true">' +
    '    <svg viewBox="0 0 48 48" width="52" height="52"><circle cx="24" cy="24" r="20" fill="none" stroke="currentColor" stroke-width="2"/>' +
    '    <rect x="14" y="14" width="20" height="20" rx="6" fill="none" stroke="currentColor" stroke-width="2"/>' +
    '    <circle cx="24" cy="24" r="3.4" fill="currentColor"/></svg>' +
    '  </div>' +
    '  <h2>Contenu masqué</h2>' +
    '  <p>La capture d’écran est désactivée sur cette plateforme.<br>' +
    '     L’écran reste masqué tant que la fenêtre n’est pas revenue au premier plan.</p>' +
    '  <button type="button" class="btn btn-primary" data-capture-reprendre>Revenir à la page</button>' +
    '  <small>Session de <strong></strong> · <span data-capture-heure></span></small>' +
    '</div>';
  voile.querySelector("strong").textContent = utilisateur;
  body.appendChild(voile);

  function masquer() {
    voile.querySelector("[data-capture-heure]").textContent = horodatage();
    voile.classList.add("is-visible");
    // Le focus part sur le bouton : le contenu de la page n'est plus lisible.
    window.setTimeout(function () {
      var bouton = voile.querySelector("[data-capture-reprendre]");
      if (bouton) { bouton.focus(); }
    }, 30);
  }

  function demasquer() {
    voile.classList.remove("is-visible");
  }

  voile.querySelector("[data-capture-reprendre]").addEventListener("click", demasquer);

  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") { masquer(); }
  });
  window.addEventListener("blur", function () { window.setTimeout(masquer, 60); });
  window.addEventListener("pagehide", masquer);

  /* ---------------- 7. Aide-mémoire affiché une fois ---------------- */
  try {
    if (!sessionStorage.getItem("tic_capture_notice")) {
      sessionStorage.setItem("tic_capture_notice", "1");
      window.setTimeout(function () {
        alerte("Protection active : captures d’écran, copies et impressions sont limitées.", 5000);
      }, 1200);
    }
  } catch (e) { /* navigation privée : on continue sans mémorisation */ }
})();
