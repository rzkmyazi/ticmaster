/* TIC MASTER — palette de commandes (V3.4)
   Ctrl/⌘ + K : un seul champ pour aller partout. Les droits sont vérifiés par
   le serveur (/api/palette) : la palette ne peut rien montrer d'interdit. */
(function () {
  "use strict";

  var racine = document.getElementById("cmdk");
  if (!racine) return;

  var champ = document.getElementById("cmdk-input");
  var pastille = racine.parentNode.querySelector(".cmdk-trigger-kbd");

  // Le raccourci s'écrit ⌘ K sur Mac, Ctrl K ailleurs.
  try {
    var mac = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent || "");
    if (pastille && mac) pastille.textContent = "⌘ K";
  } catch (e) {}
  var liste = document.getElementById("cmdk-list");
  var bouton = document.getElementById("cmdk-open");

  var items = [];          // éléments affichés, dans l'ordre
  var actif = -1;          // index sélectionné au clavier
  var minuterie = null;
  var requete = 0;         // évite qu'une réponse lente écrase une plus récente
  var cachePages = null;   // les pages ne changent pas pendant la session

  function api(q) {
    return racine.dataset.api + "?q=" + encodeURIComponent(q || "");
  }

  function ouvrir() {
    if (!racine.hidden) return;
    racine.hidden = false;
    document.body.classList.add("cmdk-open");
    champ.value = "";
    champ.setAttribute("aria-expanded", "true");
    // Premier affichage instantané avec les raccourcis, puis les résultats.
    liste.innerHTML = '<div class="cmdk-loading"><span></span><span></span><span></span></div>';
    if (cachePages) dessiner(cachePages);
    chercher("", true);
    setTimeout(function () { try { champ.focus(); } catch (e) {} }, 20);
  }

  function fermer() {
    if (racine.hidden) return;
    racine.hidden = true;
    document.body.classList.remove("cmdk-open");
    champ.setAttribute("aria-expanded", "false");
    actif = -1;
    if (bouton) bouton.focus();
  }

  function echappe(texte) {
    return String(texte == null ? "" : texte)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function dessiner(resultats) {
    items = Array.isArray(resultats) ? resultats : [];
    actif = -1;
    liste.innerHTML = "";

    if (!items.length) {
      liste.innerHTML = '<div class="cmdk-empty">Aucun résultat. Essayez un autre mot.</div>';
      return;
    }

    var groupeCourant = null;
    items.forEach(function (item, index) {
      if (item.group !== groupeCourant) {
        groupeCourant = item.group;
        var titre = document.createElement("div");
        titre.className = "cmdk-group";
        titre.textContent = groupeCourant || "";
        liste.appendChild(titre);
      }
      var lien = document.createElement("a");
      lien.className = "cmdk-item";
      lien.href = item.href;
      lien.id = "cmdk-item-" + index;
      lien.setAttribute("role", "option");
      lien.setAttribute("aria-selected", "false");
      lien.dataset.index = index;
      lien.innerHTML =
        '<span class="cmdk-item-ic" aria-hidden="true"><svg class="ic" width="16" height="16">' +
        '<use href="#i-' + echappe(item.icon || "arrow-right") + '"></use></svg></span>' +
        '<span class="cmdk-item-txt"><strong></strong>' +
        (item.hint ? '<small></small>' : "") + "</span>" +
        '<span class="cmdk-item-go" aria-hidden="true">↵</span>';
      lien.querySelector("strong").textContent = item.label;
      if (item.hint) lien.querySelector("small").textContent = item.hint;
      lien.addEventListener("mousemove", function () { selectionner(index); });
      lien.addEventListener("click", function () { fermer(); });
      liste.appendChild(lien);
    });
    selectionner(0);
  }

  function selectionner(index) {
    var liens = liste.querySelectorAll(".cmdk-item");
    if (!liens.length) return;
    actif = Math.max(0, Math.min(index, liens.length - 1));
    liens.forEach(function (lien, i) {
      var dedans = i === actif;
      lien.classList.toggle("is-active", dedans);
      lien.setAttribute("aria-selected", dedans ? "true" : "false");
    });
    champ.setAttribute("aria-activedescendant", "cmdk-item-" + actif);
    var courant = liens[actif];
    if (courant && courant.scrollIntoView) {
      courant.scrollIntoView({ block: "nearest" });
    }
  }

  function chercher(q, immediat) {
    clearTimeout(minuterie);
    var lancer = function () {
      var mien = ++requete;
      if (!q) liste.innerHTML = '<div class="cmdk-loading"><span></span><span></span><span></span></div>';
      fetch(api(q), { credentials: "same-origin", headers: { "X-Requested-With": "XMLHttpRequest" } })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          if (mien !== requete) return;            // réponse dépassée
          if (!data || !data.ok) return;
          if (!q) cachePages = data.results;
          // On n'écrase pas un affichage correspondant à une saisie plus récente.
          if ((champ.value || "").trim() === (q || "")) dessiner(data.results);
        })
        .catch(function () {
          if (mien === requete) {
            liste.innerHTML = '<div class="cmdk-empty">Recherche indisponible hors connexion.</div>';
          }
        });
    };
    if (immediat) lancer();
    else minuterie = setTimeout(lancer, 170);
  }

  champ.addEventListener("input", function () {
    var q = (champ.value || "").trim();
    chercher(q, !q);
  });

  champ.addEventListener("keydown", function (e) {
    var liens = liste.querySelectorAll(".cmdk-item");
    if (e.key === "ArrowDown") {
      e.preventDefault();
      selectionner(actif + 1);
    } else if (e.key === "ArrowUp") {
      e.preventDefault();
      selectionner(actif - 1);
    } else if (e.key === "Enter") {
      if (liens[actif]) { e.preventDefault(); suivreLien(liens[actif]); }
    } else if (e.key === "Escape") {
      e.preventDefault();
      fermer();
    } else if (e.key === "Tab" && liens.length) {
      // Le focus reste dans la boîte : la palette se referme en sortant.
      e.preventDefault();
      selectionner(actif + (e.shiftKey ? -1 : 1));
    }
  });

  function suivreLien(lien) {
    fermer();
    window.location.href = lien.getAttribute("href");
  }

  if (bouton) {
    bouton.addEventListener("click", function (e) { e.preventDefault(); ouvrir(); });
  }
  racine.addEventListener("click", function (e) {
    if (e.target.closest("[data-cmdk-close]")) fermer();
  });

  document.addEventListener("keydown", function (e) {
    var k = (e.key || "").toLowerCase();
    if ((e.ctrlKey || e.metaKey) && k === "k") {
      e.preventDefault();
      if (racine.hidden) ouvrir(); else fermer();
      return;
    }
    if (e.key === "Escape" && !racine.hidden) { e.preventDefault(); fermer(); }
  });

  window.TIC = window.TIC || {};
  window.TIC.palette = { open: ouvrir, close: fermer };
})();
