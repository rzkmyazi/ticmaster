/* ==========================================================================
   PARCOURS A1 — comportements de page (build 1.056.0)
   --------------------------------------------------------------------------
   Deux responsabilités, et rien d'autre :
     1. la correction d'un exercice — l'envoi au serveur, l'affichage expliqué,
        la possibilité de refaire uniquement les questions ratées ;
     2. le marquage d'une leçon comme terminée, et les favoris de vocabulaire.

   Les bonnes réponses ne sont jamais dans le HTML : elles arrivent du serveur
   après l'envoi, et l'élément <p class="a1-feedback"> ne les affiche qu'à ce
   moment-là. Aucun code ici ne peut donc révéler une réponse à l'avance.
   ========================================================================== */
(function () {
  "use strict";

  function jeton() {
    var m = document.querySelector('meta[name="csrf-token"]');
    if (m) return m.getAttribute("content");
    var el = document.querySelector('input[name="csrf_token"]');
    return el ? el.value : "";
  }

  function poster(url, corps) {
    return fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRF-Token": jeton()
      },
      credentials: "same-origin",
      body: JSON.stringify(corps || {})
    }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    });
  }

  /* ----------------------------------------------------------------------
     EXERCICE — envoi, correction expliquée, reprise des erreurs
     ---------------------------------------------------------------------- */
  function initExercice() {
    var form = document.querySelector(".a1-form");
    if (!form) return;

    var cle = form.getAttribute("data-cle");
    var questions = Array.prototype.slice.call(
      document.querySelectorAll(".a1-question"));
    var bouton = document.getElementById("a1-envoyer");
    var refaire = document.getElementById("a1-refaire");
    var scoreEl = document.getElementById("a1-score");
    var dejaEnvoye = false;

    function reponses() {
      return questions.map(function (fs) {
        var i = fs.getAttribute("data-index");
        var coche = fs.querySelector('input[type=radio]:checked');
        if (coche) return parseInt(coche.value, 10);
        var champ = fs.querySelector(".a1-saisie");
        return champ ? champ.value : "";
      });
    }

    function afficherFeedback(fs, d) {
      var p = fs.querySelector(".a1-feedback");
      fs.classList.remove("est-juste", "est-faux");
      fs.classList.add(d.juste ? "est-juste" : "est-faux");
      p.hidden = false;
      p.innerHTML =
        '<span class="a1-fb-marque">' + (d.juste ? "✓ Juste" : "✗ Incorrect") + "</span>" +
        (d.juste ? "" :
          '<span class="a1-fb-bonne">Bonne réponse : <strong>' +
          echapper(d.bonne_texte) + "</strong></span>") +
        (d.explication ?
          '<span class="a1-fb-expl">' + echapper(d.explication) + "</span>" : "");
    }

    function echapper(t) {
      var d = document.createElement("div");
      d.textContent = t == null ? "" : String(t);
      return d.innerHTML;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (dejaEnvoye) return;
      bouton.disabled = true;
      bouton.textContent = "Correction en cours…";

      poster("/allemagne/a1/api/exercice/" + encodeURIComponent(cle) + "/corriger",
        { reponses: reponses() })
        .then(function (r) {
          (r.detail || []).forEach(function (d) {
            var fs = questions[d.index];
            if (fs) afficherFeedback(fs, d);
          });
          scoreEl.hidden = false;
          scoreEl.className = "a1-score " + (r.reussite ? "est-reussi" : "est-rate");
          scoreEl.innerHTML =
            "<strong>" + r.score + "/" + r.total + "</strong> · " + r.pourcentage + " %" +
            (r.reussite ? " — réussi" : " — à revoir (seuil " + r.seuil + " %)");
          dejaEnvoye = true;
          bouton.hidden = true;
          if (refaire) {
            var fautes = (r.detail || []).filter(function (d) { return !d.juste; });
            refaire.hidden = fautes.length === 0;
            refaire.setAttribute("data-fautes", JSON.stringify(fautes.map(function (d) {
              return d.index;
            })));
          }
          var premier = document.querySelector(".a1-question.est-faux");
          if (premier) premier.scrollIntoView({ behavior: "smooth", block: "center" });
        })
        .catch(function () {
          bouton.disabled = false;
          bouton.textContent = "Réessayer la vérification";
          scoreEl.hidden = false;
          scoreEl.className = "a1-score est-rate";
          scoreEl.textContent = "La correction n'a pas pu être enregistrée. Réessayez.";
        });
    });

    if (refaire) {
      refaire.addEventListener("click", function () {
        var indices = [];
        try { indices = JSON.parse(refaire.getAttribute("data-fautes") || "[]"); } catch (e) {}
        questions.forEach(function (fs) {
          var i = parseInt(fs.getAttribute("data-index"), 10);
          if (indices.indexOf(i) === -1) return;
          fs.classList.remove("est-juste", "est-faux");
          var p = fs.querySelector(".a1-feedback");
          if (p) { p.hidden = true; p.innerHTML = ""; }
          var champ = fs.querySelector(".a1-saisie");
          if (champ) champ.value = "";
          Array.prototype.forEach.call(
            fs.querySelectorAll('input[type=radio]'), function (r) { r.checked = false; });
        });
        dejaEnvoye = false;
        bouton.hidden = false;
        bouton.disabled = false;
        bouton.textContent = "Vérifier mes réponses";
        refaire.hidden = true;
        scoreEl.hidden = true;
        var premier = document.querySelector(".a1-question");
        if (premier) premier.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
  }

  /* ----------------------------------------------------------------------
     LEÇON — marquer comme terminée
     ---------------------------------------------------------------------- */
  function initTerminer() {
    var b = document.getElementById("a1-terminer");
    if (!b) return;
    b.addEventListener("click", function () {
      b.disabled = true;
      poster("/allemagne/a1/api/lecon/" + encodeURIComponent(b.getAttribute("data-cle")) + "/terminer", {})
        .then(function (r) {
          b.textContent = r.terminee ? "✓ Leçon terminée" :
            "Leçon lue — réussis un exercice pour la valider";
          b.classList.add(r.terminee ? "est-fini" : "est-lu");
        })
        .catch(function () {
          b.disabled = false;
          b.textContent = "Réessayer";
        });
    });
  }

  /* ----------------------------------------------------------------------
     Favoris de vocabulaire
     ---------------------------------------------------------------------- */
  function initFavoris() {
    Array.prototype.forEach.call(document.querySelectorAll(".a1-fav"), function (b) {
      b.addEventListener("click", function () {
        poster("/allemagne/a1/api/favori", {
          mot: b.getAttribute("data-mot"),
          traduction: b.getAttribute("data-fr"),
          exemple: b.getAttribute("data-ex"),
          lecon: b.getAttribute("data-lecon")
        }).then(function (r) {
          b.textContent = r.favori ? "★" : "☆";
          b.classList.toggle("est-favori", !!r.favori);
        }).catch(function () {});
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initExercice();
    initTerminer();
    initFavoris();
  });
})();
