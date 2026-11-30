/* ==========================================================================
   Build 1.042.5 — « Mon formulaire se souvient de moi »

   Le formulaire d'inscription demande 26 informations, dont 17 obligatoires,
   sur une seule page. Jusqu'ici, une coupure de connexion, un téléphone qui
   s'éteint ou un onglet fermé par erreur faisait tout perdre : il fallait
   recommencer. C'est la première cause d'abandon, et elle touche exactement
   les personnes que ce site veut servir.

   Ce fichier fait trois choses, et rien d'autre :

   1. il garde la saisie dans le navigateur (localStorage), au fil de la
      frappe, pour que rien ne se perde ;
   2. il affiche l'avancement : « 7 sur 17 », avec le reste et un bouton qui
      mène directement à la première information manquante ;
   3. il efface le brouillon dès que le dossier est déposé.

   Ce qui n'est JAMAIS conservé : les deux mots de passe. Un navigateur
   partagé (cybercafé, ordinateur familial) ne doit pas pouvoir les retrouver.
   La liste des champs autorisés vient du serveur (`data-brouillon-champs`),
   jamais d'une décision prise ici.
   ========================================================================== */
(function () {
  "use strict";

  var formulaire = document.getElementById("formulaire");
  if (!formulaire) return;

  var CLE = formulaire.getAttribute("data-brouillon-cle") || "ticmaster.inscription.brouillon.v1";
  var DUREE_JOURS = parseInt(formulaire.getAttribute("data-brouillon-jours") || "90", 10);
  var gardes = (formulaire.getAttribute("data-brouillon-champs") || "")
    .split(",").map(function (n) { return n.trim(); }).filter(Boolean);

  /* --- 1. Le stockage, protégé contre les navigateurs qui le refusent -----
     Mode privé de certains navigateurs : localStorage lève une exception.
     Dans ce cas le formulaire doit continuer à fonctionner exactement comme
     avant — la sauvegarde est un confort, jamais une condition. */
  function lire() {
    try {
      var brut = window.localStorage.getItem(CLE);
      if (!brut) return null;
      var donnees = JSON.parse(brut);
      if (!donnees || typeof donnees !== "object") return null;
      if (donnees.date && (Date.now() - donnees.date) > DUREE_JOURS * 86400000) {
        window.localStorage.removeItem(CLE);
        return null;
      }
      return donnees;
    } catch (e) { return null; }
  }

  function ecrire(donnees) {
    try {
      donnees.date = Date.now();
      window.localStorage.setItem(CLE, JSON.stringify(donnees));
      return true;
    } catch (e) { return false; }
  }

  function effacer() {
    try { window.localStorage.removeItem(CLE); } catch (e) {}
  }

  /* --- 2. La lecture d'un champ, quel que soit son type ------------------ */
  function valeur_de(champ) {
    if (!champ) return "";
    if (champ.type === "checkbox") return champ.checked ? "1" : "";
    return champ.value || "";
  }

  function poser_valeur(champ, valeur) {
    if (!champ) return;
    if (champ.type === "checkbox") {
      champ.checked = valeur === "1" || valeur === "true" || valeur === "on";
    } else {
      champ.value = valeur;
    }
  }

  /* --- 3. La sauvegarde, au fil de la frappe ------------------------------
     On attend 250 ms après la dernière touche : écrire à chaque caractère
     userait la batterie et le quota du stockage pour rien. */
  var minuteur = null;
  function sauvegarder() {
    if (minuteur) window.clearTimeout(minuteur);
    minuteur = window.setTimeout(function () {
      var donnees = {};
      gardes.forEach(function (nom) {
        var champ = formulaire.querySelector('[name="' + nom + '"]');
        if (!champ) return;
        var valeur = valeur_de(champ);
        if (valeur !== "") donnees[nom] = valeur;
      });
      if (!Object.keys(donnees).length) { effacer(); return; }
      if (ecrire(donnees)) signaler_sauvegarde();
    }, 250);
  }

  function signaler_sauvegarde() {
    var temoin = document.querySelector("[data-brouillon-temoin]");
    if (!temoin) return;
    temoin.hidden = false;
    temoin.classList.add("is-vu");
  }

  /* --- 4. La restauration ------------------------------------------------- */
  function restaurer() {
    var donnees = lire();
    if (!donnees) return 0;
    var rendus = 0;
    gardes.forEach(function (nom) {
      var champ = formulaire.querySelector('[name="' + nom + '"]');
      if (!champ) return;
      // On n'écrase jamais ce que le serveur a renvoyé après une erreur : la
      // valeur du serveur est plus récente que le brouillon.
      if (valeur_de(champ) !== "") return;
      var valeur = donnees[nom];
      if (valeur === undefined || valeur === null || valeur === "") return;
      poser_valeur(champ, valeur);
      rendus++;
    });
    return rendus;
  }

  /* --- 5. L'avancement ----------------------------------------------------
     Le total des champs obligatoires est calculé par le serveur et posé dans
     `data-obligatoire="1"` sur chacun. On ne recompte donc pas les règles
     ici : elles vivent à un seul endroit, dans `inscriptions.CHAMPS`. */
  var obligatoires = Array.prototype.slice.call(
    formulaire.querySelectorAll('[data-obligatoire="1"]')
  );

  function est_rempli(champ) {
    if (champ.type === "checkbox") return champ.checked;
    // Une liste dont « Choisir… » (valeur vide) est sélectionnée n'est pas
    // remplie : compter le contraire ferait mentir la barre.
    return (champ.value || "").trim() !== "";
  }

  // Une liste pré-remplie par le gabarit n'a pas été choisie par la personne :
  // « Mon projet en Allemagne » arrive sur « Au Pair ». On ne la compte donc
  // pas comme une réponse tant qu'elle garde sa valeur d'arrivée.
  var depart = {};
  obligatoires.forEach(function (champ) {
    if (champ.tagName === "SELECT") depart[champ.name] = champ.value;
  });

  function a_ete_choisie(champ) {
    if (champ.tagName !== "SELECT") return true;
    if (!(champ.name in depart)) return true;
    return champ.value !== depart[champ.name];
  }

  function mettre_a_jour_avancement() {
    var barre = document.querySelector("[data-avancement-barre]");
    var texte = document.querySelector("[data-avancement-texte]");
    var bouton = document.querySelector("[data-avancement-suivant]");
    if (!barre && !texte) return;

    var faits = 0;
    var premier_vide = null;
    obligatoires.forEach(function (champ) {
      if (est_rempli(champ) && a_ete_choisie(champ)) { faits++; }
      else if (!premier_vide) { premier_vide = champ; }
    });

    var total = obligatoires.length;
    var reste = total - faits;
    var pourcent = total ? Math.round(faits * 100 / total) : 100;

    if (barre) {
      barre.style.width = pourcent + "%";
      barre.parentNode.setAttribute("aria-valuenow", String(pourcent));
    }
    if (texte) {
      var phrase;
      if (!total) { phrase = ""; }
      else if (reste === 0) { phrase = "Les " + total + " informations obligatoires sont remplies : tu peux envoyer."; }
      else if (faits === 0) { phrase = "Aucune des " + total + " informations obligatoires n'est encore remplie."; }
      else if (reste === 1) { phrase = faits + " sur " + total + " — il reste 1 information obligatoire."; }
      else { phrase = faits + " sur " + total + " — il reste " + reste + " informations obligatoires."; }
      texte.textContent = phrase;
    }
    if (bouton) {
      if (premier_vide && faits > 0) {
        bouton.hidden = false;
        bouton.setAttribute("data-vers", premier_vide.id || "");
        var nom = premier_vide.getAttribute("data-libelle") || "";
        bouton.textContent = nom ? "Aller à : " + nom : "Aller à la première information manquante";
      } else {
        bouton.hidden = true;
      }
    }
    document.body.classList.toggle("ins-complet", reste === 0 && total > 0);
  }

  /* --- 6. Le branchement -------------------------------------------------- */
  var rendus = restaurer();

  formulaire.addEventListener("input", function (evt) {
    sauvegarder();
    mettre_a_jour_avancement();
  });
  formulaire.addEventListener("change", function () {
    sauvegarder();
    mettre_a_jour_avancement();
  });

  // Le bouton « aller à la première information manquante ».
  var suivant = document.querySelector("[data-avancement-suivant]");
  if (suivant) {
    suivant.addEventListener("click", function (evt) {
      evt.preventDefault();
      var id = suivant.getAttribute("data-vers");
      var controle = id ? document.getElementById(id) : null;
      if (!controle) return;
      // On remonte au bloc du champ : c'est lui qui porte le libellé et le
      // message d'aide, donc c'est lui qu'il faut montrer.
      var bloc = controle.closest(".ins-champ") || controle.parentNode;
      if (bloc && bloc.scrollIntoView) {
        bloc.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      // Le focus vient après le défilement, sans le déranger.
      try { controle.focus({ preventScroll: true }); } catch (e) { try { controle.focus(); } catch (e2) {} }
    });
  }

  // Au moment de l'envoi : on efface le brouillon, le dossier est parti.
  formulaire.addEventListener("submit", function () { effacer(); });

  if (rendus > 0) {
    var avis = document.querySelector("[data-brouillon-repris]");
    if (avis) {
      avis.hidden = false;
      avis.textContent = rendus === 1
        ? "Nous avons retrouvé 1 information que tu avais déjà saisie."
        : "Nous avons retrouvé " + rendus + " informations que tu avais déjà saisies.";
    }
  }

  mettre_a_jour_avancement();

  /* --- 7. La barre ne doit jamais passer sous le bandeau -------------------
     Le bandeau du site est collant, et sa hauteur change avec la largeur de
     l'écran (112 px sur téléphone, 86 px sur ordinateur). La variable CSS
     `--topbar-h` annonce 58 px : elle décrit l'en-tête de l'intranet, pas
     celui du site public. On mesure donc la vraie hauteur, et on la repose à
     chaque redimensionnement. Sans cela, en défilant, la barre disparaissait
     sous le bandeau et ses chiffres devenaient invisibles. */
  function ajuster_decalage() {
    var bandeau = document.querySelector(".public-header");
    var barre = document.querySelector(".ins-avancement");
    if (!bandeau || !barre) return;
    var hauteur = Math.round(bandeau.getBoundingClientRect().height);
    if (hauteur > 0) barre.style.top = (hauteur + 6) + "px";
  }
  ajuster_decalage();
  window.addEventListener("resize", ajuster_decalage, { passive: true });
  window.addEventListener("orientationchange", ajuster_decalage, { passive: true });

  // Ceux qui reviennent plus tard, ou qui rouvrent l'onglet, ne doivent pas
  // attendre la première frappe pour voir s'afficher leur avancement.
  window.addEventListener("pageshow", function () {
    ajuster_decalage();
    mettre_a_jour_avancement();
  });
})();
