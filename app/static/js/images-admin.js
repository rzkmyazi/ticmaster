/* ==========================================================================
   TIC MASTER — « Gestion des images » (V3.6 build 1.005.7) · Aupairworld MADA
   · glisser-déposer (et sélection depuis la galerie Android) ;
   · cadrage par point focal + zoom, au doigt comme à la souris ;
   · cadrage distinct pour ordinateur et téléphone ;
   · vérification du poids avant envoi (message immédiat, pas après upload).
   Aucune dépendance externe, aucun script en ligne (CSP respectée).
   ========================================================================== */
(function () {
  "use strict";

  var d = document;

  function q(sel, root) { return (root || d).querySelector(sel); }
  function qq(sel, root) { return Array.prototype.slice.call((root || d).querySelectorAll(sel)); }
  function on(el, evt, fn, opts) { if (el) el.addEventListener(evt, fn, opts); }

  /* ----------------------------------------------------------------------
     1. Téléversement : glisser-déposer, sélection, contrôle du poids
     ---------------------------------------------------------------------- */
  var TAILLE_MAX = 8 * 1024 * 1024;

  function initDrop() {
    var champ = q("[data-img-file]");
    var zone = q("[data-img-drop]");
    var etiquette = q("[data-img-filename]");
    if (!champ || !zone) return;

    function afficher(fichier) {
      if (!fichier) return;
      if (etiquette) {
        var mo = fichier.size / 1024 / 1024;
        etiquette.hidden = false;
        etiquette.textContent = fichier.name + " · " + mo.toFixed(2).replace(".", ",") + " Mo";
      }
      zone.classList.toggle("is-over", false);
      if (fichier.size > TAILLE_MAX) {
        zone.classList.add("is-error");
        if (window.TIC && TIC.toast) {
          TIC.toast("Image trop lourde (" + (fichier.size / 1024 / 1024).toFixed(1) + " Mo). Maximum 8 Mo.", "error");
        }
      } else {
        zone.classList.remove("is-error");
      }
    }

    on(champ, "change", function () { afficher(champ.files && champ.files[0]); });

    ["dragenter", "dragover"].forEach(function (evt) {
      on(zone, evt, function (e) {
        e.preventDefault();
        zone.classList.add("is-over");
      });
    });
    ["dragleave", "dragend"].forEach(function (evt) {
      on(zone, evt, function () { zone.classList.remove("is-over"); });
    });
    on(zone, "drop", function (e) {
      e.preventDefault();
      zone.classList.remove("is-over");
      var fichiers = e.dataTransfer && e.dataTransfer.files;
      if (fichiers && fichiers.length) {
        champ.files = fichiers;            // le formulaire enverra bien le fichier
        afficher(fichiers[0]);
      }
    });
    // Clavier : la zone est un <label> focalisable, Entrée ouvre le sélecteur.
    on(zone, "keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); champ.click(); }
    });
  }

  /* ----------------------------------------------------------------------
     2. Cadrage : point focal (glissement) + zoom, par appareil
     ---------------------------------------------------------------------- */
  function initCadrage() {
    var etape = q("[data-img-stage]");
    var image = q("[data-img-stage-img]");
    if (!etape || !image) return;

    var champs = {
      desktop: {
        x: q("[data-img-fx]"), y: q("[data-img-fy]"), z: q("[data-img-zoom-hidden]")
      },
      mobile: {
        x: q("[data-img-fx-m]"), y: q("[data-img-fy-m]"), z: q("[data-img-zoom-m-hidden]")
      }
    };
    var curseurZoom = q("[data-img-zoom]");
    var libelleZoom = q("[data-img-zoom-label]");
    var appareil = "desktop";

    function lire(nom) {
      var c = champs[appareil][nom];
      var n = c ? parseInt(c.value, 10) : NaN;
      return isNaN(n) ? (nom === "z" ? 100 : 50) : n;
    }
    function ecrire(nom, valeur) {
      var c = champs[appareil][nom];
      if (c) c.value = String(Math.round(valeur));
      peindre();
    }
    function peindre() {
      var fx = lire("x"), fy = lire("y"), z = lire("z") / 100;
      etape.style.setProperty("--fx", fx + "%");
      etape.style.setProperty("--fy", fy + "%");
      etape.style.setProperty("--z", z);
      if (curseurZoom && appareil === "desktop") curseurZoom.value = String(lire("z"));
      if (libelleZoom) libelleZoom.textContent = lire("z") + " %";
    }

    // Glissement (souris, doigt, stylet) : le point focal suit le doigt.
    var actif = false;
    var depart = null;

    function position(e) {
      var r = etape.getBoundingClientRect();
      var p = e.touches ? e.touches[0] : e;
      return { x: p.clientX, y: p.clientY, r: r };
    }
    function commencer(e) {
      if (e.button !== undefined && e.button !== 0) return;
      actif = true;
      depart = position(e);
      etape.setPointerCapture && e.pointerId !== undefined && etape.setPointerCapture(e.pointerId);
      e.preventDefault();
    }
    function deplacer(e) {
      if (!actif || !depart) return;
      var p = position(e);
      var dx = ((p.x - depart.x) / depart.r.width) * 100;
      var dy = ((p.y - depart.y) / depart.r.height) * 100;
      // Glisser l'image vers la droite montre sa partie gauche : le foyer diminue.
      ecrire("x", Math.min(100, Math.max(0, lire("x") - dx)));
      ecrire("y", Math.min(100, Math.max(0, lire("y") - dy)));
      depart = p;
      e.preventDefault();
    }
    function finir() { actif = false; depart = null; }

    on(etape, "pointerdown", commencer);
    on(etape, "pointermove", deplacer);
    on(etape, "pointerup", finir);
    on(etape, "pointercancel", finir);
    on(etape, "pointerleave", finir);
    // Repli pour les navigateurs Android anciens sans Pointer Events.
    on(etape, "touchstart", function (e) { if (!window.PointerEvent) commencer(e); }, { passive: false });
    on(etape, "touchmove", function (e) { if (!window.PointerEvent) deplacer(e); }, { passive: false });
    on(etape, "touchend", function () { if (!window.PointerEvent) finir(); });

    on(curseurZoom, "input", function () { ecrire("z", parseInt(curseurZoom.value, 10) || 100); });

    qq("[data-img-device]").forEach(function (bouton) {
      on(bouton, "click", function () {
        appareil = bouton.getAttribute("data-img-device") === "mobile" ? "mobile" : "desktop";
        qq("[data-img-device]").forEach(function (b) {
          var actifBouton = b === bouton;
          b.classList.toggle("is-active", actifBouton);
          b.setAttribute("aria-selected", actifBouton ? "true" : "false");
        });
        etape.setAttribute("data-device", appareil);
        peindre();
      });
    });

    peindre();
  }

  /* ----------------------------------------------------------------------
     2 bis. Envoi : retour immédiat, double clic impossible
     ---------------------------------------------------------------------- */
  function initEnvoi() {
    var formulaire = q(".img-upload-form");
    if (!formulaire) return;
    on(formulaire, "submit", function () {
      var bouton = q("[data-img-send]", formulaire);
      var libelle = q("[data-img-send-label]", formulaire);
      if (!bouton) return;
      bouton.disabled = true;
      bouton.setAttribute("aria-busy", "true");
      if (libelle) libelle.textContent = "Envoi…";
    });
  }

  /* ----------------------------------------------------------------------
     3. Aperçu du texte en direct (titre / sous-titre)
     ---------------------------------------------------------------------- */
  function initTexte() {
    var titre = q("[data-img-live='title']");
    var sous = q("[data-img-live='subtitle']");
    var apercu = q(".img-live-preview");
    if (!apercu) return;

    function poser(champ, selecteur, placeholder) {
      if (!champ) return;
      var cible = q(selecteur, apercu);
      if (!cible) return;
      cible.textContent = champ.value.trim() || placeholder;
    }
    on(titre, "input", function () { poser(titre, ".hero-title", "Titre principal"); });
    on(sous, "input", function () { poser(sous, ".hero-soustitre", "Sous-titre"); });
  }

  /* ----------------------------------------------------------------------
     4. Confirmation avant action destructive (cohérent avec le reste du site)
     ---------------------------------------------------------------------- */
  function initConfirmations() {
    qq("form[data-confirm]").forEach(function (formulaire) {
      on(formulaire, "submit", function (e) {
        if (!window.confirm(formulaire.getAttribute("data-confirm"))) e.preventDefault();
      });
    });
  }

  /* ---------------------------------------------------------------------- */
  function demarrer() {
    initDrop();
    initCadrage();
    initTexte();
    initEnvoi();
    initConfirmations();
    qq("[data-img-upload-open]").forEach(function (bouton) {
      on(bouton, "click", function () {
        var zone = q("[data-img-drop]");
        if (!zone) return;
        zone.scrollIntoView({ behavior: "smooth", block: "center" });
        var champ = q("[data-img-file]");
        if (champ) window.setTimeout(function () { champ.click(); }, 260);
      });
    });
  }

  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", demarrer);
  else demarrer();
})();
