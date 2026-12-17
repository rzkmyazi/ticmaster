/* ==========================================================================
   PARCOURS A1 — comportements de page (build 1.056.0)
   --------------------------------------------------------------------------
   Deux responsabilités, et rien d'autre :
     1. la correction d'un exercice — l'envoi au serveur, l'affichage expliqué,
        la possibilité de refaire uniquement les questions ratées ;
     2. le marquage d'une leçon comme terminée, et les favoris de vocabulaire.

   Les bonnes réponses ne sont jamais dans le HTML : elles arrivent du serveur
   après l'envoi, et l'élément <p class="a2-feedback"> ne les affiche qu'à ce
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
    var form = document.querySelector(".a2-form");
    if (!form) return;

    var cle = form.getAttribute("data-cle");
    var questions = Array.prototype.slice.call(
      document.querySelectorAll(".a2-question"));
    var bouton = document.getElementById("a2-envoyer");
    var refaire = document.getElementById("a2-refaire");
    var scoreEl = document.getElementById("a2-score");
    var dejaEnvoye = false;

    function reponses() {
      return questions.map(function (fs) {
        var i = fs.getAttribute("data-index");
        var coche = fs.querySelector('input[type=radio]:checked');
        if (coche) return parseInt(coche.value, 10);
        var champ = fs.querySelector(".a2-saisie");
        return champ ? champ.value : "";
      });
    }

    function afficherFeedback(fs, d) {
      var p = fs.querySelector(".a2-feedback");
      fs.classList.remove("est-juste", "est-faux");
      fs.classList.add(d.juste ? "est-juste" : "est-faux");
      p.hidden = false;
      p.innerHTML =
        '<span class="a2-fb-marque">' + (d.juste ? "✓ Juste" : "✗ Incorrect") + "</span>" +
        (d.juste ? "" :
          '<span class="a2-fb-bonne">Bonne réponse : <strong>' +
          echapper(d.bonne_texte) + "</strong></span>") +
        (d.explication ?
          '<span class="a2-fb-expl">' + echapper(d.explication) + "</span>" : "") +
        (d.modele ?
          '<span class="a2-fb-modele">Modèle : <strong>' +
          echapper(d.modele) + "</strong>" + (d.indicatif ?
          ' <em>(correction indicatif — relis ton texte)</em>' : "") +
          "</span>" : "");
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

      poster("/allemagne/a2/api/exercice/" + encodeURIComponent(cle) + "/corriger",
        { reponses: reponses() })
        .then(function (r) {
          (r.detail || []).forEach(function (d) {
            var fs = questions[d.index];
            if (fs) afficherFeedback(fs, d);
          });
          scoreEl.hidden = false;
          scoreEl.className = "a2-score " + (r.reussite ? "est-reussi" : "est-rate");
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
          var premier = document.querySelector(".a2-question.est-faux");
          if (premier) premier.scrollIntoView({ behavior: "smooth", block: "center" });
        })
        .catch(function () {
          bouton.disabled = false;
          bouton.textContent = "Réessayer la vérification";
          scoreEl.hidden = false;
          scoreEl.className = "a2-score est-rate";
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
          var p = fs.querySelector(".a2-feedback");
          if (p) { p.hidden = true; p.innerHTML = ""; }
          var champ = fs.querySelector(".a2-saisie");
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
        var premier = document.querySelector(".a2-question");
        if (premier) premier.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
  }

  /* ----------------------------------------------------------------------
     LEÇON — marquer comme terminée
     ---------------------------------------------------------------------- */
  function initTerminer() {
    var b = document.getElementById("a2-terminer");
    if (!b) return;
    b.addEventListener("click", function () {
      b.disabled = true;
      poster("/allemagne/a2/api/lecon/" + encodeURIComponent(b.getAttribute("data-cle")) + "/terminer", {})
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
    Array.prototype.forEach.call(document.querySelectorAll(".a2-fav"), function (b) {
      b.addEventListener("click", function () {
        poster("/allemagne/a2/api/favori", {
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

  /* ----------------------------------------------------------------------
     ÉVALUATION — quatre compétences, une seule envoi
     ---------------------------------------------------------------------- */
  function initEvaluation() {
    var form = document.querySelector(".a2-form[data-evaluation]");
    if (!form) return;

    var cle = form.getAttribute("data-cle");
    var bloc = document.querySelector(".a2-exo[data-evaluation]");
    var questions = Array.prototype.slice.call(
      form.querySelectorAll(".a2-question"));
    var bouton = document.getElementById("a2-envoyer");
    var refaire = document.getElementById("a2-refaire");
    var scoreEl = document.getElementById("a2-score");
    var dejaEnvoye = false;

    function reponses() {
      var sortie = {};
      questions.forEach(function (fs) {
        var comp = fs.getAttribute("data-competence");
        var i = fs.getAttribute("data-index");
        if (!sortie[comp]) sortie[comp] = [];
        var coche = fs.querySelector('input[type=radio]:checked');
        if (coche) {
          sortie[comp][i] = parseInt(coche.value, 10);
        } else {
          var champ = fs.querySelector(".a2-saisie");
          sortie[comp][i] = champ ? champ.value : "";
        }
      });
      return sortie;
    }

    function cible(d) {
      var comp = null;
      questions.forEach(function (fs) {
        if (fs.getAttribute("data-competence") === d.competence) comp = fs;
      });
      return comp;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (dejaEnvoye) return;
      bouton.disabled = true;
      bouton.textContent = "Correction en cours…";
      poster("/allemagne/a2/api/evaluation/" + encodeURIComponent(cle) + "/corriger",
        { reponses: reponses() })
        .then(function (r) {
          (r.detail || []).forEach(function (partie) {
            (partie.detail || []).forEach(function (d) {
              var fs = null;
              questions.forEach(function (f) {
                if (f.getAttribute("data-competence") === partie.competence &&
                    f.getAttribute("data-index") === String(d.index)) fs = f;
              });
              if (!fs) return;
              fs.classList.remove("est-juste", "est-faux");
              fs.classList.add(d.juste ? "est-juste" : "est-faux");
              var p = fs.querySelector(".a2-feedback");
              p.hidden = false;
              p.innerHTML =
                '<span class="a2-fb-marque">' + (d.juste ? "✓ Juste" : "✗ Incorrect") + "</span>" +
                (d.juste ? "" :
                  '<span class="a2-fb-bonne">Bonne réponse : <strong>' +
                  echapper(d.bonne_texte) + "</strong></span>") +
                (d.explication ?
                  '<span class="a2-fb-expl">' + echapper(d.explication) + "</span>" : "") +
                (d.modele ?
                  '<span class="a2-fb-modele">Modèle : <strong>' +
                  echapper(d.modele) + "</strong></span>" : "");
            });
          });
          scoreEl.hidden = false;
          scoreEl.className = "a2-score " + (r.reussite ? "est-reussi" : "est-rate");
          scoreEl.innerHTML = "<strong>" + r.pourcentage + " %</strong>" +
            (r.reussite ? " — réussi" : " — à revoir (seuil " + r.seuil + " %)");
          dejaEnvoye = true;
          bouton.hidden = true;
          var premier = form.querySelector(".a2-question.est-faux");
          if (premier) premier.scrollIntoView({ behavior: "smooth", block: "center" });
        })
        .catch(function () {
          bouton.disabled = false;
          bouton.textContent = "Réessayer la vérification";
        });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initExercice();
    initEvaluation();
    initTerminer();
    initFavoris();
  });
})();
