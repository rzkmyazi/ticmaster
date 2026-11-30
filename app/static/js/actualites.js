/* ==========================================================================
   TIC MASTER — ACTUALITÉS 2.0
   V3.6 build 1.005.2 — comportements du réseau social éducatif
   Aupairworld MADA
   --------------------------------------------------------------------------
   Sommaire
     0.  Outils communs (réseau, verrous, messages)
     1.  Colonne droite / feuille mobile
     2.  Éditeur de publication
     3.  Filtres du fil sans rechargement
     4.  Défilement infini et nouvelles publications
     5.  Publication : réactions, commentaires, menus, partage, signalement
     6.  Lecteur de stories : horloge unique, pause centralisée, gestes
     7.  Création d'une story
     8.  Raccourcis clavier et préférences système

   RÈGLE ABSOLUE DU LECTEUR DE STORIES
   Une seule horloge, une seule fonction de pause, une seule fonction de
   reprise. Aucun chemin de code ne met la story en pause sans passer par
   pauseStory() ; aucun chemin ne la relance sans passer par reprendreStory().
   Un chien de garde vérifie en permanence qu'aucune pause n'est orpheline.
   ========================================================================== */
(function () {
  "use strict";

  var root = document.getElementById("actu");
  if (!root) return;

  var d = document;
  var TIC = window.TIC || {};
  var html = d.documentElement;

  /* ======================================================================== */
  /* 0. Outils communs                                                        */
  /* ======================================================================== */
  /* Le contexte par défaut est le document : le lecteur de stories et les
     fenêtres vivent en dehors de #actu, mais doivent être trouvés. */
  function q(sel, ctx) { return (ctx || d).querySelector(sel); }
  function qa(sel, ctx) {
    return Array.prototype.slice.call((ctx || root).querySelectorAll(sel));
  }
  function on(el, evt, fn, opts) { if (el) el.addEventListener(evt, fn, opts); }
  function attr(nom) { return root.getAttribute(nom) || ""; }
  function entier(valeur, defaut) {
    var n = parseInt(valeur, 10);
    return isNaN(n) ? defaut : n;
  }

  function jeton() {
    if (TIC.csrf) return TIC.csrf();
    var meta = q('meta[name="csrf-token"]');
    return meta ? meta.getAttribute("content") : "";
  }

  function message(texte, genre) {
    if (TIC.toast) { TIC.toast(texte, genre || "info"); return; }
    if (genre === "error" && window.console) window.console.warn(texte);
  }

  /** Construit l'adresse d'une route à partir du modèle laissé par le serveur
      (`/actualites/0/reagir` → `/actualites/12/reagir`). Aucune URL en dur. */
  function route(modele, id) {
    return String(modele || "").replace("/0/", "/" + id + "/");
  }

  /** Appel réseau unique : jeton de sécurité, JSON, erreurs lisibles. */
  function api(cible, options) {
    options = options || {};
    var entetes = options.headers || {};
    entetes["X-CSRF-Token"] = jeton();
    entetes["Accept"] = "application/json";
    var corps = options.body;
    if (options.json !== undefined) {
      entetes["Content-Type"] = "application/json";
      corps = JSON.stringify(options.json);
    }
    var demande = {
      method: options.method || (corps ? "POST" : "GET"),
      headers: entetes,
      credentials: "same-origin",
      cache: "no-store"
    };
    if (corps !== undefined && corps !== null) demande.body = corps;

    return fetch(cible, demande).then(function (reponse) {
      return reponse.text().then(function (texte) {
        var donnees = null;
        if (texte) { try { donnees = JSON.parse(texte); } catch (e) { donnees = null; } }
        if (!donnees) {
          var erreurVide = new Error(
            "Session expirée ou serveur indisponible. Rechargez la page.");
          erreurVide.status = reponse.status;
          throw erreurVide;
        }
        if (reponse.ok === false || donnees.ok === false) {
          var erreur = new Error(donnees.error || "L'action n'a pas abouti.");
          erreur.status = reponse.status;
          throw erreur;
        }
        return donnees;
      });
    }, function () {
      throw new Error("Connexion impossible. Vérifiez votre réseau.");
    });
  }

  /* Un seul envoi à la fois par action : plus de double publication, de double
     commentaire ni de double réaction. */
  var enCours = {};
  function verrou(cle) {
    if (enCours[cle]) return false;
    enCours[cle] = true;
    return true;
  }
  function liberer(cle) { enCours[cle] = false; }

  function compte(nombre, singulier, pluriel) {
    return nombre + " " + (nombre > 1 ? (pluriel || singulier + "s") : singulier);
  }

  var LIBELLES_REACTION = {
    like: "J'aime", love: "J'adore", haha: "Haha", wow: "Waouh",
    sad: "Triste", bravo: "Bravo", fist: "Poing", party: "Fête", angry: "Colère"
  };

  function svg(nom, taille) {
    return '<svg class="ic" width="' + (taille || 20) + '" height="' + (taille || 20) +
      '" aria-hidden="true"><use href="#i-' + nom + '"></use></svg>';
  }

  /* ======================================================================== */
  /* 1. Colonne droite : panneau latéral ou feuille mobile                    */
  /* ======================================================================== */
  var panneau = q("#act-right");
  var voile = q("#act-backdrop");
  var boutonDecouvrir = q("#act-discover");

  function feuille(ouvrir) {
    if (!panneau) return;
    panneau.classList.toggle("is-open", !!ouvrir);
    if (voile) voile.hidden = !ouvrir;
    if (boutonDecouvrir) boutonDecouvrir.setAttribute("aria-expanded", ouvrir ? "true" : "false");
    if (ouvrir) {
      var fermer = q("#act-sheet-close", panneau);
      if (fermer) fermer.focus({ preventScroll: true });
    }
  }
  on(boutonDecouvrir, "click", function () { feuille(true); });
  on(voile, "click", function () { feuille(false); });
  on(q("#act-sheet-close"), "click", function () { feuille(false); });

  /* ======================================================================== */
  /* 2. Éditeur de publication                                                */
  /* ======================================================================== */
  var modale = q("#act-modal");
  var modaleTitre = q("#act-modal-title");
  var modaleCorps = q("#act-modal-body");
  var compose = q("#act-compose-modal");
  var composeForm = q("#act-composer-form");
  var composeBody = q("#act-body");
  var composeLink = q("#act-link");
  var composeSubmit = q("#act-composer-submit");
  var apercu = q("#act-attach-preview");
  var fichiers = [];

  var LIMITES = {
    medias: entier(attr("data-medias-max"), 6),
    image: entier(attr("data-image-max"), 4) * 1024 * 1024,
    video: entier(attr("data-video-max"), 24) * 1024 * 1024,
    doc: entier(attr("data-doc-max"), 10) * 1024 * 1024
  };

  function verrouillerPage() { html.classList.add("act-no-scroll"); }
  function libererPage() { html.classList.remove("act-no-scroll"); }

  function ouvrirCompose(genre) {
    if (!compose) return;
    compose.hidden = false;
    verrouillerPage();
    var case_ = q('input[name="kind"][value="' + (genre || "general") + '"]', compose);
    if (!genre) case_ = q('input[name="kind"][value="general"]', compose);
    if (case_) case_.checked = true;
    window.setTimeout(function () {
      if (composeBody) composeBody.focus({ preventScroll: true });
    }, 60);
  }
  function fermerCompose() {
    if (!compose || compose.hidden) return;
    compose.hidden = true;
    libererPage();
    var retour = q("#act-composer-open");
    if (retour) retour.focus({ preventScroll: true });
  }

  on(q("#act-composer-open"), "click", function () { ouvrirCompose("general"); });
  on(q("#act-compose-close"), "click", function () { fermerCompose(); });
  on(q("#act-composer-cancel"), "click", function () { fermerCompose(); });
  on(compose, "click", function (e) {
    if (e.target === compose) fermerCompose();
  });

  qa("[data-compose]").forEach(function (bouton) {
    on(bouton, "click", function () {
      var genre = bouton.getAttribute("data-compose");
      ouvrirCompose(genre === "image" || genre === "video" || genre === "doc" ? "general" : genre);
      if (genre === "image") clicFichier("#act-input-image");
      else if (genre === "video") clicFichier("#act-input-video");
      else if (genre === "doc") clicFichier("#act-input-doc");
    });
  });

  function clicFichier(selecteur) {
    window.setTimeout(function () {
      var champ = q(selecteur);
      if (champ) champ.click();
    }, 180);
  }

  function genreDe(fichier) {
    var type = fichier.type || "";
    if (type.indexOf("image/") === 0) return "image";
    if (type.indexOf("video/") === 0) return "video";
    return "doc";
  }

  function limiteDe(genre) {
    if (genre === "image") return LIMITES.image;
    if (genre === "video") return LIMITES.video;
    return LIMITES.doc;
  }

  function ajouterFichiers(liste) {
    var ajoutes = 0;
    for (var i = 0; i < liste.length; i++) {
      var fichier = liste[i];
      if (!fichier) continue;
      var genre = genreDe(fichier);
      if (fichiers.length >= LIMITES.medias) {
        message("Maximum " + LIMITES.medias + " fichiers par publication.", "error");
        break;
      }
      if (fichier.size > limiteDe(genre)) {
        message("« " + fichier.name + " » dépasse la taille autorisée.", "error");
        continue;
      }
      fichiers.push(fichier);
      ajoutes++;
    }
    if (ajoutes) peindreFichiers();
  }

  function peindreFichiers() {
    if (!apercu) return;
    apercu.innerHTML = "";
    if (!fichiers.length) { apercu.hidden = true; return; }
    apercu.hidden = false;
    fichiers.forEach(function (fichier, index) {
      var bloc = d.createElement("div");
      bloc.className = "act-attach";
      var dedans = "";
      if (genreDe(fichier) === "image" && window.URL && window.URL.createObjectURL) {
        dedans += '<img alt="" src="' + window.URL.createObjectURL(fichier) + '">';
      } else {
        dedans += '<span class="act-file-ic">' + svg(genreDe(fichier) === "video" ? "video" : "file", 18) + "</span>";
      }
      dedans += "<span>" + echapper(fichier.name) + "</span>";
      dedans += '<button type="button" class="act-attach-del" data-retirer="' + index +
        '" aria-label="Retirer ce fichier">×</button>';
      bloc.innerHTML = dedans;
      apercu.appendChild(bloc);
    });
  }

  function echapper(texte) {
    var div = d.createElement("div");
    div.textContent = texte == null ? "" : String(texte);
    return div.innerHTML;
  }

  on(apercu, "click", function (e) {
    var bouton = e.target.closest("[data-retirer]");
    if (!bouton) return;
    var index = entier(bouton.getAttribute("data-retirer"), -1);
    if (index >= 0) { fichiers.splice(index, 1); peindreFichiers(); }
  });

  ["#act-input-image", "#act-input-video", "#act-input-doc"].forEach(function (selecteur) {
    var champ = q(selecteur);
    on(champ, "change", function () {
      if (!champ || !champ.files || !champ.files.length) return;
      ajouterFichiers(Array.prototype.slice.call(champ.files));
      try { champ.value = ""; } catch (e) {}
      if (!compose.hidden) composeBody.focus({ preventScroll: true });
    });
  });

  /* ======================================================================== */
  /* Build 1.035.0 — écrire plus vite : compteur, raccourci, glisser-déposer   */
  /* ======================================================================== */
  var composeCount = q("#act-body-count");

  function majCompteur() {
    if (!composeCount || !composeBody) return;
    var max = entier(composeBody.getAttribute("maxlength"), 4000);
    var ecrits = composeBody.value.length;
    composeCount.textContent = ecrits + " / " + max;
    composeCount.classList.toggle("is-pres", ecrits > max * 0.9);
  }
  on(composeBody, "input", majCompteur);
  if (composeForm) on(composeForm, "reset", function () { window.setTimeout(majCompteur, 0); });
  majCompteur();

  /* Ctrl (ou ⌘) + Entrée publie sans quitter le clavier. */
  on(composeBody, "keydown", function (e) {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      if (composeForm && composeForm.requestSubmit) composeForm.requestSubmit();
    }
  });

  /* Une image copiée ailleurs se colle directement dans la publication. */
  on(composeBody, "paste", function (e) {
    if (!e.clipboardData) return;
    var colles = Array.prototype.slice.call(e.clipboardData.files || []);
    if (!colles.length) return;
    e.preventDefault();
    ajouterFichiers(colles);
    message(colles.length + " fichier(s) ajouté(s) depuis le presse-papiers.", "success");
  });

  /* Glisser une photo sur la fenêtre de rédaction l'ajoute à la publication. */
  var zoneDepot = q("#act-drop");
  if (compose && zoneDepot) {
    var profondeur = 0;
    var montrer = function (oui) {
      if (oui) { zoneDepot.hidden = false; compose.classList.add("is-drop"); }
      else { zoneDepot.hidden = true; compose.classList.remove("is-drop"); }
    };
    compose.addEventListener("dragenter", function (e) {
      if (!e.dataTransfer || Array.prototype.indexOf.call(e.dataTransfer.types || [], "Files") < 0) return;
      e.preventDefault();
      profondeur += 1;
      montrer(true);
    });
    compose.addEventListener("dragover", function (e) {
      if (!e.dataTransfer || Array.prototype.indexOf.call(e.dataTransfer.types || [], "Files") < 0) return;
      e.preventDefault();
      e.dataTransfer.dropEffect = "copy";
    });
    compose.addEventListener("dragleave", function () {
      profondeur = Math.max(0, profondeur - 1);
      if (!profondeur) montrer(false);
    });
    compose.addEventListener("drop", function (e) {
      if (!e.dataTransfer) return;
      e.preventDefault();
      profondeur = 0;
      montrer(false);
      var liste = Array.prototype.slice.call(e.dataTransfer.files || []);
      if (!liste.length) return;
      if (compose.hidden) ouvrirCompose("general");
      ajouterFichiers(liste);
    });
  }

  /* Le raccourci « Tout voir » de la bande « À la une » ouvre la feuille. */
  on(q("#act-hits-more"), "click", function () {
    var bouton = q("#act-discover");
    if (bouton) bouton.click();
  });

  on(composeForm, "submit", function (e) {
    e.preventDefault();
    if (!verrou("publier")) return;
    var texte = composeBody ? composeBody.value.trim() : "";
    var lien = composeLink ? composeLink.value.trim() : "";
    var genreChamp = q('input[name="kind"]:checked', compose);
    var genre = genreChamp ? genreChamp.value : "general";

    if (!texte && !lien && !fichiers.length) {
      message("Écrivez un texte, ajoutez un média ou un lien.", "error");
      liberer("publier");
      return;
    }

    var donnees = new FormData();
    donnees.append("body", texte);
    donnees.append("kind", genre);
    donnees.append("link", lien);
    fichiers.forEach(function (fichier) { donnees.append("files", fichier, fichier.name); });

    composeSubmit.disabled = true;
    composeSubmit.classList.add("is-busy");

    api(attr("data-publier"), { body: donnees }).then(function (reponse) {
      insérerPublication(reponse.html, reponse.id);
      composeForm.reset();
      fichiers = [];
      peindreFichiers();
      fermerCompose();
      if (reponse.avertissements && reponse.avertissements.length) {
        message(reponse.avertissements[0], "error");
      } else {
        message("Publication partagée avec la communauté.", "success");
      }
    }).catch(function (erreur) {
      message(erreur.message, "error");
    }).then(function () {
      composeSubmit.disabled = false;
      composeSubmit.classList.remove("is-busy");
      liberer("publier");
    });
  });

  function insérerPublication(code, identifiant) {
    var fil = q("#act-feed");
    if (!fil) return;
    var vide = q(".act-empty", fil);
    if (vide) vide.remove();
    var hôte = d.createElement("div");
    hôte.innerHTML = (code || "").trim();
    var carte = hôte.firstElementChild;
    if (!carte) return;
    fil.insertBefore(carte, fil.firstChild);
    var fin = q("#act-load-end");
    if (fin) fin.hidden = true;
    window.setTimeout(function () {
      try { carte.scrollIntoView({ behavior: "smooth", block: "nearest" }); } catch (e) {}
    }, 120);
  }

  /* ---- Modale générique ---- */
  function ouvrirModale(titre, contenu, apres) {
    if (!modale) return;
    if (modaleTitre) modaleTitre.textContent = titre;
    if (modaleCorps) modaleCorps.innerHTML = contenu;
    modale.hidden = false;
    verrouillerPage();
    if (apres && modaleCorps) { try { apres(modaleCorps); } catch (e) {} }
  }
  function fermerModale() {
    if (!modale || modale.hidden) return;
    modale.hidden = true;
    if (modaleCorps) modaleCorps.innerHTML = "";
    libererPage();
  }
  on(q("#act-modal-close"), "click", fermerModale);
  on(modale, "click", function (e) { if (e.target === modale) fermerModale(); });

  /* ======================================================================== */
  /* 3. Filtres du fil (aucun rechargement, position conservée)               */
  /* ======================================================================== */
  var fil = q("#act-feed");
  var boutonPlus = q("#act-load-more");
  var ligneFin = q("#act-load-end");
  var moulinette = q("#act-spinner");

  var etat = {
    filtre: attr("data-filtre") || "pour_vous",
    recherche: attr("data-q") || "",
    page: entier(attr("data-page"), 1),
    suite: attr("data-a-suite") === "1",
    occupe: false
  };

  function majBoutonPlus() {
    if (boutonPlus) boutonPlus.hidden = !etat.suite;
    if (ligneFin) {
      var cartes = fil ? fil.querySelectorAll(".act-post").length : 0;
      ligneFin.hidden = etat.suite || cartes === 0;
    }
  }

  function marquerFiltre(cle) {
    qa(".act-filter").forEach(function (onglet) {
      var actif = onglet.getAttribute("data-filtre") === cle;
      onglet.classList.toggle("is-active", actif);
      if (actif) onglet.setAttribute("aria-current", "page");
      else onglet.removeAttribute("aria-current");
    });
  }

  function adresse(cle) {
    var base = attr("data-base") || "/actualites";
    var params = [];
    if (cle && cle !== "pour_vous") params.push("filtre=" + encodeURIComponent(cle));
    if (etat.recherche) params.push("q=" + encodeURIComponent(etat.recherche));
    return base + (params.length ? "?" + params.join("&") : "");
  }

  /* Les images très verticales (captures d'écran) sont affichées entières. */
  function ajusterMedias(conteneur) {
    var zone = conteneur || fil;
    if (!zone) return;
    qa(".act-media img", zone).forEach(function (img) {
      function marquer() {
        if (!img.naturalWidth) return;
        img.classList.toggle("act-media-img--long", img.naturalHeight > img.naturalWidth * 1.45);
      }
      if (img.complete && img.naturalWidth) marquer();
      else on(img, "load", marquer);
    });
  }

  function chargerFiltre(cle) {
    if (etat.occupe || !fil || cle === etat.filtre) {
      if (cle === etat.filtre) { marquerFiltre(cle); return; }
      return;
    }
    etat.occupe = true;
    var hauteur = window.pageYOffset || d.documentElement.scrollTop || 0;
    fil.classList.add("is-loading");

    var requete = "?filtre=" + encodeURIComponent(cle) + "&page=1";
    if (etat.recherche) requete += "&q=" + encodeURIComponent(etat.recherche);

    api(attr("data-fil") + requete).then(function (reponse) {
      fil.innerHTML = reponse.html || "";
      ajusterMedias(fil);
      etat.filtre = cle;
      etat.page = 1;
      etat.suite = !!reponse.a_suite;
      marquerFiltre(cle);
      majBoutonPlus();
      if (window.history && window.history.replaceState) {
        try { window.history.replaceState({}, "", adresse(cle)); } catch (e) {}
      }
      /* On garde l'endroit où l'utilisateur lisait, sauf s'il était en haut. */
      if (hauteur > 140) {
        window.scrollTo(0, Math.min(hauteur,
          Math.max(0, d.documentElement.scrollHeight - window.innerHeight)));
      }
    }).catch(function (erreur) {
      message(erreur.message, "error");
    }).then(function () {
      fil.classList.remove("is-loading");
      etat.occupe = false;
    });
  }

  /* ======================================================================== */
  /* 4. Défilement infini                                                     */
  /* ======================================================================== */
  function chargerSuite() {
    if (etat.occupe || !etat.suite || !fil) return;
    etat.occupe = true;
    if (moulinette) moulinette.hidden = false;
    if (boutonPlus) boutonPlus.hidden = true;

    var requete = "?filtre=" + encodeURIComponent(etat.filtre) +
      "&page=" + (etat.page + 1);
    if (etat.recherche) requete += "&q=" + encodeURIComponent(etat.recherche);

    api(attr("data-fil") + requete).then(function (reponse) {
      if (reponse.html) {
        var hôte = d.createElement("div");
        hôte.innerHTML = reponse.html;
        while (hôte.firstChild) fil.appendChild(hôte.firstChild);
      }
      etat.page = reponse.page || etat.page + 1;
      etat.suite = !!reponse.a_suite;
    }).catch(function (erreur) {
      message(erreur.message, "error");
    }).then(function () {
      if (moulinette) moulinette.hidden = true;
      etat.occupe = false;
      majBoutonPlus();
    });
  }

  on(boutonPlus, "click", chargerSuite);

  if ("IntersectionObserver" in window) {
    var sentinelle = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (entree) {
        if (entree.isIntersecting) chargerSuite();
      });
    }, { rootMargin: "700px 0px" });
    var zone = q("#act-load");
    if (zone) sentinelle.observe(zone);
  }

  /* ---- Encart « nouvelles publications » (aucune donnée inventée) ---- */
  var pastille = null;
  function pastilleNouveautes(total) {
    if (!total) return;
    if (!pastille) {
      pastille = d.createElement("button");
      pastille.type = "button";
      pastille.className = "act-newpost";
      pastille.addEventListener("click", function () {
        pastille.remove();
        pastille = null;
        rechargerFil();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
      var ancre = q(".act-filters");
      if (ancre && ancre.parentNode) ancre.parentNode.insertBefore(pastille, ancre.nextSibling);
    }
    pastille.innerHTML = svg("refresh", 16) + " " + compte(total, "nouvelle publication", "nouvelles publications");
  }

  var minuteries = [];
  function surveillerNouveautes() {
    var url = attr("data-nouveautes");
    if (!url) return;
    function verifierNouveautes() {
      if (!d.body.contains(root)) return;
      api(url + "?depuis=180").then(function (reponse) {
        if (reponse.nouveaux > 0) pastilleNouveautes(reponse.nouveaux);
      }).catch(function () { /* silencieux : simple confort */ });
    }
    if (window.TIC && window.TIC.rythme) {
      minuteries.push(window.TIC.rythme(verifierNouveautes, 90000, 300000));
    } else {
      minuteries.push(window.setInterval(verifierNouveautes, 90000));
    }
  }
  surveillerNouveautes();
  on(window, "pagehide", function () {
    minuteries.forEach(function (id) {
      if (id && typeof id.arreter === "function") id.arreter();
      else window.clearInterval(id);
    });
    minuteries = [];
  });

  /* ======================================================================== */
  /* 5. Publications                                                          */
  /* ======================================================================== */
  function carteDe(id) { return q('.act-post[data-post="' + id + '"]'); }
  function sectionCommentaires(id) { return q('[data-comments="' + id + '"]'); }



  function peindreReactions(id, donnees) {
    var carte = carteDe(id);
    if (!carte) return;
    var bouton = q('[data-react-main="' + id + '"]', carte);
    var emoji = q('[data-react-emoji="' + id + '"]', carte);
    var libelle = q('[data-react-label="' + id + '"]', carte);

    if (emoji) {
      emoji.innerHTML = donnees.current
        ? (donnees.top || emojiDe(donnees, donnees.current))
        : svg("heart", 20);
    }
    if (libelle) {
      libelle.textContent = donnees.current
        ? (LIBELLES_REACTION[donnees.current] || "J'aime") : "J'aime";
    }
    if (bouton) bouton.classList.toggle("is-on", !!donnees.current);

    var resume = q('[data-reacts-summary="' + id + '"]', carte);
    if (!resume && donnees.total > 0) {
      resume = d.createElement("span");
      resume.className = "act-count-reacts";
      resume.setAttribute("data-reacts-summary", id);
      var rangee = q(".act-counters", carte);
      if (!rangee) {
        rangee = d.createElement("div");
        rangee.className = "act-counters";
        var actions = q(".act-actions", carte);
        if (actions && actions.parentNode) actions.parentNode.insertBefore(rangee, actions);
      }
      var droite = q(".act-count-right", rangee);
      if (!droite) {
        droite = d.createElement("span");
        droite.className = "act-count-right";
        droite.setAttribute("data-count-comments", id);
        droite.textContent = "0 commentaire";
        rangee.appendChild(droite);
      }
      rangee.insertBefore(resume, rangee.firstChild);
    }
    if (resume) {
      var code = "";
      (donnees.summary || []).forEach(function (item) {
        code += '<span title="' + item.count + " " + (item.count > 1 ? "réactions" : "réaction") +
          '">' + echapper(item.emoji) + "</span>";
      });
      code += "<b>" + (donnees.total || 0) + "</b>";
      resume.innerHTML = code;
      if (!donnees.total && resume.parentNode) resume.parentNode.removeChild(resume);
    }
  }

  function emojiDe(donnees, kind) {
    var trouve = "";
    (donnees.summary || []).forEach(function (item) {
      if (item.kind === kind) trouve = item.emoji;
    });
    return trouve || "";
  }

  function reagir(id, kind) {
    var cle = "react:" + id;
    if (!verrou(cle)) return;
    api(route(attr("data-u-reagir"), id), { json: { kind: kind } })
      .then(function (reponse) { peindreReactions(id, reponse); })
      .catch(function (erreur) { message(erreur.message, "error"); })
      .then(function () { liberer(cle); });
  }

  /* ---- Palette de réactions : survol sur ordinateur, appui long au doigt ---- */
  var paletteOuverte = null;
  var paletteParAppui = false;
  function ouvrirPalette(id) {
    fermerPalette();
    var palette = q('[data-react-pop="' + id + '"]');
    if (!palette) return;
    palette.hidden = false;
    palette.classList.remove("is-below");

    /* Placement mesuré, jamais deviné : si la palette sortirait de la carte
       (ou de l'écran) par le haut, elle s'ouvre vers le bas. La largeur, elle,
       est bornée par la barre d'actions : aucun débordement latéral possible. */
    var carte = palette.closest(".act-post");
    var boite = palette.getBoundingClientRect();
    var hautCarte = carte ? carte.getBoundingClientRect().top : 0;
    if (boite.top < Math.max(6, hautCarte + 4)) palette.classList.add("is-below");

    var bouton = q('[data-react-main="' + id + '"]');
    if (bouton) bouton.setAttribute("aria-expanded", "true");
    paletteOuverte = palette;
  }
  function fermerPalette() {
    if (paletteOuverte) {
      paletteOuverte.hidden = true;
      paletteOuverte.classList.remove("is-below");
      var id = paletteOuverte.getAttribute("data-react-pop");
      var bouton = id ? q('[data-react-main="' + id + '"]') : null;
      if (bouton) bouton.setAttribute("aria-expanded", "false");
    }
    paletteOuverte = null;
    paletteParAppui = false;
  }
  on(root, "mouseover", function (e) {
    if (!survolFiable()) return;
    var zone = e.target.closest(".act-react-wrap");
    if (!zone) return;
    var palette = q(".act-react-pop", zone);
    if (palette && palette.hidden) ouvrirPalette(palette.getAttribute("data-react-pop"));
  });
  on(root, "mouseout", function (e) {
    if (!survolFiable()) return;
    var zone = e.target.closest(".act-react-wrap");
    if (!zone || zone.contains(e.relatedTarget)) return;
    window.setTimeout(function () {
      if (paletteOuverte && !paletteOuverte.parentNode.matches(":hover")) fermerPalette();
    }, 220);
  });

  var minuteriePalette = 0;
  function survolFiable() {
    if (!window.matchMedia) return false;
    try { return window.matchMedia("(hover: hover) and (pointer: fine)").matches; }
    catch (e) { return false; }
  }
  on(root, "pointerdown", function (e) {
    var bouton = e.target.closest("[data-react-main]");
    if (!bouton) return;
    /* Appui long dès que le doigt (ou le stylet) touche l'écran, même sur un
       appareil qui prétend savoir « survoler » ; sinon seulement sans survol. */
    var tactile = e.pointerType === "touch" || e.pointerType === "pen";
    if (!tactile && survolFiable()) return;
    var id = bouton.getAttribute("data-react-main");
    minuteriePalette = window.setTimeout(function () {
      minuteriePalette = 0;
      ouvrirPalette(id);
      paletteParAppui = true;
    }, 330);
  });
  ["pointerup", "pointercancel", "pointerleave"].forEach(function (evt) {
    on(root, evt, function () {
      if (minuteriePalette) { window.clearTimeout(minuteriePalette); minuteriePalette = 0; }
    });
  });

  /* ---- Commentaires : progressif, imbriqué, compact ---- */
  /* Le serveur fabrique chaque bloc ; le navigateur ne fait qu'ouvrir une
     branche, refermer une branche ou insérer la réponse qui vient d'être
     validée. Aucun HTML n'est inventé ici : il vient tous de Flask. */
  function blocDe(code) {
    var hote = d.createElement("div");
    hote.innerHTML = (code || "").trim();
    return hote.firstElementChild;
  }

  function poserTotalCommentaires(idPost, total) {
    var section = sectionCommentaires(idPost);
    var cible = q('[data-count-comments="' + idPost + '"]');
    if (section) section.setAttribute("data-comments-total", total);
    if (cible) cible.textContent = compte(total, "commentaire");
  }

  function ancreSur(bouton, action) {
    var avant = bouton ? bouton.getBoundingClientRect().top : 0;
    action();
    if (!bouton) return;
    var apres = bouton.getBoundingClientRect().top;
    if (Math.abs(apres - avant) > 1) window.scrollBy(0, apres - avant);
  }

  /* — lots de commentaires de premier niveau — */
  function chargerCommentaires(idPost, bouton) {
    var section = sectionCommentaires(idPost);
    if (!section || !bouton) return;
    var zone = q('[data-cmts-more="' + idPost + '"]', section);
    if (bouton.getAttribute("data-etat") === "ouvert") {
      ancreSur(bouton, function () { if (zone) zone.innerHTML = ""; });
      bouton.setAttribute("data-etat", "");
      bouton.setAttribute("data-offset", bouton.getAttribute("data-base-offset") || "2");
      bouton.textContent = bouton.getAttribute("data-base-label") || "Voir les autres commentaires";
      return;
    }
    var base = bouton.getAttribute("data-offset") || "2";
    if (!bouton.getAttribute("data-base-offset")) {
      bouton.setAttribute("data-base-offset", base);
      bouton.setAttribute("data-base-label", bouton.textContent.trim());
    }
    var cle = "cmts:" + idPost;
    if (!verrou(cle)) return;
    bouton.disabled = true;
    api(route(attr("data-u-commentaires"), idPost) + "?offset=" + encodeURIComponent(base) + "&limite=10")
      .then(function (rep) {
        if (zone && rep.html) zone.insertAdjacentHTML("beforeend", rep.html);
        bouton.setAttribute("data-offset", String(rep.offset));
        if (rep.restants > 0) {
          bouton.textContent = rep.restants === 1 ? "Voir 1 autre commentaire" : "Voir les " + rep.restants + " autres commentaires";
        } else {
          bouton.textContent = "Réduire";
          bouton.setAttribute("data-etat", "ouvert");
        }
      })
      .catch(function (e) { message(e.message, "error"); })
      .then(function () { bouton.disabled = false; liberer(cle); });
  }

  /* — « Réduire les réponses » : une fois une branche ouverte, on peut la
       refermer sans chercher le bouton de chargement. — */
  function poserReduire(bouton, idComment) {
    if (!bouton || !bouton.parentNode) return;
    if (bouton.parentNode.querySelector('[data-replies-collapse="' + idComment + '"]')) return;
    var reduire = d.createElement("button");
    reduire.type = "button";
    reduire.className = "act-thread-more act-thread-more--reduce";
    reduire.setAttribute("data-replies-collapse", idComment);
    reduire.textContent = "Réduire les réponses";
    bouton.parentNode.insertBefore(reduire, bouton.nextSibling);
  }

  function retirerReduire(bouton) {
    if (!bouton || !bouton.parentNode) return;
    var id = bouton.getAttribute("data-more-replies");
    var reduire = id ? bouton.parentNode.querySelector('[data-replies-collapse="' + id + '"]') : null;
    if (reduire && reduire.parentNode) reduire.parentNode.removeChild(reduire);
  }

  /* — réponses d'un commentaire, à n'importe quelle profondeur — */
  function chargerReponses(idComment, bouton) {
    var parent = q('[data-comment="' + idComment + '"]');
    if (!parent || !bouton) return;
    var zone = q('[data-kids-more="' + idComment + '"]', parent);
    var kids = q('[data-kids="' + idComment + '"]', parent);
    if (bouton.getAttribute("data-etat") === "ouvert") {
      ancreSur(bouton, function () { if (zone) zone.innerHTML = ""; });
      bouton.setAttribute("data-etat", "");
      bouton.setAttribute("data-offset", bouton.getAttribute("data-base-offset") || "2");
      bouton.textContent = bouton.getAttribute("data-base-label") || "Voir les réponses";
      retirerReduire(bouton);
      return;
    }
    var base = bouton.getAttribute("data-offset") || "2";
    if (!bouton.getAttribute("data-base-offset")) {
      bouton.setAttribute("data-base-offset", base);
      bouton.setAttribute("data-base-label", bouton.textContent.trim());
    }
    var cle = "reps:" + idComment;
    if (!verrou(cle)) return;
    bouton.disabled = true;
    api(route(attr("data-u-reponses"), idComment) + "?offset=" + encodeURIComponent(base) + "&limite=10")
      .then(function (rep) {
        if (zone && rep.html) zone.insertAdjacentHTML("beforeend", rep.html);
        if (kids) kids.hidden = false;
        bouton.setAttribute("data-offset", String(rep.offset));
        if (rep.restants > 0) {
          bouton.textContent = "Voir les " + rep.restants + " réponses supplémentaires";
          poserReduire(bouton, idComment);          /* repli offert dès qu'une branche est ouverte */
        } else {
          bouton.textContent = "Masquer les réponses";
          bouton.setAttribute("data-etat", "ouvert");
        }
      })
      .catch(function (e) { message(e.message, "error"); })
      .then(function () { bouton.disabled = false; liberer(cle); });
  }

  /* — mode « répondre à X » — */
  function fermerReponse(idComment) {
    var slot = q('[data-reply-slot="' + idComment + '"]');
    if (slot) slot.innerHTML = "";
  }

  function fermerToutesReponses() {
    qa(".act-reply-slot").forEach(function (slot) { slot.innerHTML = ""; });
  }

  function ouvrirReponse(idComment, idPost) {
    var parent = q('[data-comment="' + idComment + '"]');
    if (!parent) return;
    var slot = q('[data-reply-slot="' + idComment + '"]', parent);
    if (!slot) return;
    if (slot.firstElementChild) {                       /* déjà ouvert : on focus */
      var deja = q("textarea", slot);
      if (deja) deja.focus({ preventScroll: true });
      return;
    }
    fermerToutesReponses();
    var nom = parent.getAttribute("data-name") || "";
    var ava = q(".act-cmt-ava img", parent);
    var visage = ava
      ? '<img src="' + echapper(ava.getAttribute("src")) + '" alt="" class="avatar">'
      : '<span class="avatar">' + echapper(nom.slice(0, 2).toUpperCase()) + "</span>";
    slot.innerHTML =
      '<div class="act-reply-form" data-reply-form="' + idComment + '">' +
        '<div class="act-reply-head">' +
          '<span class="act-reply-ava">' + visage + "</span>" +
          '<span class="act-reply-to">Répondre à <b>' + echapper(nom) + "</b></span>" +
          '<button type="button" class="act-reply-close" data-reply-close="' + idComment + '"' +
            ' aria-label="Fermer">&#10005;</button>' +
        "</div>" +
        '<textarea data-reply-text="' + idComment + '" rows="2" maxlength="800"' +
          ' placeholder="Votre réponse à ' + echapper(nom) + '…" aria-label="Votre réponse"></textarea>' +
        '<div class="act-reply-actions">' +
          '<button type="button" class="act-btn act-btn--ghost" data-reply-cancel="' + idComment + '">Annuler</button>' +
          '<button type="button" class="act-btn act-btn--primary" data-reply-send="' + idComment + '"' +
            ' data-post="' + idPost + '">Répondre</button>' +
        "</div>" +
      "</div>";
    var champ = q("textarea", slot);
    if (champ) {
      champ.focus({ preventScroll: true });
      champ.addEventListener("input", function () {
        champ.style.height = "auto";
        champ.style.height = Math.min(champ.scrollHeight, 160) + "px";
      });
    }
  }

  /* Le champ de saisie grandit avec le texte (une ligne au départ, 132 px au
     plus), puis revient à sa taille initiale une fois le commentaire envoyé. */
  function ajusterChamp(champ) {
    if (!champ || champ.tagName !== "TEXTAREA") return;
    var maximum = 132;
    champ.style.height = "auto";
    var hauteur = Math.min(champ.scrollHeight, maximum);
    champ.style.height = hauteur + "px";
    champ.style.overflowY = champ.scrollHeight > maximum ? "auto" : "hidden";
  }

  function envoyerCommentaire(idPost, texte, parentId, bouton) {
    var cle = "cmt:" + idPost + ":" + (parentId || 0);
    var corps = (texte || "").trim();
    if (!corps) return false;
    if (!verrou(cle)) return false;               /* double clic : un seul envoi */
    if (bouton) {
      bouton.setAttribute("aria-busy", "true");
      bouton.disabled = true;
    }
    api(route(attr("data-u-commenter"), idPost),
      { json: { body: corps, parent_id: parentId || null } })
      .then(function (reponse) {
        var section = sectionCommentaires(idPost);
        if (!section) return;
        var bloc = blocDe(reponse.html);
        if (!bloc) return;
        if (!parentId) {
          var liste = q('[data-cmts="' + idPost + '"]', section);
          var hotel = liste || section;
          var formule = q(".act-comment-form", section);
          if (liste) liste.appendChild(bloc);
          else section.insertBefore(bloc, formule);
        } else {
          var parent = q('[data-comment="' + parentId + '"]');
          var kids = parent ? q('[data-kids="' + parentId + '"]', parent) : null;
          if (kids) {
            kids.hidden = false;
            var plusRep = q(".act-thread-more", kids);
            kids.insertBefore(bloc, plusRep);
          }
          fermerReponse(parentId);
        }
        poserTotalCommentaires(idPost, reponse.total);
        if (!parentId) {
          var champ = q('[data-comment-input="' + idPost + '"]');
          if (champ) {
            champ.value = "";
            ajusterChamp(champ);
            champ.focus({ preventScroll: true });
          }
        }
        bloc.scrollIntoView({ behavior: "smooth", block: "nearest" });
      })
      .catch(function (erreur) {
        /* Le texte saisi reste dans le champ : rien n'est perdu. */
        message(erreur.message || "Le commentaire n'a pas pu être envoyé. Réessayez.", "error");
      })
      .then(function () {
        liberer(cle);
        if (bouton) {
          bouton.removeAttribute("aria-busy");
          bouton.disabled = false;
        }
      });
    return true;
  }

  function modifierCommentaire(id) {
    var bloc = q('[data-comment="' + id + '"]');
    if (!bloc) return;
    var texte = q(".act-cmt-body", bloc);
    var actuel = texte ? texte.textContent : "";
    ouvrirModale("Modifier le commentaire",
      '<div class="act-modal-body">' +
        '<label>Votre commentaire' +
          '<textarea id="act-cmt-edit-body" maxlength="800" rows="4">' + echapper(actuel) + "</textarea>" +
        "</label>" +
        '<div class="act-modal-foot">' +
          '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
          '<button type="button" class="act-btn act-btn--primary" data-valider>Enregistrer</button>' +
        "</div>" +
      "</div>", function (corps) {
        var zone = q("#act-cmt-edit-body", corps);
        if (zone) { zone.focus(); zone.setSelectionRange(zone.value.length, zone.value.length); }
        on(q("[data-annuler]", corps), "click", fermerModale);
        on(q("[data-valider]", corps), "click", function () {
          var valeur = zone ? zone.value.trim() : "";
          if (!valeur) { message("Le commentaire ne peut pas être vide.", "error"); return; }
          var cle = "cmt-edit:" + id;
          if (!verrou(cle)) return;
          api(route(attr("data-u-cmt-modifier"), id), { json: { body: valeur } })
            .then(function (reponse) {
              var cible = q('[data-comment="' + id + '"]');
              var corpsCible = cible ? q(".act-cmt-body", cible) : null;
              if (corpsCible) corpsCible.textContent = reponse.comment.body;
              var pied = cible ? q(".act-cmt-foot", cible) : null;
              if (pied && !q(".act-edited", pied)) {
                var marque = d.createElement("span");
                marque.className = "act-edited";
                marque.textContent = "modifié";
                var heure = q("time", pied);
                if (heure && heure.nextSibling) pied.insertBefore(marque, heure.nextSibling);
                else pied.appendChild(marque);
              }
              fermerModale();
              message("Commentaire modifié.", "success");
            })
            .catch(function (erreur) { message(erreur.message, "error"); })
            .then(function () { liberer(cle); });
        });
      });
  }

  function supprimerCommentaire(id) {
    var bloc = q('[data-comment="' + id + '"]');
    var publication = bloc ? bloc.closest(".act-post") : null;
    var idPost = publication ? publication.getAttribute("data-post") : "";

    function vraiment() {
      var cle = "cmt-del:" + id;
      if (!verrou(cle)) return;
      api(route(attr("data-u-cmt-supprimer"), id), { json: {} })
        .then(function (reponse) {
          var cible = q('[data-comment="' + id + '"]');
          if (cible && cible.parentNode) cible.parentNode.removeChild(cible);
          if (idPost && reponse.total !== undefined) poserTotalCommentaires(idPost, reponse.total);
          message("Commentaire supprimé.", "success");
        })
        .catch(function (erreur) { message(erreur.message, "error"); })
        .then(function () { liberer(cle); });
    }
    if (TIC.askConfirm) {
      TIC.askConfirm("Supprimer définitivement ce commentaire et ses réponses ?",
        { title: "Supprimer le commentaire", ok: "Supprimer", danger: true }, vraiment);
    } else if (window.confirm) {
      if (window.confirm("Supprimer ce commentaire et ses réponses ?")) vraiment();
    } else { vraiment(); }
  }

  function reagirCommentaire(id) {
    var cle = "cmt-react:" + id;
    if (!verrou(cle)) return;
    api(route(attr("data-u-cmt-reagir"), id), { json: { kind: "like" } })
      .then(function (reponse) {
        var bloc = q('[data-comment="' + id + '"]');
        if (!bloc) return;
        var donnees = reponse.comment || {};
        var bouton = q('[data-cmt-react="' + id + '"]', bloc);
        if (bouton) {
          var emoji = "";
          (donnees.reactions || []).forEach(function (r) {
            if (r.kind === donnees.my_reaction) emoji = r.emoji;
          });
          bouton.textContent = emoji || "Réagir";
        }
        var pastilles = q('[data-cmt-reacts="' + id + '"]', bloc);
        var reactions = donnees.reactions || [];
        if (!reactions.length) {
          if (pastilles) pastilles.remove();
        } else {
          if (!pastilles) {
            pastilles = d.createElement("span");
            pastilles.className = "act-cmt-reacts";
            pastilles.setAttribute("data-cmt-reacts", id);
            if (bouton) bouton.insertAdjacentElement("afterend", pastilles);
          }
          pastilles.innerHTML = reactions.map(function (r) {
            return '<span title="' + r.count + " réaction" + (r.count > 1 ? "s" : "") + '">' +
              r.emoji + "</span>";
          }).join("");
        }
      })
      .catch(function (erreur) { message(erreur.message, "error"); })
      .then(function () { liberer(cle); });
  }

  /* ---- Partage ---- */
  function ouvrirPartage(id) {
    ouvrirModale("Partager la publication",
      '<div class="act-modal-body">' +
        '<p class="act-side-hint">Choisissez où envoyer cette publication. Rien n\'est simulé : ' +
          "le partage crée une vraie publication, un vrai message ou copie un vrai lien.</p>" +
        '<button type="button" class="act-choice" data-vers="fil">' +
          '<span class="act-choice-ic">' + svg("news", 19) + "</span>" +
          "<span><strong>Sur mon fil</strong><small>Une copie apparaît dans les actualités</small></span></button>" +
        '<button type="button" class="act-choice" data-vers="salon">' +
          '<span class="act-choice-ic">' + svg("message", 19) + "</span>" +
          "<span><strong>Dans un salon</strong><small>Salon général ou salon de ma classe</small></span></button>" +
        '<button type="button" class="act-choice" data-vers="message">' +
          '<span class="act-choice-ic">' + svg("send", 19) + "</span>" +
          "<span><strong>En message privé</strong><small>La personne reçoit une notification</small></span></button>" +
        '<button type="button" class="act-choice" data-vers="lien">' +
          '<span class="act-choice-ic">' + svg("link", 19) + "</span>" +
          "<span><strong>Copier le lien</strong><small>Adresse directe de la publication</small></span></button>" +
      "</div>", function (corps) {
        on(q("[data-vers='lien']", corps), "click", function () {
          partager(id, "lien", "", "");
        });
        on(q("[data-vers='fil']", corps), "click", function () {
          partager(id, "fil", "", "");
        });
        on(q("[data-vers='salon']", corps), "click", function () {
          api(attr("data-u-salons")).then(function (reponse) {
            var salons = reponse.salons || [];
            if (salons.length === 1) { partager(id, "salon", salons[0].id, ""); return; }
            var options = salons.map(function (s) {
              return '<option value="' + echapper(s.id) + '">' + echapper(s.label) + "</option>";
            }).join("");
            ouvrirModale("Partager dans un salon",
              '<div class="act-modal-body"><label>Salon<select id="act-share-salon">' +
                options + "</select></label>" +
                '<div class="act-modal-foot">' +
                '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
                '<button type="button" class="act-btn act-btn--primary" data-valider>Partager</button>' +
                "</div></div>", function (boite) {
                  var champ = q("#act-share-salon", boite);
                  on(q("[data-annuler]", boite), "click", fermerModale);
                  on(q("[data-valider]", boite), "click", function () {
                    partager(id, "salon", champ ? champ.value : "general", "");
                  });
                });
          }).catch(function (erreur) { message(erreur.message, "error"); });
        });
        on(q("[data-vers='message']", corps), "click", function () {
          api(attr("data-u-destinataires")).then(function (reponse) {
            var personnes = reponse.personnes || [];
            if (!personnes.length) {
              message("Aucun destinataire disponible pour le moment.", "error");
              return;
            }
            var options = personnes.map(function (p) {
              return '<option value="' + p.id + '">' + echapper(p.nom) +
                " — " + echapper(p.role) + "</option>";
            }).join("");
            ouvrirModale("Envoyer en message privé",
              '<div class="act-modal-body"><label>Destinataire<select id="act-share-to">' +
                options + "</select></label>" +
                '<div class="act-modal-foot">' +
                '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
                '<button type="button" class="act-btn act-btn--primary" data-valider>Envoyer</button>' +
                "</div></div>", function (boite) {
                  var champ = q("#act-share-to", boite);
                  on(q("[data-annuler]", boite), "click", fermerModale);
                  on(q("[data-valider]", boite), "click", function () {
                    partager(id, "message", champ ? champ.value : "", "");
                  });
                });
          }).catch(function (erreur) { message(erreur.message, "error"); });
        });
      });
  }

  function partager(id, cible, reference, note) {
    var cle = "partage:" + id;
    if (!verrou(cle)) return;
    api(route(attr("data-u-partager"), id),
      { json: { target: cible, reference: reference || "", note: note || "" } })
      .then(function (reponse) {
        fermerModale();
        if (cible === "lien" && reponse.url && navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(reponse.url).then(function () {
            message("Lien copié dans le presse-papiers.", "success");
          }, function () { message(reponse.message, "success"); });
        } else {
          message(reponse.message || "Partage effectué.", "success");
        }
        if (cible === "fil" && reponse.nouveau_post) {
          /* La copie est en tête du fil : on rafraîchit la page 1 sans rechargement. */
          window.setTimeout(function () { rechargerFil(); }, 260);
        }
      })
      .catch(function (erreur) { message(erreur.message, "error"); })
      .then(function () { liberer(cle); });
  }

  function rechargerFil() {
    var hauteur = window.pageYOffset || 0;
    api(attr("data-fil") + "?filtre=" + encodeURIComponent(etat.filtre) + "&page=1" +
      (etat.recherche ? "&q=" + encodeURIComponent(etat.recherche) : ""))
      .then(function (reponse) {
        if (!fil) return;
        fil.innerHTML = reponse.html || "";
      ajusterMedias(fil);
        etat.page = 1;
        etat.suite = !!reponse.a_suite;
        majBoutonPlus();
        window.scrollTo(0, Math.min(hauteur, 60));
      }).catch(function () {});
  }

  /* ---- Signalement ---- */
  var RAISONS = [
    ["info_fausse", "Information fausse"],
    ["harcele", "Harcèlement ou insulte"],
    ["hors_sujet", "Hors sujet"],
    ["spam", "Spam ou publicité"],
    ["contenu_choquant", "Contenu choquant"],
    ["droits", "Droits d'auteur"],
    ["autre", "Autre"]
  ];
  function ouvrirSignalement(id) {
    var options = RAISONS.map(function (paire) {
      return '<option value="' + paire[0] + '">' + paire[1] + "</option>";
    }).join("");
    ouvrirModale("Signaler la publication",
      '<div class="act-modal-body">' +
        '<label>Motif<select id="act-report-reason">' + options + "</select></label>" +
        '<label>Précisions (facultatif)<textarea id="act-report-details" rows="3" ' +
          'maxlength="400" placeholder="Expliquez ce qui pose problème…"></textarea></label>' +
        '<p class="act-side-hint">Le signalement part réellement à l\'équipe de modération.</p>' +
        '<div class="act-modal-foot">' +
        '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
        '<button type="button" class="act-btn act-btn--primary" data-valider>Signaler</button>' +
        "</div></div>", function (corps) {
          on(q("[data-annuler]", corps), "click", fermerModale);
          on(q("[data-valider]", corps), "click", function () {
            var raison = q("#act-report-reason", corps);
            var details = q("#act-report-details", corps);
            var cle = "signal:" + id;
            if (!verrou(cle)) return;
            api(route(attr("data-u-signaler"), id), {
              json: { reason: raison ? raison.value : "autre",
                      details: details ? details.value : "" }
            }).then(function (reponse) {
              fermerModale();
              message(reponse.message || "Signalement transmis.", "success");
            }).catch(function (erreur) { message(erreur.message, "error"); })
              .then(function () { liberer(cle); });
          });
        });
  }

  /* ---- Modification d'une publication ---- */
  function modifierPublication(id) {
    var carte = carteDe(id);
    if (!carte) return;
    var texte = q(".act-body-text", carte);
    var actuel = texte ? texte.textContent : "";
    ouvrirModale("Modifier la publication",
      '<div class="act-modal-body">' +
        '<label>Texte<textarea id="act-edit-body" rows="6" maxlength="4000">' +
          echapper(actuel) + "</textarea></label>" +
        '<div class="act-modal-foot">' +
        '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
        '<button type="button" class="act-btn act-btn--primary" data-valider>Enregistrer</button>' +
        "</div></div>", function (corps) {
          var zone = q("#act-edit-body", corps);
          if (zone) zone.focus();
          on(q("[data-annuler]", corps), "click", fermerModale);
          on(q("[data-valider]", corps), "click", function () {
            var valeur = zone ? zone.value.trim() : "";
            var cle = "modif:" + id;
            if (!verrou(cle)) return;
            api(route(attr("data-u-modifier"), id), { json: { body: valeur } })
              .then(function () {
                var cible = carteDe(id);
                if (cible) {
                  var bloc = q(".act-body-text", cible);
                  if (!bloc) {
                    var corpsCarte = q(".act-body", cible);
                    if (!corpsCarte) {
                      corpsCarte = d.createElement("div");
                      corpsCarte.className = "act-body";
                      var media = q(".act-media-grid", cible);
                      if (media && media.parentNode) media.parentNode.insertBefore(corpsCarte, media);
                      else cible.appendChild(corpsCarte);
                    }
                    bloc = d.createElement("div");
                    bloc.className = "act-body-text";
                    corpsCarte.appendChild(bloc);
                  }
                  bloc.textContent = valeur;
                }
                fermerModale();
                message("Publication modifiée.", "success");
              })
              .catch(function (erreur) { message(erreur.message, "error"); })
              .then(function () { liberer(cle); });
          });
        });
  }

  function actionRapide(id, action) {
    var cle = "action:" + id + ":" + action;
    if (!verrou(cle)) return;
    api(route(attr("data-u-action"), id), { json: { action: action } })
      .then(function (reponse) {
        var carte = carteDe(id);
        if (!carte) return;
        if (action === "pin") {
          carte.classList.toggle("is-pinned", !!reponse.pinned);
          var chip = q(".act-chip--pin", carte);
          if (reponse.pinned && !chip) {
            var meta = q(".act-post-meta", carte);
            if (meta) {
              var neuf = d.createElement("span");
              neuf.className = "act-chip act-chip--pin";
              neuf.innerHTML = svg("pin", 12) + " Épinglée";
              meta.appendChild(neuf);
            }
          } else if (!reponse.pinned && chip) { chip.remove(); }
        }
        if (action === "hide") {
          carte.classList.toggle("is-hidden", !!reponse.hidden);
          var avert = q(".act-chip--warn", carte);
          if (reponse.hidden && !avert) {
            var zoneMeta = q(".act-post-meta", carte);
            if (zoneMeta) {
              var nouveau = d.createElement("span");
              nouveau.className = "act-chip act-chip--warn";
              nouveau.innerHTML = svg("eye-off", 12) + " Masquée";
              zoneMeta.appendChild(nouveau);
            }
          } else if (!reponse.hidden && avert) { avert.remove(); }
        }
        message("Modération appliquée.", "success");
      })
      .catch(function (erreur) { message(erreur.message, "error"); })
      .then(function () { liberer(cle); });
  }

  function supprimerPublication(id) {
    function vraiment() {
      var cle = "del:" + id;
      if (!verrou(cle)) return;
      api(route(attr("data-u-supprimer"), id), { json: {} })
        .then(function () {
          var carte = carteDe(id);
          if (carte && carte.parentNode) {
            carte.style.transition = "opacity .2s, transform .2s";
            carte.style.opacity = "0";
            carte.style.transform = "scale(.98)";
            window.setTimeout(function () { if (carte.parentNode) carte.remove(); }, 200);
          }
          message("Publication supprimée.", "success");
        })
        .catch(function (erreur) { message(erreur.message, "error"); })
        .then(function () { liberer(cle); });
    }
    if (TIC.askConfirm) {
      TIC.askConfirm("Cette publication sera retirée du fil. Continuer ?",
        { title: "Supprimer la publication", ok: "Supprimer", danger: true }, vraiment);
    } else if (window.confirm) { if (window.confirm("Supprimer cette publication ?")) vraiment(); }
    else { vraiment(); }
  }

  /* ---- Un seul écouteur de clic pour tout le fil ---- */
  on(root, "click", function (e) {
    var cible = e.target;

    var filtre = cible.closest(".act-filter");
    if (filtre) {
      e.preventDefault();
      chargerFiltre(filtre.getAttribute("data-filtre"));
      return;
    }

    var plus = cible.closest("[data-more]");
    if (plus) {
      var corps = plus.closest(".act-body");
      if (corps) {
        var ouvert = corps.classList.toggle("is-open");
        plus.textContent = ouvert ? "Voir moins" : "Voir plus";
      }
      return;
    }

    var reaction = cible.closest("[data-react-kind]");
    if (reaction) {
      e.preventDefault();
      fermerPalette();
      reagir(reaction.getAttribute("data-post-react"), reaction.getAttribute("data-react-kind"));
      return;
    }

    var principale = cible.closest("[data-react-main]");
    if (principale) {
      var idPost = principale.getAttribute("data-react-main");
      /* Appui long : le doigt se relève — la palette doit rester ouverte
         pour laisser choisir un emoji. */
      if (paletteParAppui) { paletteParAppui = false; return; }
      fermerPalette();
      reagir(idPost, "like");
      return;
    }

    var commenter = cible.closest("[data-comment-focus]");
    if (commenter) {
      var idC = commenter.getAttribute("data-comment-focus");
      var champ = q('[data-comment-input="' + idC + '"]');
      if (champ) {
        champ.scrollIntoView({ behavior: "smooth", block: "center" });
        window.setTimeout(function () { champ.focus({ preventScroll: true }); }, 220);
      }
      return;
    }

    var envoyer = cible.closest("[data-comment-send]");
    if (envoyer) {
      var idE = envoyer.getAttribute("data-comment-send");
      var saisie = q('[data-comment-input="' + idE + '"]');
      if (saisie && !saisie.value.trim()) { saisie.focus(); return; }
      if (saisie) envoyerCommentaire(idE, saisie.value, null, envoyer);
      return;
    }

    var partage = cible.closest("[data-share]");
    if (partage) { ouvrirPartage(partage.getAttribute("data-share")); return; }

    var signalement = cible.closest("[data-report]");
    if (signalement) { ouvrirSignalement(signalement.getAttribute("data-report")); return; }

    var menu = cible.closest("[data-post-menu]");
    if (menu) {
      var idM = menu.getAttribute("data-post-menu");
      var panneauMenu = q('[data-post-menu-panel="' + idM + '"]');
      var ouvertAilleurs = qa("[data-post-menu-panel]").filter(function (p) {
        return p !== panneauMenu && !p.hidden;
      });
      ouvertAilleurs.forEach(function (p) { p.hidden = true; });
      if (panneauMenu) {
        panneauMenu.hidden = !panneauMenu.hidden;
        menu.setAttribute("aria-expanded", panneauMenu.hidden ? "false" : "true");
      }
      return;
    }

    var editer = cible.closest("[data-post-edit]");
    if (editer) {
      qa("[data-post-menu-panel]").forEach(function (p) { p.hidden = true; });
      modifierPublication(editer.getAttribute("data-post-edit"));
      return;
    }
    var epingler = cible.closest("[data-post-pin]");
    if (epingler) {
      qa("[data-post-menu-panel]").forEach(function (p) { p.hidden = true; });
      actionRapide(epingler.getAttribute("data-post-pin"), "pin");
      return;
    }
    var masquer = cible.closest("[data-post-hide]");
    if (masquer) {
      qa("[data-post-menu-panel]").forEach(function (p) { p.hidden = true; });
      actionRapide(masquer.getAttribute("data-post-hide"), "hide");
      return;
    }
    var effacer = cible.closest("[data-post-del]");
    if (effacer) {
      qa("[data-post-menu-panel]").forEach(function (p) { p.hidden = true; });
      supprimerPublication(effacer.getAttribute("data-post-del"));
      return;
    }

    var plusCommentaires = cible.closest("[data-more-comments]");
    if (plusCommentaires) {
      chargerCommentaires(plusCommentaires.getAttribute("data-more-comments"), plusCommentaires);
      return;
    }
    var plusReponses = cible.closest("[data-more-replies]");
    if (plusReponses) {
      chargerReponses(plusReponses.getAttribute("data-more-replies"), plusReponses);
      return;
    }
    var reduireReponses = cible.closest("[data-replies-collapse]");
    if (reduireReponses) {
      var idR = reduireReponses.getAttribute("data-replies-collapse");
      var pivot = q('[data-more-replies="' + idR + '"]');
      if (pivot) {
        pivot.setAttribute("data-etat", "ouvert");     /* force le repli */
        chargerReponses(idR, pivot);
      }
      return;
    }
    var repondre = cible.closest("[data-cmt-reply]");
    if (repondre) {
      var idR = repondre.getAttribute("data-cmt-reply");
      var carteR = repondre.closest(".act-post");
      ouvrirReponse(idR, carteR ? carteR.getAttribute("data-post") : "");
      return;
    }
    var fermerRep = cible.closest("[data-reply-close], [data-reply-cancel]");
    if (fermerRep) {
      fermerReponse(fermerRep.getAttribute("data-reply-close")
        || fermerRep.getAttribute("data-reply-cancel"));
      return;
    }
    var envoyerReponse = cible.closest("[data-reply-send]");
    if (envoyerReponse) {
      var idRep = envoyerReponse.getAttribute("data-reply-send");
      var champRep = q('[data-reply-text="' + idRep + '"]');
      if (champRep && champRep.value.trim()) {
        envoyerCommentaire(envoyerReponse.getAttribute("data-post"), champRep.value, idRep);
      } else if (champRep) {
        champRep.focus();
      }
      return;
    }
    var modifierCmt = cible.closest("[data-cmt-edit]");
    if (modifierCmt) { modifierCommentaire(modifierCmt.getAttribute("data-cmt-edit")); return; }
    var effacerCmt = cible.closest("[data-cmt-del]");
    if (effacerCmt) { supprimerCommentaire(effacerCmt.getAttribute("data-cmt-del")); return; }
    var reagirCmt = cible.closest("[data-cmt-react]");
    if (reagirCmt) { reagirCommentaire(reagirCmt.getAttribute("data-cmt-react")); return; }

    var ouvrirStory = cible.closest("[data-story-open]");
    if (ouvrirStory) {
      ouvrirLecteurPour(entier(ouvrirStory.getAttribute("data-story-open"), 0));
      return;
    }

    /* Fermeture des menus ouverts quand on clique ailleurs. */
    if (!cible.closest(".act-menu-wrap")) {
      qa("[data-post-menu-panel]").forEach(function (p) { p.hidden = true; });
      if (paletteOuverte) fermerPalette();
    }
  });

  /* Entrée dans un champ de commentaire ou de réponse = envoi immédiat.
     Maj+Entrée (ou un clavier chinois/japonais en composition) va à la ligne. */
  on(root, "keydown", function (e) {
    if (e.key !== "Enter") return;
    if (e.isComposing || e.keyCode === 229 || e.shiftKey) return;
    var champ = e.target.closest("[data-comment-input]");
    if (champ) {
      e.preventDefault();
      var boutonEnvoi = q('[data-comment-send="' + champ.getAttribute("data-comment-input") + '"]');
      envoyerCommentaire(champ.getAttribute("data-comment-input"), champ.value, null, boutonEnvoi);
      return;
    }
    var reponse = e.target.closest("[data-reply-text]");
    if (reponse) {
      e.preventDefault();
      var idRep = reponse.getAttribute("data-reply-text");
      var envoi = q('[data-reply-send="' + idRep + '"]');
      var carte = reponse.closest(".act-post");
      if (envoi && carte) {
        envoyerCommentaire(carte.getAttribute("data-post"), reponse.value, idRep, envoi);
      }
    }
  });

  /* Le champ de commentaire grandit pendant la frappe. */
  on(root, "input", function (e) {
    var zone = e.target.closest("[data-comment-input]");
    if (zone) ajusterChamp(zone);
  });

  /* Coller un long texte, ou revenir sur la page : on remet les champs à
     leur hauteur juste, sans dépendre d'une première frappe. */
  function ajusterTousLesChamps() {
    qa("[data-comment-input]").forEach(ajusterChamp);
  }
  ajusterTousLesChamps();
  on(window, "pageshow", ajusterTousLesChamps);

  /* ======================================================================== */
  /* 6. Lecteur de stories                                                    */
  /* ======================================================================== */
  var lecteur = q("#act-viewer");
  var toile = q("#act-viewer-stage");
  var barres = q("#act-viewer-bars");
  var qui = q("#act-viewer-who");
  var heure = q("#act-viewer-time");
  var avatarSlot = q("#act-viewer-avatar");
  var legende = q("#act-viewer-caption");
  var boutonPause = q("#act-viewer-pause");
  var champReponse = q("#act-viewer-reply-input");
  var formulaireReponse = q("#act-viewer-reply");

  var DUREE_IMAGE = 5000;       /* ms */
  var DUREE_VIDEO = 15000;      /* valeur de repli avant les métadonnées */
  var APPUI_MS = 220;           /* délai avant de considérer un appui long */
  var SEUIL_GESTE = 54;         /* px pour un balayage */
  var AVANCE_TAP = 0.33;        /* tiers gauche / droit de la scène */

  var P = {
    ouvert: false,
    groupes: [],
    gi: 0,
    si: 0,
    pause: false,
    raison: "",
    debut: 0,
    ecoule: 0,
    duree: DUREE_IMAGE,
    raf: 0,
    minuteur: 0,
    presse: null,
    tenir: false,
    video: null
  };

  var groupesStories = null;
  var promesseStories = null;

  function chargerGroupes(force) {
    if (groupesStories && !force) return Promise.resolve(groupesStories);
    if (promesseStories) return promesseStories;
    promesseStories = api(attr("data-store")).then(function (reponse) {
      groupesStories = reponse.groupes || [];
      promesseStories = null;
      return groupesStories;
    }, function (erreur) {
      promesseStories = null;
      throw erreur;
    });
    return promesseStories;
  }

  function ouvrirLecteurPour(auteurId) {
    chargerGroupes().then(function (groupes) {
      if (!groupes.length) { message("Aucune story disponible.", "info"); return; }
      var index = 0;
      for (var i = 0; i < groupes.length; i++) {
        if (groupes[i].auteur_id === auteurId) { index = i; break; }
      }
      var premier = 0;
      for (var j = 0; j < groupes[index].stories.length; j++) {
        if (!groupes[index].stories[j].vue) { premier = j; break; }
      }
      ouvrirLecteur(index, premier);
    }).catch(function (erreur) { message(erreur.message, "error"); });
  }

  function ouvrirLecteur(gi, si) {
    if (!lecteur || !toile) return;
    P.ouvert = true;
    P.groupes = groupesStories || [];
    P.gi = Math.max(0, Math.min(gi, P.groupes.length - 1));
    P.si = Math.max(0, si || 0);
    P.presse = null;
    P.tenir = false;
    P.pause = false;
    P.raison = "";
    lecteur.hidden = false;
    verrouillerPage();
    construireBarres();
    afficherStory();
    window.setTimeout(function () {
      var fermer = q("#act-viewer-close");
      if (fermer) fermer.focus({ preventScroll: true });
    }, 80);
  }

  function fermerLecteur() {
    if (!P.ouvert) return;
    P.ouvert = false;
    if (P.raf) { window.cancelAnimationFrame(P.raf); P.raf = 0; }
    if (P.minuteur) { window.clearTimeout(P.minuteur); P.minuteur = 0; }
    P.presse = null;
    P.tenir = false;
    P.pause = false;
    P.raison = "";
    P.debut = 0;
    P.ecoule = 0;
    detruireVideo();
    if (toile) toile.innerHTML = "";
    if (legende) legende.textContent = "";
    if (champReponse) { champReponse.value = ""; }
    if (lecteur) lecteur.hidden = true;
    if (lecteur) lecteur.classList.remove("is-paused");
    libererPage();
    marquerStoriesVues();
  }

  function detruireVideo() {
    if (!P.video) return;
    try {
      P.video.pause();
      P.video.removeAttribute("src");
      P.video.load();
    } catch (e) {}
    P.video = null;
  }

  function storyCourante() {
    var groupe = P.groupes[P.gi];
    if (!groupe) return null;
    return groupe.stories[P.si] || null;
  }

  function construireBarres() {
    if (!barres) return;
    barres.innerHTML = "";
    var groupe = P.groupes[P.gi];
    if (!groupe) return;
    groupe.stories.forEach(function (story, index) {
      var trait = d.createElement("span");
      if (index === P.si) {
        trait.className = "is-on";
        trait.setAttribute("aria-current", "true");
      }
      var jauge = d.createElement("i");
      jauge.style.transform = "scaleX(" + (index < P.si ? 1 : 0) + ")";
      trait.appendChild(jauge);
      barres.appendChild(trait);
    });
  }

  function peindreBarres(temps) {
    if (!barres) return;
    var traits = barres.children;
    var part = P.duree > 0 ? Math.max(0, Math.min(1, temps / P.duree)) : 0;
    for (var i = 0; i < traits.length; i++) {
      var jauge = traits[i].firstChild;
      if (!jauge) continue;
      if (i < P.si) jauge.style.transform = "scaleX(1)";
      else if (i === P.si) jauge.style.transform = "scaleX(" + part + ")";
      else jauge.style.transform = "scaleX(0)";
    }
  }

  /* ---- Horloge unique ---- */
  function tempsEcoule() {
    if (!P.ouvert) return 0;
    if (P.pause || !P.debut) return P.ecoule;
    return Math.min(P.duree, P.ecoule + (window.performance.now() - P.debut));
  }

  function tic() {
    P.raf = 0;
    if (!P.ouvert) return;
    if (P.pause) { peindreBarres(P.ecoule); return; }
    var temps = tempsEcoule();
    peindreBarres(temps);
    if (temps >= P.duree) { storySuivante(); return; }
    P.raf = window.requestAnimationFrame(tic);
  }

  function demarrerHorloge() {
    if (!P.ouvert || P.raf) return;
    if (!P.debut) P.debut = window.performance.now();
    P.raf = window.requestAnimationFrame(tic);
  }

  /* ---- LA fonction de pause (seul point d'entrée) ---- */
  function pauseStory(raison) {
    if (!P.ouvert || P.pause) return;
    P.ecoule = tempsEcoule();
    P.debut = 0;
    P.pause = true;
    P.raison = raison || "bouton";
    if (P.raf) { window.cancelAnimationFrame(P.raf); P.raf = 0; }
    if (P.video) { try { P.video.pause(); } catch (e) {} }
    if (lecteur) lecteur.classList.add("is-paused");
    if (boutonPause) {
      boutonPause.innerHTML = svg("play", 20);
      boutonPause.setAttribute("aria-label", "Reprendre la lecture");
    }
    peindreBarres(P.ecoule);
  }

  /* ---- LA fonction de reprise (seul point d'entrée) ---- */
  function reprendreStory(depuis) {
    if (!P.ouvert || !P.pause) return;
    /* Une pause manuelle ne se lève que sur une action manuelle. */
    if (depuis && depuis !== "bouton" && P.raison && P.raison !== depuis) return;
    P.pause = false;
    P.raison = "";
    if (P.ecoule >= P.duree) P.ecoule = 0;
    P.debut = window.performance.now();
    if (P.video) {
      try {
        var cible = P.ecoule / 1000;
        if (Math.abs(P.video.currentTime - cible) > 0.4) P.video.currentTime = cible;
        var lecture = P.video.play();
        if (lecture && lecture.catch) lecture.catch(function () {});
      } catch (e) {}
    }
    if (lecteur) lecteur.classList.remove("is-paused");
    if (boutonPause) {
      boutonPause.innerHTML = svg("pause", 20);
      boutonPause.setAttribute("aria-label", "Mettre en pause");
    }
    demarrerHorloge();
  }

  function basculerPause() {
    if (!P.ouvert) return;
    if (P.pause) reprendreStory("bouton");
    else pauseStory("bouton");
  }

  /* ---- Affichage d'une story ---- */
  function afficherStory() {
    var story = storyCourante();
    if (!story) { fermerLecteur(); return; }

    if (P.raf) { window.cancelAnimationFrame(P.raf); P.raf = 0; }
    detruireVideo();
    if (toile) toile.innerHTML = "";
    P.ecoule = 0;
    P.debut = 0;
    P.pause = false;
    P.raison = "";
    P.duree = story.kind === "video" ? DUREE_VIDEO : DUREE_IMAGE;

    if (story.kind === "video") {
      var video = d.createElement("video");
      video.src = story.url;
      video.setAttribute("playsinline", "playsinline");
      video.setAttribute("webkit-playsinline", "webkit-playsinline");
      video.playsInline = true;
      video.preload = "auto";
      video.controls = false;
      video.addEventListener("loadedmetadata", function () {
        if (isFinite(video.duration) && video.duration > 0.4) {
          P.duree = video.duration * 1000;
        }
      });
      video.addEventListener("ended", function () {
        if (P.ouvert && P.video === video) storySuivante();
      });
      video.addEventListener("error", function () {
        /* Vidéo illisible : on évite de bloquer le lecteur. */
        message("Cette vidéo n'a pas pu être lue.", "error");
        if (P.ouvert && P.video === video) {
          window.setTimeout(function () { if (P.ouvert) storySuivante(); }, 600);
        }
      });
      if (toile) toile.appendChild(video);
      P.video = video;
      var lancement = video.play();
      if (lancement && lancement.catch) lancement.catch(function () {});
    } else {
      var image = d.createElement("img");
      image.alt = story.legende || "Story";
      image.decoding = "async";
      image.src = story.url;
      image.addEventListener("error", function () {
        if (P.ouvert) {
          message("Cette image n'a pas pu être affichée.", "error");
          window.setTimeout(function () { if (P.ouvert) storySuivante(); }, 600);
        }
      });
      if (toile) toile.appendChild(image);
    }

    var groupe = P.groupes[P.gi] || { auteur: story.auteur, avatar: "" };
    if (qui) qui.textContent = story.auteur || groupe.auteur || "Membre";
    if (heure) heure.textContent = "Story · " + (story.cree || "");
    if (avatarSlot) {
      if (groupe.avatar) {
        avatarSlot.innerHTML = '<img src="' + echapper(groupe.avatar) + '" alt="">';
      } else {
        avatarSlot.textContent = (story.auteur || groupe.auteur || "?").slice(0, 2).toUpperCase();
      }
    }
    if (legende) legende.textContent = story.legende || "";
    if (champReponse) {
      champReponse.value = "";
      champReponse.disabled = !!story.mienne;
      champReponse.placeholder = story.mienne
        ? "Votre story — " + (story.reponses || 0) + " réponse(s)"
        : "Répondre à " + (story.auteur || "cette story") + "…";
    }
    if (boutonPause) {
      boutonPause.innerHTML = svg("pause", 20);
      boutonPause.setAttribute("aria-label", "Mettre en pause");
    }
    if (lecteur) lecteur.classList.remove("is-paused");

    marquerVue(story);
    construireBarres();
    peindreBarres(0);
    P.debut = window.performance.now();
    demarrerHorloge();
  }

  function storySuivante() {
    if (!P.ouvert) return;
    var groupe = P.groupes[P.gi];
    if (groupe && P.si < groupe.stories.length - 1) {
      P.si += 1;
      afficherStory();
      return;
    }
    if (P.gi < P.groupes.length - 1) {
      P.gi += 1;
      P.si = 0;
      afficherStory();
      return;
    }
    fermerLecteur();
  }

  function storyPrecedente() {
    if (!P.ouvert) return;
    if (P.si > 0) { P.si -= 1; afficherStory(); return; }
    if (P.gi > 0) {
      P.gi -= 1;
      P.si = Math.max(0, P.groupes[P.gi].stories.length - 1);
      afficherStory();
      return;
    }
   /* Première story : on la recommence depuis le début. */
    afficherStory();
  }

  function marquerVue(story) {
    if (!story || story.vue || story.mienne) return;
    story.vue = true;
    var url = route(attr("data-u-story-vue"), story.id);
    if (!url) return;
    api(url, { json: {} }).catch(function () {});
  }

  function marquerStoriesVues() {
    qa("[data-story-open]").forEach(function (bouton) {
      var auteur = entier(bouton.getAttribute("data-story-open"), 0);
      var groupe = null;
      (P.groupes || []).forEach(function (g) { if (g.auteur_id === auteur) groupe = g; });
      if (!groupe) return;
      var toutes = groupe.stories.every(function (s) { return s.vue || s.mienne; });
      if (toutes) bouton.classList.remove("is-new");
    });
  }

  /* ---- Appui long : un seul début, une seule fin, jamais bloqué ---- */
  function debutAppui(x, y, source) {
    if (!P.ouvert) return;
    annulerMinuteur();
    P.presse = { x: x, y: y, t: Date.now(), source: source };
    P.tenir = false;
    P.minuteur = window.setTimeout(function () {
      P.minuteur = 0;
      if (!P.ouvert || !P.presse || P.presse.source !== source) return;
      P.tenir = true;
      pauseStory("appui");
      if (navigator.vibrate) { try { navigator.vibrate(12); } catch (e) {} }
    }, APPUI_MS);
  }

  function finAppui(x, y, source) {
    if (!P.ouvert || !P.presse || P.presse.source !== source) return;
    annulerMinuteur();
    var depart = P.presse;
    var dx = x - depart.x;
    var dy = y - depart.y;
    var duree = Date.now() - depart.t;
    var tenait = P.tenir;
    P.presse = null;
    P.tenir = false;

    var geste = Math.max(Math.abs(dx), Math.abs(dy)) > SEUIL_GESTE;
    /* Un geste l'emporte toujours sur la pause : sinon un balayage un peu lent
       serait avalé par l'appui long. */
    if (geste) {
      if (P.pause && P.raison === "appui") reprendreStory("appui");
      if (Math.abs(dy) > Math.abs(dx) && dy > 0) { fermerLecteur(); return; }
      if (Math.abs(dx) >= Math.abs(dy)) { if (dx < 0) storySuivante(); else storyPrecedente(); return; }
      return;
    }
    if (tenait) {
      reprendreStory("appui");
      return;
    }
    if (duree > 700) return;      /* appui long interrompu : on ne navigue pas */
    var zone = toile ? toile.getBoundingClientRect() : null;
    if (!zone) return;
    var part = (x - zone.left) / Math.max(1, zone.width);
    if (part <= AVANCE_TAP) storyPrecedente();
    else if (part >= 1 - AVANCE_TAP) storySuivante();
    else basculerPause();
  }

  /** Le doigt glisse : on annule l'attente de l'appui long (ou on relance si la
      story avait déjà été mise en pause par l'appui). */
  function bougeAppui(x, y, source) {
    if (!P.ouvert || !P.presse || P.presse.source !== source) return;
    var dx = x - P.presse.x;
    var dy = y - P.presse.y;
    var distance = Math.max(Math.abs(dx), Math.abs(dy));
    if (distance > 14 && !P.tenir) annulerMinuteur();
    if (P.tenir && distance > SEUIL_GESTE) {
      P.presse.geste = true;
      P.tenir = false;
      reprendreStory("appui");
    }
  }

  function annulerAppui() {
    annulerMinuteur();
    var tenait = P.tenir;
    P.presse = null;
    P.tenir = false;
    if (tenait && P.ouvert && P.pause && P.raison === "appui") reprendreStory("appui");
  }

  function annulerMinuteur() {
    if (P.minuteur) { window.clearTimeout(P.minuteur); P.minuteur = 0; }
  }

  /* Un seul jeu d'écouteurs, posé une fois pour toutes : rien à retirer, donc
     aucun risque de doublon ni d'écouteur oublié. */
  var POINTEUR = !!window.PointerEvent;

  if (toile) {
    if (POINTEUR) {
      on(toile, "pointerdown", function (e) {
        if (e.button !== undefined && e.button !== 0) return;
        debutAppui(e.clientX, e.clientY, "pointer");
        if (P.presse) P.presse.id = e.pointerId;
      });
      on(toile, "dragstart", function (e) { e.preventDefault(); });
      if (window.matchMedia && window.matchMedia("(hover: none)").matches) {
        on(toile, "contextmenu", function (e) { e.preventDefault(); });
      }
    } else {
      on(toile, "touchstart", function (e) {
        var t = e.touches[0];
        if (!t) return;
        debutAppui(t.clientX, t.clientY, "tactile");
      }, { passive: true });
      on(toile, "mousedown", function (e) {
        if (e.button !== 0) return;
        debutAppui(e.clientX, e.clientY, "souris");
      });
    }
  }

  on(window, "pointerup", function (e) {
    if (P.presse && P.presse.source === "pointer") finAppui(e.clientX, e.clientY, "pointer");
  }, true);

  on(window, "pointercancel", function () {
    if (P.presse && P.presse.source === "pointer") annulerAppui();
  }, true);

  on(window, "touchend", function (e) {
    if (!P.presse || P.presse.source !== "tactile") return;
    var t = e.changedTouches && e.changedTouches[0];
    if (t) finAppui(t.clientX, t.clientY, "tactile");
    else annulerAppui();
  }, true);

  on(window, "touchcancel", function () {
    if (P.presse && P.presse.source === "tactile") annulerAppui();
  }, true);

  on(window, "mouseup", function (e) {
    if (P.presse && P.presse.source === "souris") finAppui(e.clientX, e.clientY, "souris");
  }, true);

  /* Une fenêtre qui perd le focus, un onglet qui passe en arrière-plan, une
     alerte système : toute interruption relâche l'appui. Jamais de blocage. */
  on(window, "blur", function () { if (P.ouvert) annulerAppui(); });

  /* Dernier filet : si le doigt n'est plus posé (bouton relâché) alors que le
     navigateur a perdu l'événement de relâchement, on le détecte au mouvement. */
  on(window, "pointermove", function (e) {
    if (!P.ouvert || !P.presse || P.presse.source !== "pointer") return;
    if (e.pointerId !== undefined && P.presse.id !== undefined &&
        e.pointerId !== P.presse.id) return;
    if (e.buttons === 0 && Date.now() - P.presse.t > 220) {
      finAppui(e.clientX, e.clientY, "pointer");
      return;
    }
    bougeAppui(e.clientX, e.clientY, "pointer");
  }, true);

  on(window, "touchmove", function (e) {
    if (!P.ouvert || !P.presse || P.presse.source !== "tactile") return;
    var t = e.touches && e.touches[0];
    if (t) bougeAppui(t.clientX, t.clientY, "tactile");
  }, { passive: true, capture: true });

  on(window, "mousemove", function (e) {
    if (!P.ouvert || !P.presse || P.presse.source !== "souris") return;
    bougeAppui(e.clientX, e.clientY, "souris");
  }, true);

  on(d, "visibilitychange", function () {
    if (!P.ouvert) return;
    if (d.hidden || d.visibilityState === "hidden") {
      annulerAppui();
      pauseStory("onglet");
    } else if (P.pause && P.raison === "onglet") {
      reprendreStory("onglet");
    }
  });

  on(window, "pagehide", function () { if (P.ouvert) fermerLecteur(); });

  /* Chien de garde : toutes les 1,2 s on vérifie qu'aucune pause n'est
     orpheline et que l'horloge tourne réellement quand elle le doit. */
  window.setInterval(function () {
    if (!P.ouvert) return;
    var visible = !d.hidden && d.visibilityState !== "hidden";
    if (P.pause && P.raison === "appui") {
      /* Appui perdu (événement avalé par le système) ou appui abandonné :
         la priorité est de ne jamais laisser la story figée. */
      var fantome = !P.presse || (Date.now() - P.presse.t) > 30000;
      if (fantome) {
        P.presse = null;
        P.tenir = false;
        annulerMinuteur();
        reprendreStory("appui");
      }
      return;
    }
    if (P.pause && P.raison === "saisie" && champReponse &&
        d.activeElement !== champReponse) { reprendreStory("saisie"); return; }
    if (P.pause && P.raison === "onglet" && visible) { reprendreStory("onglet"); return; }
    if (!P.pause && !P.debut && !P.raf) demarrerHorloge();
  }, 1200);

  /* ---- Boutons du lecteur ---- */
  on(q("#act-viewer-close"), "click", fermerLecteur);
  on(q("#act-viewer-next"), "click", function () { storySuivante(); });
  on(q("#act-viewer-prev"), "click", function () { storyPrecedente(); });
  on(boutonPause, "click", basculerPause);

  on(champReponse, "focusin", function () { pauseStory("saisie"); });
  on(champReponse, "focusout", function () {
    if (P.ouvert && P.pause && P.raison === "saisie") reprendreStory("saisie");
  });

  on(formulaireReponse, "submit", function (e) {
    e.preventDefault();
    var story = storyCourante();
    if (!story || !champReponse) return;
    var texte = champReponse.value.trim();
    if (!texte) { champReponse.focus(); return; }
    var cle = "story-reponse:" + story.id;
    if (!verrou(cle)) return;
    api(route(attr("data-u-story-repondre"), story.id), { json: { body: texte } })
      .then(function (reponse) {
        champReponse.value = "";
        message(reponse.message || "Réponse envoyée.", "success");
        if (champReponse.blur) champReponse.blur();
      })
      .catch(function (erreur) { message(erreur.message, "error"); })
      .then(function () {
        liberer(cle);
        if (P.ouvert && P.pause && P.raison === "saisie") reprendreStory("saisie");
      });
  });

  on(window, "keydown", function (e) {
    if (!P.ouvert) return;
    if (e.key === "Escape") { e.preventDefault(); fermerLecteur(); return; }
    if (d.activeElement === champReponse) return;
    if (e.key === "ArrowRight") { e.preventDefault(); storySuivante(); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); storyPrecedente(); }
    else if (e.key === " " || e.key === "Spacebar") { e.preventDefault(); basculerPause(); }
  });

  /* ======================================================================== */
  /* 7. Création d'une story                                                  */
  /* ======================================================================== */
  var champStory = q("#act-story-file");
  on(q("#act-story-add"), "click", function () { if (champStory) champStory.click(); });

  on(champStory, "change", function () {
    if (!champStory || !champStory.files || !champStory.files.length) return;
    var fichier = champStory.files[0];
    try { champStory.value = ""; } catch (e) {}
    if (fichier.size > LIMITES.video) {
      message("Ce fichier est trop lourd (maximum " + (LIMITES.video / 1048576) + " Mo).", "error");
      return;
    }
    ouvrirModale("Nouvelle story",
      '<div class="act-modal-body">' +
        '<p class="act-side-hint">Votre story sera visible 24 heures par la communauté.</p>' +
        '<label>Légende (facultatif)<input type="text" id="act-story-caption" maxlength="200" ' +
          'placeholder="Un mot sur cette story…"></label>' +
        '<p class="act-side-hint">' + echapper(fichier.name) + " · " +
          (fichier.size / 1048576).toFixed(1) + " Mo</p>" +
        '<div class="act-modal-foot">' +
        '<button type="button" class="act-btn act-btn--ghost" data-annuler>Annuler</button>' +
        '<button type="button" class="act-btn act-btn--primary" data-valider>Publier la story</button>' +
        "</div></div>", function (corps) {
          on(q("[data-annuler]", corps), "click", fermerModale);
          on(q("[data-valider]", corps), "click", function () {
            var legendeChamp = q("#act-story-caption", corps);
            var donnees = new FormData();
            donnees.append("file", fichier, fichier.name);
            donnees.append("caption", legendeChamp ? legendeChamp.value.trim() : "");
            var cle = "story:" + fichier.name + ":" + fichier.size;
            if (!verrou(cle)) return;
            api(attr("data-stories"), { body: donnees }).then(function (reponse) {
              fermerModale();
              message(reponse.message || "Story publiée.", "success");
              chargerGroupes(true).then(function () { rechargerStories(); });
            }).catch(function (erreur) {
              message(erreur.message, "error");
            }).then(function () { liberer(cle); });
          });
        });
  });

  /* Reconstruit la rangée de stories à partir des données réelles du serveur. */
  function rechargerStories() {
    var piste = q("#act-stories-track");
    if (!piste || !groupesStories) return;
    qa("[data-story-open]", piste).forEach(function (bouton) { bouton.remove(); });
    var modele = q(".act-story--add");
    var ancre = modele;
    groupesStories.forEach(function (groupe) {
      var bouton = d.createElement("button");
      bouton.type = "button";
      bouton.className = "act-story" + (groupe.toutes_vues ? "" : " is-new");
      bouton.setAttribute("data-story-open", groupe.auteur_id);
      bouton.setAttribute("aria-label", "Stories de " + groupe.auteur);
      var couverture = groupe.stories.length ? groupe.stories[0].url : "";
      var code = '<span class="act-story-preview" style="background-image:url(\'' +
        echapper(couverture) + "')\"></span>";
      code += '<span class="act-story-ring">' + (groupe.avatar
        ? '<img src="' + echapper(groupe.avatar) + '" alt="" class="avatar">'
        : echapper(groupe.auteur.slice(0, 2).toUpperCase())) + "</span>";
      code += '<span class="act-story-label">' + echapper(groupe.auteur) + "</span>";
      if (groupe.stories.length > 1) {
        code += '<span class="act-story-count">' + groupe.stories.length + "</span>";
      }
      bouton.innerHTML = code;
      if (ancre && ancre.parentNode === piste) {
        piste.insertBefore(bouton, ancre.nextSibling);
      } else {
        piste.appendChild(bouton);
      }
      ancre = bouton;
    });
  }

  /* ======================================================================== */
  /* 8. Finitions                                                             */
  /* ======================================================================== */
  on(d, "keydown", function (e) {
    if (e.key !== "Escape") return;
    if (modale && !modale.hidden) { fermerModale(); return; }
    if (compose && !compose.hidden) { fermerCompose(); return; }
    if (panneau && panneau.classList.contains("is-open")) { feuille(false); }
  });

  majBoutonPlus();
  ajusterMedias(fil);
  if (attr("data-a-suite") === "1") etat.suite = true;

  /* Rien à exposer : tout reste encapsulé, aucun global ajouté au fil. */
})();
