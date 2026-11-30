/* ==========================================================================
   TIC MASTER — Messagerie, compléments « premium » (build 1.037.0)
   Aupairworld MADA
   --------------------------------------------------------------------------
   Ce fichier ne remplace rien : il complète `chat.js`, qui garde la main sur
   l'affichage et l'envoi des messages. Il ajoute trois choses, toutes
   branchées sur de vraies données du serveur :

   1. le panneau « Détails de la conversation » — QUI reçoit réellement ;
   2. la sélection de certains élèves avant un envoi collectif, avec
      confirmation et nombre exact de destinataires ;
   3. les préférences personnelles : épingler, mettre en sourdine, archiver.

   Aucune donnée n'est inventée ici : tout vient de
   `/api/messages/destinataires` et `/api/messages/prefs`.
   ========================================================================== */
(function () {
  "use strict";

  var chat = document.getElementById("chat");
  if (!chat) return;

  var API_DEST = chat.dataset.destinatairesUrl || "";
  var API_PREFS = chat.dataset.prefsUrl || "";
  var estClasse = chat.dataset.estClasse === "1";
  var room = chat.dataset.room || "general";

  var panneau = document.getElementById("mz-info-panel");
  var boutonInfo = document.getElementById("mz-info");
  var boutonFermer = document.getElementById("mz-info-x");
  var liste = document.getElementById("mz-info-list");
  var compteur = document.getElementById("mz-info-count");
  var boutonReset = document.getElementById("mz-info-reset");
  var puce = document.getElementById("mz-audience");
  var puceTexte = document.getElementById("mz-audience-txt");
  var totalClasse = parseInt(chat.dataset.audienceTotal || "0", 10) || 0;
  var menu = document.getElementById("mz-menu");

  /* ---------------------------------------------------------------------
     Petits utilitaires
     --------------------------------------------------------------------- */
  function csrf() {
    var m = document.cookie.match(/(?:^|;\s*)(?:csrf_token|XSRF-TOKEN)=([^;]+)/);
    if (m) return decodeURIComponent(m[1]);
    var balise = document.querySelector('meta[name="csrf-token"]');
    return balise ? balise.getAttribute("content") : "";
  }

  function toast(texte, erreur) {
    var zone = document.getElementById("toast-zone");
    if (!zone) {
      zone = document.createElement("div");
      zone.id = "toast-zone";
      zone.className = "toast-zone";
      zone.setAttribute("aria-live", "polite");
      document.body.appendChild(zone);
    }
    var bulle = document.createElement("div");
    bulle.className = "toast" + (erreur ? " toast--error" : "");
    bulle.textContent = texte;
    zone.appendChild(bulle);
    window.setTimeout(function () {
      bulle.classList.add("is-out");
      window.setTimeout(function () { bulle.remove(); }, 320);
    }, 2600);
  }

  function accord(n) { return n > 1 ? "s" : ""; }

  /* ---------------------------------------------------------------------
     1. Panneau « Détails » : les destinataires réels
     --------------------------------------------------------------------- */
  function ouvrirPanneau() {
    if (!panneau) return;
    panneau.hidden = false;
    if (boutonInfo) boutonInfo.setAttribute("aria-expanded", "true");
    if (!estClasse) chargerDestinataires();
  }

  function fermerPanneau() {
    if (!panneau) return;
    panneau.hidden = true;
    if (boutonInfo) boutonInfo.setAttribute("aria-expanded", "false");
  }

  function basculerPanneau() {
    if (!panneau) return;
    if (panneau.hidden) ouvrirPanneau(); else fermerPanneau();
  }

  /* Conversations privées et salon général : la liste est demandée au
     serveur (elle n'est pas connue au chargement de la page). */
  function chargerDestinataires() {
    if (!API_DEST || !liste) return;
    liste.innerHTML = '<p class="mz-info-empty">Chargement…</p>';
    fetch(API_DEST + "?room=" + encodeURIComponent(room), {
      credentials: "same-origin",
      headers: { "X-Requested-With": "XMLHttpRequest" }
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (!data || !data.ok) throw new Error((data && data.error) || "indisponible");
        var gens = data.personnes || [];
        if (!gens.length) {
          liste.innerHTML = '<p class="mz-info-empty">Tous les membres actifs ' +
            "(" + data.total + ").</p>";
          return;
        }
        liste.innerHTML = gens.map(function (p) {
          return '<div class="mz-info-row">' +
            '<span class="mz-info-nom"><strong>' + echapper(p.nom) + "</strong>" +
            "<small>" + echapper(p.role_label || "") +
            (p.classe ? " · " + echapper(p.classe) : "") + "</small></span>" +
            '<span class="mz-info-state' + (p.en_ligne ? " is-on" : "") + '">' +
            (p.en_ligne ? "En ligne" : "Hors ligne") + "</span></div>";
        }).join("");
        var sous = document.getElementById("mz-info-sub");
        if (sous) {
          sous.textContent = data.total + " destinataire" + accord(data.total) +
            (data.en_ligne ? " · " + data.en_ligne + " en ligne" : "");
        }
      })
      .catch(function () {
        liste.innerHTML = '<p class="mz-info-empty">Impossible de charger la liste ' +
          "pour le moment.</p>";
      });
  }

  function echapper(texte) {
    return String(texte == null ? "" : texte)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  if (boutonInfo) boutonInfo.addEventListener("click", basculerPanneau);
  if (boutonFermer) boutonFermer.addEventListener("click", fermerPanneau);
  if (puce) puce.addEventListener("click", ouvrirPanneau);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") fermerPanneau();
  });

  /* ---------------------------------------------------------------------
     2. Sélection de destinataires (message de classe)
     --------------------------------------------------------------------- */
  function cases() {
    return Array.prototype.slice.call(document.querySelectorAll(".mz-info-check"));
  }

  function selection() {
    return cases().filter(function (c) { return c.checked; })
      .map(function (c) { return parseInt(c.value, 10); })
      .filter(function (n) { return n > 0; });
  }

  function majCompteurSelection() {
    var pris = selection();
    if (compteur) {
      compteur.textContent = pris.length
        ? pris.length + " sélectionné" + accord(pris.length)
        : "Toute la classe · " + totalClasse + " destinataire" + accord(totalClasse);
    }
    var nombreEl = document.getElementById("mz-audience-n");
    var motEl = puce ? puce.querySelector(".mz-aud-word") : null;
    if (nombreEl) nombreEl.textContent = String(pris.length || totalClasse);
    if (motEl) {
      var n = pris.length || totalClasse;
      motEl.textContent = " élève" + accord(n);
    }
    if (puce) {
      puce.classList.toggle("is-filtre", pris.length > 0);
      puce.title = pris.length
        ? "Envoi à " + pris.length + " élève" + accord(pris.length) + " seulement"
        : "Envoi à toute la classe (" + totalClasse + ")";
    }
  }

  cases().forEach(function (c) { c.addEventListener("change", majCompteurSelection); });

  if (boutonReset) {
    boutonReset.addEventListener("click", function () {
      cases().forEach(function (c) { c.checked = false; });
      majCompteurSelection();
    });
  }

  /* Appelé par chat.js APRÈS un envoi réussi. */
  window.mzApresEnvoi = function (data) {
    if (!estClasse) return;
    var envoyes = (data && data.destinataires) || selection().length;
    if (envoyes) toast("Message envoyé à " + envoyes + " élève" + accord(envoyes) + ".");
    cases().forEach(function (c) { c.checked = false; });
    majCompteurSelection();
    fermerPanneau();
  };

  /* Appelé par chat.js au moment d'envoyer : la liste des élèves cochés. */
  window.mzRecipients = function () { return selection(); };

  /* Confirmation AVANT l'envoi collectif : on annonce le nombre exact et les
     noms, parce qu'un message de classe ne se rattrape pas. */
  window.mzConfirmer = function (texte, cibles) {
    if (!estClasse) return Promise.resolve(true);
    var noms = cibles && cibles.length
      ? cases().filter(function (c) { return c.checked; })
          .map(function (c) { return c.dataset.nom || ("#" + c.value); })
      : [];
    var nombre = noms.length || totalClasse;
    if (!nombre) {
      toast("Aucun élève dans cette classe : impossible d'envoyer.", true);
      return Promise.resolve(false);
    }
    var qui = noms.length
      ? (noms.length <= 4 ? noms.join(", ")
         : noms.slice(0, 4).join(", ") + " et " + (noms.length - 4) + " autre" + accord(noms.length - 4))
      : "toute la classe";
    var message = "Envoyer ce message à " + nombre + " élève" + accord(nombre) +
      " (" + qui + ") ?";
    if (window.confirm) return Promise.resolve(window.confirm(message));
    return Promise.resolve(true);
  };

  /* ---------------------------------------------------------------------
     3. Menu ⋮ : épingler / sourdine / archiver (préférences personnelles)
     --------------------------------------------------------------------- */
  function poster(action) {
    if (!API_PREFS) return Promise.reject(new Error("indisponible"));
    return fetch(API_PREFS, {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf(),
                 "X-Requested-With": "XMLHttpRequest" },
      body: JSON.stringify({ room: room, action: action, csrf_token: csrf() })
    }).then(function (r) { return r.json(); });
  }

  function libelle(action, actif) {
    var table = {
      mute: [["Réactiver les notifications"], ["Désactiver les notifications"]],
      pin: [["Désépingler la conversation"], ["Épingler la conversation"]],
      archive: [["Désarchiver la conversation"], ["Archiver la conversation"]]
    }[action];
    if (!table) return "";
    return actif ? table[0][0] : table[1][0];
  }

  if (menu) {
    menu.addEventListener("click", function (event) {
      var item = event.target.closest("[data-mz-action]");
      if (!item) return;
      var action = item.dataset.mzAction;
      if (action === "participants") {
        ouvrirPanneau();
        menu.removeAttribute("open");
        return;
      }
      if (action === "leave") {           // aucune adhésion à quitter : masqué
        menu.removeAttribute("open");
        return;
      }
      item.disabled = true;
      poster(action).then(function (data) {
        item.disabled = false;
        if (!data || !data.ok) throw new Error((data && data.error) || "refusé");
        var actif = action === "pin" ? data.pinned
                  : action === "mute" ? data.muted : data.archived;
        item.dataset.actif = actif ? "1" : "0";
        var span = item.querySelector("span");
        if (span) span.textContent = libelle(action, actif);
        var messages = {
          pin: actif ? "Conversation épinglée." : "Conversation désépinglée.",
          mute: actif ? "Notifications coupées pour cette conversation."
                      : "Notifications réactivées.",
          archive: actif ? "Conversation archivée." : "Conversation désarchivée."
        };
        toast(messages[action] || "Enregistré.");
        if (action === "pin" || action === "archive") {
          // Aucune page n'est rechargée : la conversation ouverte reste
          // ouverte. Le rangement de la liste suit tout de suite.
          appliquerRangement();
        }
      }).catch(function () {
        item.disabled = false;
        toast("Modification impossible. Réessayez.", true);
      });
    });
  }

  /* ---------------------------------------------------------------------
     3 bis. Rangement de la liste : épinglées en tête, archivées à part.
     Les deux viennent des préférences enregistrées côté serveur.
     --------------------------------------------------------------------- */
  var conteneur = document.getElementById("msgx-rooms");
  var prefs = {};

  function ligneDe(nomRoom) {
    if (!conteneur) return null;
    return conteneur.querySelector('.mz-room[data-room="' + nomRoom + '"]') ||
           conteneur.querySelector('.mz-room[href$="room=' + encodeURIComponent(nomRoom) + '"]');
  }

  function appliquerRangement() {
    if (!conteneur) return Promise.resolve();
    return fetch(API_PREFS || "", { credentials: "same-origin",
      headers: { "X-Requested-With": "XMLHttpRequest" } })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        prefs = (data && data.prefs) || {};
        // 1) on repart d'une liste propre
        var ancienGroupe = conteneur.querySelector(".mz-archived");
        if (ancienGroupe) {
          Array.prototype.forEach.call(ancienGroupe.querySelectorAll(".mz-room"), function (l) {
            conteneur.appendChild(l);
          });
          ancienGroupe.remove();
        }
        Array.prototype.forEach.call(conteneur.querySelectorAll(".mz-room"), function (l) {
          l.classList.remove("is-pinned");
          var marque = l.querySelector(".mz-pin-mark");
          if (marque) marque.remove();
        });

        var epinglees = [];
        var archivees = [];
        Object.keys(prefs).forEach(function (nomRoom) {
          var ligne = ligneDe(nomRoom);
          if (!ligne) return;
          if (prefs[nomRoom].pinned) {
            epinglees.push(ligne);
            ligne.classList.add("is-pinned");
            var top = ligne.querySelector(".mz-room-top") || ligne;
            var marque = document.createElement("span");
            marque.className = "mz-pin-mark";
            marque.title = "Conversation épinglée";
            marque.textContent = "\u{1F4CC}";
            top.insertBefore(marque, top.firstChild);
          }
          if (prefs[nomRoom].archived) archivees.push(ligne);
        });

        // 2) épinglées d'abord, dans l'ordre choisi
        epinglees.slice().reverse().forEach(function (ligne) {
          conteneur.insertBefore(ligne, conteneur.firstChild);
        });

        // 3) archivées repliées en bas
        if (archivees.length) {
          var groupe = document.createElement("details");
          groupe.className = "mz-archived";
          var resume = document.createElement("summary");
          resume.className = "mz-archived-btn";
          resume.textContent = "Archivées (" + archivees.length + ")";
          groupe.appendChild(resume);
          archivees.forEach(function (ligne) { groupe.appendChild(ligne); });
          conteneur.appendChild(groupe);
        }
      })
      .catch(function () { /* liste inchangée : rien n'est cassé */ });
  }

  appliquerRangement();

  /* ---------------------------------------------------------------------
     4. Filtre « Non lues » : s'ajoute aux filtres déjà gérés par chat.js
     --------------------------------------------------------------------- */
  var chipNonLues = document.querySelector('[data-filtre="non-lues"]');
  if (chipNonLues) {
    chipNonLues.addEventListener("click", function () {
      var lignes = document.querySelectorAll("#msgx-rooms .mz-room");
      Array.prototype.forEach.call(lignes, function (ligne) {
        var pastille = ligne.querySelector(".mz-badge, .mz-room-unread");
        var nonLu = pastille && pastille.textContent.trim() !== "";
        ligne.hidden = !nonLu;
      });
      var visible = Array.prototype.filter.call(lignes, function (l) { return !l.hidden; }).length;
      var vide = document.getElementById("msgx-noresult");
      if (vide) {
        vide.textContent = visible ? "" : "Aucune conversation non lue pour l'instant.";
        vide.hidden = visible > 0;
      }
    });
  }

  majCompteurSelection();
})();
