/* ==========================================================================
   TIC MASTER — ASSISTANTE « Aupairworld Mada » 🇩🇪 (build 1.041.6)
   --------------------------------------------------------------------------
   Deux usages, un seul fichier :

   1. le widget flottant [data-assistante], présent sur toutes les pages de
      l'espace (il charge son propre HTML au premier clic) ;
   2. la page /allemagne/assistante, avec sa conversation complète
      ([data-de-chat], rendu côté serveur).

   Principe : le navigateur ne répond jamais lui-même. Il envoie la question à
   /allemagne/api/assistante, affiche la réponse telle qu'elle arrive, et gère
   les états (chargement, erreur, saisie vide). Aucune réponse n'est écrite en
   dur ici — c'est ce qui garantit que la page et le widget disent la même
   chose.
   ========================================================================== */
(function () {
  "use strict";

  /* ------------------------------------------------------------------ */
  /* 0. Outils partagés                                                  */
  /* ------------------------------------------------------------------ */
  function jeton() {
    var m = document.querySelector('meta[name="csrf-token"]');
    return m ? m.getAttribute("content") : "";
  }

  /* Le serveur renvoie du texte très légèrement balisé : **gras** et retours
     à la ligne. On le convertit sans jamais injecter de HTML arbitraire. */
  function versHtml(texte) {
    var propre = String(texte || "")
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    return propre
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\n{2,}/g, "</p><p>")
      .replace(/\n/g, "<br>")
      .replace(/^/, "<p>").replace(/$/, "</p>");
  }

  function demander(url, question) {
    return fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": jeton(),
                 "Accept": "application/json" },
      credentials: "same-origin",
      body: JSON.stringify({ question: question, csrf_token: jeton() })
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) {
        if (!r.ok) throw new Error(d && d.error ? d.error : "L'assistante n'a pas pu répondre.");
        return d;
      });
    });
  }

  /* ------------------------------------------------------------------ */
  /* 1. La page /allemagne/assistante                                    */
  /* ------------------------------------------------------------------ */
  function pageAssistante(cadre) {
    var fil = cadre.querySelector("[data-de-fil]");
    var form = cadre.querySelector("[data-de-form]");
    var champ = cadre.querySelector("[data-de-champ]");
    var bouton = cadre.querySelector("[data-de-envoyer]");
    var zoneSuggestions = cadre.querySelector("[data-de-suggestions]");
    var url = cadre.getAttribute("data-url");
    var occupe = false;

    if (!fil || !form || !champ || !url) return;

    /* Le message d'accueil est posé par le gabarit, en texte brut : on le
       convertit ici pour que le gras s'affiche sans jamais injecter de HTML. */
    var accueilEl = fil.querySelector("[data-de-accueil]");
    if (accueilEl) {
      var corpsAccueil = accueilEl.querySelector(".de-msg-bulle");
      if (corpsAccueil) corpsAccueil.innerHTML = versHtml(accueilEl.getAttribute("data-de-accueil"));
    }

    function defiler() {
      fil.scrollTop = fil.scrollHeight;
    }

    function bulle(qui, contenu, classes) {
      var ligne = document.createElement("div");
      ligne.className = "de-msg de-msg--" + qui + (classes ? " " + classes : "");
      if (qui === "bot") {
        var av = document.createElement("span");
        av.className = "de-msg-avatar";
        av.setAttribute("aria-hidden", "true");
        av.textContent = "🦘";
        ligne.appendChild(av);
      }
      var corps = document.createElement("div");
      corps.className = "de-msg-bulle";
      if (classes === "de-msg--charge") {
        corps.innerHTML = '<span class="de-chargement" aria-hidden="true"></span> '
          + "<span>Je cherche dans mes fiches…</span>";
      } else {
        corps.innerHTML = contenu;
      }
      ligne.appendChild(corps);
      fil.appendChild(ligne);
      defiler();
      return ligne;
    }

    function afficherSources(sources) {
      if (!sources || !sources.length) return;
      var bloc = document.createElement("p");
      bloc.className = "de-msg-source";
      bloc.textContent = "Source : " + sources.map(function (s) { return s.nom; }).join(" · ");
      fil.lastElementChild.querySelector(".de-msg-bulle").appendChild(bloc);
    }

    function afficherSuggestions(liste) {
      if (!zoneSuggestions) return;
      while (zoneSuggestions.firstChild) zoneSuggestions.removeChild(zoneSuggestions.firstChild);
      (liste || []).slice(0, 3).forEach(function (q) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "de-puce-suggestion";
        b.setAttribute("data-de-suggestion", q);
        b.textContent = q;
        zoneSuggestions.appendChild(b);
      });
    }

    function poser(question) {
      question = (question || "").trim();
      if (!question || occupe) return;
      occupe = true;
      if (bouton) bouton.disabled = true;
      bulle("moi", versHtml(question));
      champ.value = "";
      var attente = bulle("bot", "", "de-msg--charge");

      demander(url, question).then(function (d) {
        attente.remove();
        bulle("bot", versHtml(d.texte), d.reponse ? "" : "de-msg--sans");
        afficherSources(d.sources);
        afficherSuggestions(d.suggestions);
      }).catch(function (err) {
        attente.remove();
        bulle("bot", versHtml("Je n'ai pas pu répondre : " + err.message
          + " Réessaie dans un instant."), "de-msg--sans");
      }).then(function () {
        occupe = false;
        if (bouton) bouton.disabled = false;
        champ.focus();
      });
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      poser(champ.value);
    });

    /* Les suggestions existent à deux endroits : sous la conversation et dans
       la grille « Ce qu'on me demande le plus ». On délègue au document pour
       toutes les attraper, y compris celles ajoutées après coup. */
    document.addEventListener("click", function (e) {
      var b = e.target.closest("[data-de-suggestion]");
      if (!b) return;
      e.preventDefault();
      var q = b.getAttribute("data-de-suggestion");
      if (champ) champ.value = q;
      poser(q);
      cadre.scrollIntoView({ behavior: "smooth", block: "start" });
    });

    defiler();
    if (champ) champ.focus({ preventScroll: true });
  }

  /* ------------------------------------------------------------------ */
  /* 2. Le widget flottant, sur toutes les pages de l'espace            */
  /* ------------------------------------------------------------------ */
  function widget(racine) {
    var url = racine.getAttribute("data-url");
    var bouton = racine.querySelector("[data-assistante-bouton]");
    var panneau = racine.querySelector("[data-assistante-panneau]");
    var fil = racine.querySelector("[data-assistante-fil]");
    var form = racine.querySelector("[data-assistante-form]");
    var champ = racine.querySelector("[data-assistante-champ]");
    var ouvrir = false;
    var premier = true;
    var occupe = false;

    if (!bouton || !panneau || !fil || !form || !champ || !url) return;

    function bascule(etat) {
      ouvrir = etat;
      panneau.hidden = !etat;
      bouton.setAttribute("aria-expanded", etat ? "true" : "false");
      racine.classList.toggle("is-ouvert", etat);
      if (etat && premier) {
        premier = false;
        var accueil = racine.getAttribute("data-accueil") || "";
        bulle("bot", versHtml(accueil));
      }
      if (etat) {
        setTimeout(function () { champ.focus(); }, 60);
      }
    }

    function bulle(qui, contenu) {
      var ligne = document.createElement("div");
      ligne.className = "de-msg de-msg--" + qui;
      var corps = document.createElement("div");
      corps.className = "de-msg-bulle";
      corps.innerHTML = contenu;
      ligne.appendChild(corps);
      fil.appendChild(ligne);
      fil.scrollTop = fil.scrollHeight;
      return ligne;
    }

    function poser(question) {
      question = (question || "").trim();
      if (!question || occupe) return;
      occupe = true;
      bulle("moi", versHtml(question));
      champ.value = "";
      var attente = bulle("bot",
        '<span class="de-chargement" aria-hidden="true"></span> Je cherche dans mes fiches…');
      demander(url, question).then(function (d) {
        attente.remove();
        bulle("bot", versHtml(d.texte));
      }).catch(function (err) {
        attente.remove();
        bulle("bot", versHtml("Réponse impossible pour le moment (" + err.message + ")."));
      }).then(function () {
        occupe = false;
        champ.focus();
      });
    }

    bouton.addEventListener("click", function () { bascule(!ouvrir); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && ouvrir) bascule(false);
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      poser(champ.value);
    });
    var fermer = racine.querySelector("[data-assistante-fermer]");
    if (fermer) fermer.addEventListener("click", function () { bascule(false); });
    racine.querySelectorAll("[data-assistante-suggestion]").forEach(function (b) {
      b.addEventListener("click", function () { poser(b.getAttribute("data-assistante-suggestion")); });
    });
  }

  /* ------------------------------------------------------------------ */
  /* 3. Branchement                                                      */
  /* ------------------------------------------------------------------ */
  function demarrer() {
    var page = document.querySelector("[data-de-chat]");
    if (page) pageAssistante(page);
    var w = document.querySelector("[data-assistante]");
    if (w) widget(w);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", demarrer);
  } else {
    demarrer();
  }
})();
