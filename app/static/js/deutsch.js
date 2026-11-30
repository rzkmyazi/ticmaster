/* ==========================================================================
   TIC MASTER — ALLER EN ALLEMAGNE 🇩🇪 (build 1.038.0)
   --------------------------------------------------------------------------
   Tout ce qui bouge dans le module. Aucune dépendance, aucun framework.

   Principe : le navigateur ne décide JAMAIS si une réponse est juste et
   n'invente aucune progression — il demande au serveur (/allemagne/api/…),
   puis affiche le résultat. Les états (chargement, erreur, confirmation)
   existent sur chaque action.

   Pages pilotées par `data-de-page` :
     accueil · dashboard · cours · aupair · lecon · vocabulaire · phrases ·
     ecoute · exercices · progression · parametres
   ========================================================================== */
(function () {
  "use strict";

  var racine = document.querySelector("[data-de-page]");
  if (!racine) return;                       // la carte de « Mon espace » n'a pas besoin de JS
  var page = racine.getAttribute("data-de-page");

  /* ------------------------------------------------------------------ */
  /* 1. Outils                                                          */
  /* ------------------------------------------------------------------ */
  function jeton() {
    var m = document.querySelector('meta[name="csrf-token"]');
    return m ? m.getAttribute("content") : "";
  }

  function appel(url, charge) {
    return fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": jeton() },
      body: JSON.stringify(Object.assign({ csrf_token: jeton() }, charge || {})),
      credentials: "same-origin"
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (d) {
        if (!r.ok) throw new Error(d && d.error ? d.error : "Le serveur a refusé la demande.");
        return d;
      });
    });
  }

  var toastEl = null, toastTimer = null;
  function confirmer(message, erreur) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "de-toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = message;
    toastEl.classList.toggle("de-toast--erreur", !!erreur);
    toastEl.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("is-visible"); }, 3200);
  }

  /* L'onglet actif reste visible quand la barre défile (tablette paysage) :
     on ne déplace que la barre, jamais la page. */
  var ongletActif = racine.querySelector(".de-onglet.is-active");
  if (ongletActif && ongletActif.parentElement) {
    var barre = ongletActif.parentElement;
    if (barre.scrollWidth > barre.clientWidth + 4) {
      barre.scrollLeft = Math.max(0, ongletActif.offsetLeft
        - (barre.clientWidth - ongletActif.offsetWidth) / 2);
    }
  }

  /* ------------------------------------------------------------------ */
  /* 2. Prononciation — voix allemande du système                       */
  /* ------------------------------------------------------------------ */
  var voixDispo = null;
  var synthese = window.speechSynthesis || null;
  var prefs = {
    voix: racine.getAttribute("data-voix") || "de-DE",
    vitesse: parseFloat(racine.getAttribute("data-vitesse") || "0.9") || 0.9
  };

  function choisirVoix() {
    if (!synthese) return null;
    var toutes = synthese.getVoices() || [];
    if (!toutes.length) return null;
    var langue = prefs.voix.toLowerCase();
    return toutes.find(function (v) { return (v.lang || "").toLowerCase() === langue; })
        || toutes.find(function (v) { return (v.lang || "").toLowerCase().indexOf("de") === 0; })
        || null;
  }
  if (synthese) {
    voixDispo = choisirVoix();
    synthese.onvoiceschanged = function () { voixDispo = choisirVoix(); };
  }

  function dire(texte, bouton) {
    if (!synthese) {
      confirmer("La lecture vocale n'est pas disponible sur cet appareil.", true);
      return;
    }
    try { synthese.cancel(); } catch (e) {}
    var u = new SpeechSynthesisUtterance(texte);
    u.lang = prefs.voix;
    u.rate = Math.max(0.5, Math.min(1.5, prefs.vitesse));
    if (voixDispo) u.voice = voixDispo;
    if (bouton) {
      bouton.classList.add("is-joue");
      u.onend = u.onerror = function () { bouton.classList.remove("is-joue"); };
    }
    synthese.speak(u);
  }

  // Tout élément portant data-dit est un vrai bouton d'écoute.
  racine.addEventListener("click", function (e) {
    var b = e.target.closest("[data-dit]");
    if (!b) return;
    e.preventDefault();
    dire(b.getAttribute("data-dit"), b);
  });

  // Si l'appareil n'a aucune voix, on le dit au lieu de laisser un bouton muet.
  if (!synthese) {
    Array.prototype.forEach.call(racine.querySelectorAll("[data-dit]"), function (b) {
      b.setAttribute("title", "Lecture vocale indisponible sur cet appareil");
    });
  }

  /* ------------------------------------------------------------------ */
  /* 3. Vocabulaire — flashcards                                        */
  /* ------------------------------------------------------------------ */
  if (page === "vocabulaire") {
    var paires = [];
    try { paires = JSON.parse(racine.querySelector("[data-de-mots]").textContent); } catch (e) { paires = []; }

    var iCourant = 0, retournee = false, ordre = [];
    var carte = document.querySelector("[data-de-flash]");
    var elDe = document.getElementById("de-flash-de");
    var elFr = document.getElementById("de-flash-fr");
    var elPron = document.getElementById("de-flash-pron");
    var elCompte = document.getElementById("de-flash-compte");
    var elBarre = document.getElementById("de-flash-barre");
    var zoneVide = document.getElementById("de-flash-vide");

    function melanger(n) {
      var t = [], i;
      for (i = 0; i < n; i++) t.push(i);
      for (i = n - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), tmp = t[i];
        t[i] = t[j]; t[j] = tmp;
      }
      return t;
    }

    function debut() {
      ordre = melanger(paires.length);
      iCourant = 0; retournee = false;
      if (!paires.length && zoneVide) {
        if (carte) carte.hidden = true;
        zoneVide.hidden = false;
        return;
      }
      dessiner();
    }

    function dessiner() {
      if (!paires.length) return;
      var p = paires[ordre[iCourant % paires.length]];
      elDe.textContent = p.de;
      elFr.textContent = retournee ? p.fr : "Appuie sur la carte pour voir le français";
      elPron.textContent = retournee ? "≈ " + p.pron : "";
      elCompte.textContent = ((iCourant % paires.length) + 1) + " / " + paires.length;
      if (elBarre) elBarre.style.width = Math.round(((iCourant % paires.length) / paires.length) * 100) + "%";
      carte.classList.toggle("is-retournee", retournee);
    }

    function suivante() {
      iCourant++;
      retournee = false;
      if (iCourant >= ordre.length) { ordre = melanger(paires.length); iCourant = 0; }
      dessiner();
    }

    if (carte) {
      carte.addEventListener("click", function () { retournee = !retournee; dessiner(); });
      carte.addEventListener("keydown", function (e) {
        if (e.key === " " || e.key === "Enter") { e.preventDefault(); retournee = !retournee; dessiner(); }
      });
    }

    Array.prototype.forEach.call(document.querySelectorAll("[data-de-reponse]"), function (b) {
      b.addEventListener("click", function () {
        if (!paires.length) return;
        var p = paires[ordre[iCourant % paires.length]];
        var reussi = b.getAttribute("data-de-reponse") === "su";
        b.disabled = true;
        appel("/allemagne/api/mot", { mot: p.de, reussi: reussi }).then(function (d) {
          b.disabled = false;
          if (reussi) {
            var carnet = document.getElementById("de-mots-carnet");
            if (carnet) carnet.textContent = d.mots;
            confirmer("Mot enregistré · +2 XP · " + d.mots + " mots dans ton carnet");
          }
          suivante();
        }).catch(function (err) {
          b.disabled = false;
          confirmer(err.message, true);
        });
      });
    });

    var bEcoute = document.querySelector("[data-de-ecouter]");
    if (bEcoute) {
      bEcoute.addEventListener("click", function () {
        if (!paires.length) return;
        dire(paires[ordre[iCourant % paires.length]].de, bEcoute);
      });
    }

    var reset = document.querySelector("[data-de-melanger]");
    if (reset) reset.addEventListener("click", function () { debut(); confirmer("Cartes remélangées"); });

    debut();
  }

  /* ------------------------------------------------------------------ */
  /* 4. Bibliothèque de phrases — favoris                              */
  /* ------------------------------------------------------------------ */
  if (page === "phrases") {
    racine.addEventListener("click", function (e) {
      var b = e.target.closest("[data-de-favori]");
      if (!b) return;
      e.preventDefault();
      var cle = b.getAttribute("data-de-favori");
      var ancien = b.getAttribute("aria-pressed") === "true";
      b.disabled = true;
      appel("/allemagne/api/favori", { phrase: cle }).then(function (d) {
        b.disabled = false;
        b.setAttribute("aria-pressed", d.favori ? "true" : "false");
        b.classList.toggle("is-favori", !!d.favori);
        b.querySelector("[data-de-coeur]").textContent = d.favori ? "❤️" : "🤍";
        b.setAttribute("title", d.favori ? "Retirer des favoris" : "Ajouter aux favoris");
        confirmer(d.favori ? "Phrase ajoutée à tes favoris (" + d.total + ")" : "Phrase retirée de tes favoris");
      }).catch(function (err) {
        b.disabled = false;
        b.setAttribute("aria-pressed", ancien ? "true" : "false");
        confirmer(err.message, true);
      });
    });

    var filtre = document.getElementById("de-filtre-favoris");
    if (filtre) {
      filtre.addEventListener("change", function () {
        var seulement = filtre.checked;
        var visibles = 0;
        Array.prototype.forEach.call(document.querySelectorAll("[data-de-phrase]"), function (c) {
          var garde = !seulement || c.querySelector("[data-de-favori][aria-pressed='true']");
          c.hidden = !garde;
          if (garde) visibles++;
        });
        var vide = document.getElementById("de-favoris-vide");
        if (vide) vide.hidden = visibles > 0;
      });
    }
  }

  /* ------------------------------------------------------------------ */
  /* 5. Leçon : quiz corrigé par le serveur, puis validation            */
  /* ------------------------------------------------------------------ */
  var exercices = Array.prototype.slice.call(document.querySelectorAll("[data-de-exercice]"));

  function lireReponse(bloc) {
    var type = bloc.getAttribute("data-type");
    if (type === "qcm") {
      var c = bloc.querySelector("input[type=radio]:checked");
      return c ? c.value : null;
    }
    var champ = bloc.querySelector("input[type=text], textarea");
    return champ ? champ.value : "";
  }

  function corriger(bloc) {
    var id = bloc.getAttribute("data-de-exercice");
    var reponse = lireReponse(bloc);
    if (reponse === null || (typeof reponse === "string" && !reponse.trim())) {
      confirmer("Choisis ou écris une réponse d'abord.", true);
      return Promise.resolve(false);
    }
    var bouton = bloc.querySelector("[data-de-verifier], [data-de-verifier-libre]");
    var verdict = bloc.querySelector("[data-de-verdict]");
    if (bouton) { bouton.disabled = true; bouton.textContent = "Vérification…"; }
    if (verdict) { verdict.hidden = false; verdict.className = "de-verdict"; verdict.innerHTML = '<span class="de-chargement"></span> Correction en cours…'; }

    return appel("/allemagne/api/exercice", { id: id, reponse: reponse }).then(function (d) {
      bloc.setAttribute("data-juste", d.juste ? "1" : "0");
      if (verdict) {
        verdict.className = "de-verdict " + (d.juste ? "de-verdict--juste" : "de-verdict--faux");
        verdict.innerHTML = (d.juste ? "✅ <strong>Richtig !</strong> " : "❌ <strong>Pas encore.</strong> ")
          + "Réponse attendue : <strong>" + echapper(d.attendu) + "</strong>"
          + (d.explication ? " — " + echapper(d.explication) : "");
      }
      Array.prototype.forEach.call(bloc.querySelectorAll(".de-choix-item, .de-saisie"), function (el) {
        el.classList.remove("is-juste", "is-faux");
      });
      if (d.juste) {
        var cible = bloc.querySelector("input[type=radio]:checked") || bloc.querySelector(".de-saisie");
        if (cible) cible.closest(".de-choix-item") ? cible.closest(".de-choix-item").classList.add("is-juste")
                                                   : cible.classList.add("is-juste");
      }
      if (bouton) { bouton.disabled = false; bouton.textContent = d.juste ? "Vérifié ✓" : "Réessayer"; }
      majScore();
      return d.juste;
    }).catch(function (err) {
      if (verdict) { verdict.className = "de-verdict de-verdict--faux"; verdict.textContent = err.message; }
      if (bouton) { bouton.disabled = false; bouton.textContent = "Vérifier"; }
      return false;
    });
  }

  function pluriel(n, singulier, pluriel_mot) {
    return n > 1 ? (pluriel_mot || singulier + "s") : singulier;
  }

  function echapper(t) {
    var d = document.createElement("div");
    d.textContent = t == null ? "" : String(t);
    return d.innerHTML;
  }

  var elScore = document.getElementById("de-score");
  function majScore() {
    if (!exercices.length || !elScore) return 0;
    var justes = exercices.filter(function (b) { return b.getAttribute("data-juste") === "1"; }).length;
    elScore.textContent = justes + " / " + exercices.length;
    return Math.round((justes / exercices.length) * 100);
  }

  if (exercices.length) {
    exercices.forEach(function (bloc) {
      var b = bloc.querySelector("[data-de-verifier]");
      if (b) b.addEventListener("click", function () { corriger(bloc); });
    });
    majScore();
  }

  /* Envoi du score de la leçon (page « lecon » uniquement) */
  var boutonFin = document.querySelector("[data-de-terminer]");
  if (boutonFin) {
    boutonFin.addEventListener("click", function () {
      var cle = boutonFin.getAttribute("data-de-terminer");
      var score = majScore();
      if (exercices.length && document.querySelectorAll("[data-de-exercice][data-juste]").length < exercices.length) {
        if (!window.confirm("Certaines questions ne sont pas encore vérifiées. Terminer la leçon quand même ?")) return;
      }
      boutonFin.disabled = true;
      var libelle = boutonFin.innerHTML;
      boutonFin.innerHTML = '<span class="de-chargement"></span> Enregistrement…';

      // Les mots de la leçon rejoignent le carnet, une seule fois par envoi.
      var mots = [];
      try { mots = JSON.parse(boutonFin.getAttribute("data-mots") || "[]"); } catch (e) { mots = []; }

      appel("/allemagne/api/lecon/" + encodeURIComponent(cle) + "/terminer", { score: score, mots: mots })
        .then(function (d) {
          boutonFin.innerHTML = libelle;
          boutonFin.disabled = false;
          confirmer("Leçon enregistrée · " + d.gagne + " XP · série de " + d.serie
            + " " + pluriel(d.serie, "jour"));
          var panneau = document.getElementById("de-fin-panneau");
          if (panneau) {
            panneau.hidden = false;
            var s = document.getElementById("de-fin-score");
            if (s) s.textContent = d.score + " %";
            var x = document.getElementById("de-fin-xp");
            if (x) x.textContent = d.xp;
            var g = document.getElementById("de-fin-global");
            if (g) g.textContent = d.faites + " " + pluriel(d.faites, "leçon")
              + " · " + d.part_globale + " % du parcours";
            var lien = document.getElementById("de-fin-suivante");
            if (lien) {
              if (d.suivante) lien.href = "/allemagne/lecon/" + d.suivante;
              else lien.hidden = true;
            }
            panneau.scrollIntoView({ behavior: "smooth", block: "center" });
          }
        })
        .catch(function (err) {
          boutonFin.innerHTML = libelle;
          boutonFin.disabled = false;
          confirmer(err.message, true);
        });
    });
  }

  /* Banque d'exercices libre */
  var banque = document.querySelectorAll("[data-de-exercice][data-libre]");
  if (banque.length) {
    var elLibre = document.getElementById("de-libre-score");
    var filtreNiveau = document.getElementById("de-filtre-niveau");
    if (filtreNiveau) {
      filtreNiveau.addEventListener("change", function () {
        var v = filtreNiveau.value;
        Array.prototype.forEach.call(document.querySelectorAll("[data-de-niveau-bloc]"), function (b) {
          b.hidden = !!v && b.getAttribute("data-de-niveau-bloc") !== v;
        });
      });
    }
    racine.addEventListener("click", function (e) {
      var b = e.target.closest("[data-de-verifier-libre]");
      if (!b) return;
      var bloc = b.closest("[data-de-exercice]");
      corriger(bloc).then(function () {
        if (!elLibre) return;
        var tous = document.querySelectorAll("[data-de-exercice][data-libre]");
        var justes = document.querySelectorAll("[data-de-exercice][data-libre][data-juste='1']").length;
        elLibre.textContent = justes + " / " + tous.length;
      });
    });
  }

  /* Bascule générique : traduction d'une phrase, transcription d'un dialogue */
  racine.addEventListener("click", function (e) {
    var b = e.target.closest("[data-de-voir-fr], [data-de-voir-transcript]");
    if (!b) return;
    e.preventDefault();
    var cible = document.getElementById(b.getAttribute("data-de-voir-fr")
                                     || b.getAttribute("data-de-voir-transcript"));
    if (!cible) return;
    cible.hidden = !cible.hidden;
    b.setAttribute("aria-expanded", cible.hidden ? "false" : "true");
  });

  /* ------------------------------------------------------------------ */
  /* 5 bis. Expression orale — chronomètre d'entraînement               */
  /* ------------------------------------------------------------------ */
  var oralDemarrer = document.querySelector("[data-de-oral='start']");
  if (oralDemarrer) {
    var oralStop = document.querySelector("[data-de-oral='stop']");
    var oralEtat = document.getElementById("de-oral-etat");
    var oralBloc = document.getElementById("de-oral-barre-bloc");
    var oralBarre = document.getElementById("de-oral-barre");
    var duree = 30, restant = duree, minuteur = null;

    function afficherOral() {
      if (oralBarre) oralBarre.style.width = Math.round(((duree - restant) / duree) * 100) + "%";
      if (oralEtat) {
        if (restant > 0) {
          oralEtat.textContent = "Parle maintenant — " + restant + " seconde"
            + (restant > 1 ? "s restantes." : " restante.");
        } else {
          oralEtat.textContent = "Temps écoulé. Coche ce que tu as réussi, puis recommence "
            + "pour gagner en fluidité.";
        }
      }
    }

    function arreterOral() {
      if (minuteur) { clearInterval(minuteur); minuteur = null; }
      oralDemarrer.hidden = false;
      if (oralStop) oralStop.hidden = true;
    }

    oralDemarrer.addEventListener("click", function () {
      restant = duree;
      oralDemarrer.hidden = true;
      if (oralStop) oralStop.hidden = false;
      if (oralBloc) oralBloc.hidden = false;
      afficherOral();
      if (minuteur) clearInterval(minuteur);
      minuteur = setInterval(function () {
        restant -= 1;
        afficherOral();
        if (restant <= 0) arreterOral();
      }, 1000);
    });

    if (oralStop) {
      oralStop.addEventListener("click", function () {
        arreterOral();
        if (oralEtat) oralEtat.textContent = "Entraînement arrêté. Relance quand tu veux.";
      });
    }
  }

  /* ------------------------------------------------------------------ */
  /* 6. Paramètres — aperçu de la voix                                  */
  /* ------------------------------------------------------------------ */
  if (page === "parametres") {
    var apercu = document.querySelector("[data-de-apercu-voix]");
    if (apercu) {
      apercu.addEventListener("click", function () {
        dire("Guten Tag! Ich heiße Anna. Ich möchte als Au-pair nach Deutschland gehen.", apercu);
      });
    }
    var curseur = document.getElementById("de-vitesse");
    var etiquette = document.getElementById("de-vitesse-val");
    if (curseur && etiquette) {
      curseur.addEventListener("input", function () {
        etiquette.textContent = parseFloat(curseur.value).toFixed(1) + "×";
        prefs.vitesse = parseFloat(curseur.value) || 0.9;
      });
    }
  }

  /* ------------------------------------------------------------------ */
  /* 7. Compréhension orale — lecture d'un dialogue complet             */
  /* ------------------------------------------------------------------ */
  if (page === "ecoute") {
    racine.addEventListener("click", function (e) {
      var b = e.target.closest("[data-de-dialogue]");
      if (!b) return;
      e.preventDefault();
      var bloc = document.getElementById(b.getAttribute("data-de-dialogue"));
      if (!bloc) return;
      var lignes = Array.prototype.map.call(bloc.querySelectorAll("[data-de-ligne]"), function (l) {
        return l.getAttribute("data-de-ligne");
      });
      if (!synthese || !lignes.length) return;
      try { synthese.cancel(); } catch (err) {}
      lignes.forEach(function (texte, i) {
        var u = new SpeechSynthesisUtterance(texte);
        u.lang = prefs.voix;
        u.rate = Math.max(0.5, Math.min(1.5, prefs.vitesse));
        if (voixDispo) u.voice = voixDispo;
        if (i === 0) u.onstart = function () { b.classList.add("is-joue"); };
        if (i === lignes.length - 1) u.onend = function () { b.classList.remove("is-joue"); };
        synthese.speak(u);
      });
    });
  }

  /* ------------------------------------------------------------------ */
  /* 8. Visa & démarches — pièces cochées et calendrier réel            */
  /* ------------------------------------------------------------------ */
  if (page === "demarches") {
    /* 8a. La liste des pièces se souvient d'elle-même (localStorage) :
       on peut fermer l'onglet et revenir, le dossier reste à jour. */
    var liste = racine.querySelector("[data-de-checklist]");
    if (liste) {
      var cleStockage = "de-dossier-" + (liste.getAttribute("data-de-checklist") || "visa");
      var cases = Array.prototype.slice.call(liste.querySelectorAll("input[type=checkbox]"));
      var compte = document.getElementById("de-check-compte");
      var total = cases.length;

      function majCompte() {
        var faites = cases.filter(function (c) { return c.checked; }).length;
        if (compte) {
          compte.textContent = faites + " / " + total + " pièces prêtes"
            + (faites === total ? " — dossier complet 🎉" : "");
        }
        // Build 1.042.4 : la barre de progression suit le compteur.
        var barre = document.getElementById("de-check-barre-fill");
        if (barre) barre.style.width = (total ? Math.round(100 * faites / total) : 0) + "%";
      }

      function lire() {
        try {
          var brut = window.localStorage.getItem(cleStockage);
          return brut ? JSON.parse(brut) : [];
        } catch (e) { return []; }
      }

      function ecrire() {
        try {
          window.localStorage.setItem(cleStockage, JSON.stringify(
            cases.filter(function (c) { return c.checked; }).map(function (c) { return c.value; })
          ));
        } catch (e) { /* mode privé : le coche reste en mémoire de la page */ }
      }

      var gardees = lire();
      cases.forEach(function (c) { c.checked = gardees.indexOf(c.value) !== -1; });
      majCompte();

      liste.addEventListener("change", function (e) {
        if (!e.target.matches("input[type=checkbox]")) return;
        majCompte();
        ecrire();
      });

      var bouton = racine.querySelector("[data-de-check-reset]");
      if (bouton) {
        bouton.addEventListener("click", function () {
          cases.forEach(function (c) { c.checked = false; });
          majCompte();
          ecrire();
          confirmer("Liste réinitialisée.");
        });
      }
    }

    /* 8b. Le calendrier : on demande le calcul au serveur (les durées
       vérifiées vivent là-bas, jamais dans le navigateur). */
    var champDepart = document.getElementById("de-depart");
    var champRdv = document.getElementById("de-rdv");
    var zoneEtat = document.getElementById("de-calendrier-etat");
    var zoneJalons = document.getElementById("de-calendrier-texte");
    var minuteur = null;

    var LIBELLE_ETAT = {
      retard: "à rattraper",
      maintenant: "à faire maintenant",
      bientot: "bientôt",
      a_venir: "à venir"
    };

    function afficherCalendrier() {
      if (!champDepart || !zoneJalons) return;
      var depart = champDepart.value;
      if (!depart) return;
      var url = "/allemagne/api/calendrier?depart=" + encodeURIComponent(depart);
      if (champRdv && champRdv.value) {
        url += "&rdv=" + encodeURIComponent(champRdv.value);
      }
      if (zoneEtat) zoneEtat.textContent = "Calcul du calendrier…";

      fetch(url, { credentials: "same-origin", headers: { "Accept": "application/json" } })
        .then(function (r) {
          return r.json().catch(function () { return {}; }).then(function (d) {
            if (!r.ok || !d.ok) throw new Error(d && d.error ? d.error : "Calcul impossible.");
            return d;
          });
        })
        .then(function (d) {
          if (zoneEtat) {
            /* La phrase vient du serveur : la page et le calendrier ne peuvent
               pas raconter deux vérités différentes. */
            zoneEtat.textContent = d.message || ("Départ dans " + d.semaines + " semaines.");
          }
          if (!zoneJalons) return;
          zoneJalons.textContent = "";
          d.etapes.forEach(function (j) {
            var ligne = document.createElement("div");
            ligne.className = "de-jalon de-jalon--statique";
            ligne.setAttribute("data-etat", j.etat);
            var puce = document.createElement("span");
            puce.className = "de-jalon-puce";
            puce.setAttribute("aria-hidden", "true");
            var corps = document.createElement("div");
            var nom = document.createElement("strong");
            nom.textContent = j.libelle;
            var quand = document.createElement("span");
            quand.className = "de-jalon-quand";
            if (j.etat === "retard") {
              quand.textContent = "à rattraper · la fenêtre recommandée est passée";
            } else if (j.reste_min <= 0) {
              quand.textContent = "commencée · il reste " + j.reste + " semaines pour la finir";
            } else {
              quand.textContent = "à commencer dans " + j.reste_min + " semaines · "
                + j.reste + " semaines de marge";
            }
            corps.appendChild(nom);
            corps.appendChild(quand);
            ligne.appendChild(puce);
            ligne.appendChild(corps);
            zoneJalons.appendChild(ligne);
          });
        })
        .catch(function (err) {
          if (zoneEtat) zoneEtat.textContent = err.message || "Calcul impossible.";
        });
    }

    function programme() {
      clearTimeout(minuteur);
      minuteur = setTimeout(afficherCalendrier, 250);
    }
    if (champDepart) champDepart.addEventListener("change", programme);
    if (champRdv) champRdv.addEventListener("change", programme);
  }

  // --- Build 1.042.4 : les scénarios de date proposent leurs dates ----------
  // Un clic remplit le champ, la personne garde la main : rien n'est envoyé
  // sans qu'elle ait validé « Enregistrer mon cap ».
  document.querySelectorAll("[data-cap-semaines]").forEach(function (bouton) {
    bouton.addEventListener("click", function () {
      var champ = document.getElementById("de-depart");
      if (!champ) return;
      champ.value = bouton.dataset.capDate || "";
      champ.focus();
      champ.scrollIntoView({ block: "center", behavior: "smooth" });
    });
  });


  /* ------------------------------------------------------------------ */
  /* 12. Le nombre de pièces prêtes, visible sur TOUTES les pages       */
  /* ------------------------------------------------------------------ */
  /* Il est lu dans la même mémoire locale que les cases cochées : rien
     n'est inventé, et une personne qui revient le lendemain retrouve son
     avancement affiché dans la navigation. */
  (function () {
    var pastilles = document.querySelectorAll("[data-de-pieces-pastille]");
    if (!pastilles.length) return;
    try {
      var brut = window.localStorage.getItem("de-dossier-dossier-visa");
      var gardees = brut ? JSON.parse(brut) : [];
      if (gardees && gardees.length) {
        pastilles.forEach(function (p) {
          p.textContent = gardees.length;
          p.hidden = false;
          p.title = gardees.length + " pièce(s) du dossier déjà prête(s)";
        });
      }
    } catch (e) { /* mode privé : on n'affiche simplement rien */ }
  })();

})();
