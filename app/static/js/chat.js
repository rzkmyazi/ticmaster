/* TIC MASTER — messagerie (polling, accusés, transfert) */
(function () {
  "use strict";

  var chat = document.getElementById("chat");
  if (!chat) return;

  var body = document.getElementById("chat-body");
  var form = document.getElementById("chat-form");
  var input = document.getElementById("chat-input");
  var room = chat.dataset.room || "general";
  var api = chat.dataset.api;
  var sendUrl = chat.dataset.send;
  var frappeUrl = chat.dataset.frappe || "";          /* build 1.034.0 */
  var nonLusUrl = chat.dataset.nonLus || "";
  var vue = chat.dataset.vue || "fil";               /* « liste » ou « fil » */
  var reactBase = chat.dataset.reactBase || "/api/messages";   /* V3.3 build 01 */
  var lastId = 0;
  var loading = false;

  /* Le jeton de sécurité vit dans la balise <meta name="csrf-token"> : on le
     lit ici pour que l'envoi fonctionne sur toutes les pages (battle, chat…). */
  function csrf() {
    if (window.TIC && window.TIC.csrf) return window.TIC.csrf();
    var meta = document.querySelector('meta[name="csrf-token"]');
    return (meta && meta.getAttribute("content")) || window.TIC_CSRF || "";
  }

  function toast(message, isError) {
    if (window.TIC && window.TIC.toast) {
      window.TIC.toast(message, isError ? "error" : "success");
    } else if (window.ticToast) {
      window.ticToast(message, isError);
    }
  }

  function timeLabel(iso) {
    if (!iso) return "";
    var date = new Date(iso);
    if (isNaN(date.getTime())) return iso;
    return date.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });
  }

  /* ===================================================================
     Build 1.033.0 — messagerie moderne
     Séparateurs de date, regroupement, réponse citée, recherche dans la
     conversation, visionneuse d'image. Aucune donnée inventée : tout est
     calculé à partir des messages réellement reçus.
     =================================================================== */

  var JOURS = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"];
  var MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
    "août", "septembre", "octobre", "novembre", "décembre"];

  function jourDe(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "";
    return d.getFullYear() + "-" + (d.getMonth() + 1) + "-" + d.getDate();
  }

  function libelleJour(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "";
    var auj = new Date();
    var hier = new Date();
    hier.setDate(auj.getDate() - 1);
    if (jourDe(iso) === jourDe(auj.toISOString())) return "Aujourd'hui";
    if (jourDe(iso) === jourDe(hier.toISOString())) return "Hier";
    var long = JOURS[d.getDay()] + " " + d.getDate() + " " + MOIS[d.getMonth()];
    if (d.getFullYear() !== auj.getFullYear()) long += " " + d.getFullYear();
    return long;
  }

  var total = 0;          // destinataires du salon (0 = pas d'accusé affiché)

  /* Envoyé → Reçu (arrivé au destinataire) → Lu (le destinataire l'a ouvert). */
  function receiptLabel(message) {
    if (!total) return "";
    var reads = message.reads || 0;
    if (total === 1) {
      if (reads) return "Lu";
      return message.delivered ? "Reçu" : "Envoyé";
    }
    if (!reads) return "Envoyé";
    return "Lu par " + reads + (reads < total ? "/" + total : "");
  }

  function drawReceipt(node, message) {
    var el = node.querySelector(".bubble-receipt");
    if (!el) return;
    el.textContent = receiptLabel(message);
    el.classList.toggle("is-read", (message.reads || 0) > 0);
    el.classList.toggle("is-delivered", !message.reads && !!message.delivered);
  }

  function setReceipt(node, info) {
    drawReceipt(node, { reads: info.reads, delivered: info.delivered });
  }

  function forwardButton(message) {
    var action = document.createElement("button");
    action.type = "button";
    action.className = "bubble-forward";
    action.dataset.forwardId = message.id;
    action.title = "Transférer ce message";
    action.setAttribute("aria-label", "Transférer ce message");
    action.innerHTML =
      '<svg class="ic" width="14" height="14" aria-hidden="true" focusable="false">' +
      '<use href="#i-forward"></use></svg>';
    return action;
  }

  /* --------------------------- Réactions emoji ---------------------------- */
  /* V3.3 build 01 : dans le salon général, tout le monde peut réagir à un
     message. Une seule réaction par personne : recliquer la retire. */
  var REACTIONS = [
    { kind: "love", emoji: "\u2764\ufe0f", label: "J'aime" },
    { kind: "haha", emoji: "\uD83D\uDE02", label: "Rire" },
    { kind: "fist", emoji: "\uD83D\uDC4A", label: "Bravo" },
    { kind: "sad", emoji: "\uD83D\uDE22", label: "Triste" },
    { kind: "angry", emoji: "\uD83D\uDE20", label: "Colère" }
  ];

  function reactionChips(message) {
    var row = document.createElement("div");
    row.className = "bubble-reactions";
    row.dataset.for = message.id;
    renderChips(row, message.reactions || []);
    return row;
  }

  function renderChips(row, reactions) {
    row.innerHTML = "";
    (reactions || []).forEach(function (reaction) {
      var chip = document.createElement("button");
      chip.type = "button";
      chip.className = "reaction-chip" + (reaction.mine ? " is-mine" : "");
      chip.dataset.kind = reaction.kind;
      chip.title = reaction.label + " · " + reaction.count;
      chip.innerHTML = "<span class=\"reaction-emoji\"></span><b></b>";
      chip.querySelector(".reaction-emoji").textContent = reaction.emoji;
      chip.querySelector("b").textContent = reaction.count;
      chip.addEventListener("click", function () { react(row.dataset.for, reaction.kind); });
      row.appendChild(chip);
    });

    var add = document.createElement("button");
    add.type = "button";
    add.className = "reaction-add";
    add.setAttribute("aria-label", "Réagir à ce message");
    add.title = "Réagir";
    add.textContent = "\uD83D\uDE0A+";
    add.addEventListener("click", function (event) {
      event.stopPropagation();
      var palette = row.querySelector(".reaction-palette");
      if (palette) { palette.remove(); return; }
      palette = document.createElement("div");
      palette.className = "reaction-palette";
      REACTIONS.forEach(function (reaction) {
        var bouton = document.createElement("button");
        bouton.type = "button";
        bouton.className = "reaction-key";
        bouton.title = reaction.label;
        bouton.setAttribute("aria-label", reaction.label);
        bouton.textContent = reaction.emoji;
        bouton.addEventListener("click", function () {
          react(row.dataset.for, reaction.kind);
          palette.remove();
        });
        palette.appendChild(bouton);
      });
      row.appendChild(palette);
    });
    row.appendChild(add);
  }

  function updateReactions(id, reactions) {
    var node = body.querySelector('.msg[data-id="' + id + '"] .bubble-reactions');
    if (node) renderChips(node, reactions || []);
  }

  function react(id, kind) {
    if (!id) return;
    fetch(reactBase + "/" + id + "/react", {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf() },
      body: JSON.stringify({ kind: kind, csrf_token: csrf() })
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (!data || !data.ok) {
          toast((data && data.error) || "Réaction impossible.", true);
          return;
        }
        updateReactions(data.id, data.reactions);
      })
      .catch(function () { toast("Connexion perdue. Réessayez.", true); });
  }

  /* Build 1.015.0 — pastille de rôle (couronne / bouclier / étoile) placée
     devant le nom, exactement comme sur la maquette fournie. */
  var ROLE_ICONS = { super_admin: "crown", admin: "shield", user: "star" };

  function roleChip(role, label) {
    var cle = ROLE_ICONS[role] ? role : "user";
    var chip = document.createElement("span");
    chip.className = "msg-role msg-role--" + cle;
    chip.innerHTML = '<svg class="ic" width="11" height="11" aria-hidden="true" ' +
      'focusable="false"><use href="#i-' + ROLE_ICONS[cle] + '"></use></svg>';
    var txt = document.createElement("span");
    txt.textContent = label || (cle === "user" ? "Élève" : cle === "admin" ? "Admin" : "Super Admin");
    chip.appendChild(txt);
    return chip;
  }

  /* Mini photo : la vraie photo de profil quand elle existe, sinon les
     initiales — avec la pastille verte de présence. */
  function userPhoto(sender, taille) {
    var box = document.createElement("span");
    box.className = "avatar avatar-" + (taille || "sm") + " msg-pic";
    if (sender.avatar) {
      var img = document.createElement("img");
      img.className = "avatar-img";
      img.src = sender.avatar;
      img.alt = "";
      img.loading = "lazy";
      box.appendChild(img);
    } else {
      box.style.setProperty("--hue", (sender.id * 47) % 360);
      var initials = document.createElement("span");
      initials.className = "avatar-initials";
      initials.textContent = sender.initials || "?";
      box.appendChild(initials);
    }
    if (sender.online) {
      var dot = document.createElement("span");
      dot.className = "avatar-dot avatar-dot--online";
      box.appendChild(dot);
    }
    return box;
  }

  function bubble(message) {
    var wrapper = document.createElement("div");
    wrapper.className = "msg" + (message.mine ? " is-mine" : "");
    if (message.id) wrapper.dataset.id = message.id;
    /* Repères de mise en page (build 1.033.0) : jour, auteur et heure servent
       ensuite à insérer les séparateurs de date et à regrouper les messages
       envoyés à la suite par la même personne. */
    wrapper.dataset.at = message.at || "";
    wrapper.dataset.jour = jourDe(message.at);
    wrapper.dataset.auteur = String((message.sender && message.sender.id) || "");
    wrapper.dataset.reply = message.reply && message.reply.id ? "1" : "0";

    if (!message.mine) wrapper.appendChild(userPhoto(message.sender, "sm"));

    var content = document.createElement("div");
    content.className = "msg-main";

    /* Nom + pastille de rôle au-dessus de la bulle */
    if (!message.mine) {
      var author = document.createElement("div");
      author.className = "msg-author";
      var nom = document.createElement("strong");
      nom.textContent = message.sender.name;
      author.appendChild(nom);
      author.appendChild(roleChip(message.sender.role, message.sender.role_label));
      content.appendChild(author);
    }

    var b = document.createElement("div");
    b.className = "bubble";

    /* Build 1.033.0 — réponse citée : un clic sur la citation ramène au
       message d'origine et le met en évidence une seconde. */
    if (message.reply) {
      var cite = document.createElement("button");
      cite.type = "button";
      cite.className = "bubble-quote" + (message.reply.missing ? " is-missing" : "");
      var qui = document.createElement("strong");
      qui.textContent = message.reply.author || "message supprimé";
      var quoi = document.createElement("span");
      quoi.textContent = message.reply.excerpt || "";
      cite.appendChild(qui);
      cite.appendChild(quoi);
      if (!message.reply.missing && message.reply.id) {
        cite.addEventListener("click", function () { allerAuMessage(message.reply.id); });
      } else {
        cite.disabled = true;
      }
      b.appendChild(cite);
    }

    if (message.forwarded) {
      var tag = document.createElement("span");
      tag.className = "bubble-forwarded";
      tag.textContent = "Message transféré de " + message.forwarded.author +
        (message.forwarded.at ? " · " + message.forwarded.at : "");
      b.appendChild(tag);
    }

    /* V3.3 build 03 — autocollant, cadeau, GIF et pièce jointe */
    var sticker = message.sticker;
    if (sticker && sticker.emoji) {
      var pastille = document.createElement("div");
      pastille.className = "bubble-sticker";
      pastille.textContent = sticker.emoji;
      b.classList.add("bubble--sticker");
      b.appendChild(pastille);
    }

    var gift = message.gift;
    if (gift && gift.emoji) {
      var cadeau = document.createElement("div");
      cadeau.className = "bubble-gift";
      cadeau.innerHTML = '<span class="bubble-gift-emoji"></span><span class="bubble-gift-txt"></span>';
      cadeau.querySelector(".bubble-gift-emoji").textContent = gift.emoji;
      cadeau.querySelector(".bubble-gift-txt").textContent = "Cadeau · " + (gift.label || "");
      b.classList.add("bubble--gift");
      b.appendChild(cadeau);
    }

    var piece = message.attachment;
    if (piece) {
      if (piece.expired || !piece.url) {
        var fini = document.createElement("div");
        fini.className = "bubble-attachment is-expired";
        fini.innerHTML = '<span class="bubble-attachment-ic">\u23F3</span>' +
          '<span class="bubble-attachment-meta"><strong></strong>' +
          '<small>Effacé définitivement après 1 heure (fichier de plus de 5 Mo).</small></span>';
        fini.querySelector("strong").textContent = piece.name || "Pièce jointe";
        b.appendChild(fini);
      } else if (piece.kind === "image" || piece.kind === "gif") {
        var lien = document.createElement("a");
        lien.className = "bubble-image";
        lien.href = piece.url;
        lien.target = "_blank";
        lien.rel = "noopener";
        var img = document.createElement("img");
        img.src = piece.url;
        img.alt = piece.name || "Image";
        img.loading = "lazy";
        /* Une image arrive sans hauteur connue : quand elle se dessine, on
           recolle la vue en bas si on y était déjà (sinon elle resterait
           cachée sous la zone de saisie). */
        img.addEventListener("load", function () { if (stickBottom) scrollDown(); });
        img.addEventListener("error", function () {
          lien.classList.add("is-broken");
        });
        lien.appendChild(img);
        b.appendChild(lien);
      } else {
        var doc = document.createElement("a");
        doc.className = "bubble-attachment";
        doc.href = piece.url;
        doc.rel = "noopener";
        doc.setAttribute("download", "");
        doc.innerHTML = '<span class="bubble-attachment-ic">\uD83D\uDCC4</span>' +
          '<span class="bubble-attachment-meta"><strong></strong><small></small></span>' +
          '<span class="bubble-attachment-dl">\u2B07\uFE0F</span>';
        doc.querySelector("strong").textContent = piece.name || "Fichier";
        doc.querySelector("small").textContent = (piece.size_label || "") +
          (piece.ttl_minutes ? " · effacé après 1 h" : "");
        b.appendChild(doc);
      }
    }

    if (message.body) {
      var text = document.createElement("span");
      text.className = "bubble-text";
      text.textContent = message.body;
      b.appendChild(text);
    }

    var meta = document.createElement("span");
    meta.className = "bubble-meta";
    meta.textContent = (message.mine ? "Vous · " : "") + timeLabel(message.at);

    content.appendChild(b);

    // Une seule ligne sous la bulle : auteur · heure, accusé, bouton de transfert
    var foot = document.createElement("div");
    foot.className = "bubble-foot";
    foot.appendChild(meta);
    if (message.mine) {
      var receipt = document.createElement("span");
      receipt.className = "bubble-receipt";
      foot.appendChild(receipt);
    }
    if (message.id) {
      var tools = document.createElement("div");
      tools.className = "bubble-tools";
      /* Build 1.033.0 — trois actions discrètes, visibles au survol (et
         toujours visibles au clavier, pour rester accessibles). */
      tools.appendChild(actionButton("reply", "Répondre à ce message", function () {
        demarrerReponse(message);
      }));
      tools.appendChild(actionButton("reaction", "Réagir à ce message", function () {
        var rangee = body.querySelector('.msg[data-id="' + message.id + '"] .bubble-reactions');
        var ajout = rangee ? rangee.querySelector(".reaction-add") : null;
        if (ajout) ajout.click();
      }));
      tools.appendChild(actionButton("copy", "Copier le texte", function () {
        copierTexte(message);
      }));
      tools.appendChild(forwardButton(message));
      foot.appendChild(tools);
    }
    content.appendChild(foot);
    if (message.id) content.appendChild(reactionChips(message));
    wrapper.appendChild(content);
    if (message.mine) drawReceipt(wrapper, message);
    return wrapper;
  }


  /* ===================================================================
     Build 1.034.0 — pastille de l'onglet Messages (comptage réel)
     =================================================================== */
  /* ====================================================================
     Build 1.036.0 — la vue téléphone mesure l'écran réel.
     La barre d'onglets et le clavier changent la hauteur disponible : on les
     mesure au lieu de les deviner, et on les publie en variables CSS que la
     feuille de style utilise pour le fil, la liste et le composeur. C'est ce
     qui garantit que le champ d'écriture reste visible et que le fil défile.
     ==================================================================== */
  function mesurerEcran() {
    var racine = document.documentElement;
    var barre = document.querySelector(".mobile-tabs");
    if (barre) {
      var h = Math.round(barre.getBoundingClientRect().height);
      if (h > 0) racine.style.setProperty("--mz-tabs-h", h + "px");
    }
    var vue = window.visualViewport;
    if (vue && vue.height) {
      racine.style.setProperty("--mz-vh", Math.round(vue.height) + "px");
    } else if (window.innerHeight) {
      racine.style.setProperty("--mz-vh", Math.round(window.innerHeight) + "px");
    }
  }

  mesurerEcran();
  window.addEventListener("resize", mesurerEcran);
  window.addEventListener("orientationchange", function () {
    window.setTimeout(mesurerEcran, 250);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", mesurerEcran);
    window.visualViewport.addEventListener("scroll", mesurerEcran);
  }
  /* Le clavier ouvert réduit l'écran : on laisse le navigateur finir sa mise
     en page, puis on re-mesure et on garde le dernier message visible. */
  if (input) {
    input.addEventListener("focus", function () {
      window.setTimeout(function () { mesurerEcran(); if (stickBottom) scrollDown(); }, 320);
    });
    input.addEventListener("blur", function () {
      window.setTimeout(mesurerEcran, 320);
    });
  }

  /* Sur téléphone, « Messages » vit dans la feuille « Plus » de la barre du
     bas : la pastille est donc posée sur l'onglet « Plus » ET sur la ligne
     « Messages » de la feuille. Aucune navigation n'est ajoutée. */
  var lienMessages = document.querySelector('.mobile-more-link[href$="/messages"]')
    || document.querySelector('.mobile-tabs a[href$="/messages"]');
  var ongletMessages = lienMessages && lienMessages.closest(".mobile-tabs")
    ? lienMessages
    : document.querySelector(".mobile-tab--more");

  function dessinerPastille(racine, nombre, classePosition) {
    if (!racine) return;
    var cible = classePosition ? racine.querySelector(".mobile-tab-icon") : racine;
    if (!cible) return;
    var pastille = cible.querySelector(".mz-tab-badge");
    if (!nombre) { if (pastille) pastille.remove(); return; }
    if (!pastille) {
      pastille = document.createElement("i");
      pastille.className = "mz-tab-badge" + (classePosition ? "" : " mz-tab-badge--ligne");
      cible.appendChild(pastille);
    }
    pastille.textContent = nombre > 99 ? "99+" : String(nombre);
  }

  function majPastille(nombre) {
    dessinerPastille(ongletMessages, nombre, true);
    dessinerPastille(lienMessages, nombre, false);
  }

  function rafraichirPastille() {
    if (!nonLusUrl) return;
    fetch(nonLusUrl, { credentials: "same-origin", headers: { "X-Requested-With": "XMLHttpRequest" } })
      .then(function (r) { return r.json(); })
      .then(function (data) { if (data && data.ok) majPastille(data.total || 0); })
      .catch(function () { /* réseau absent : la pastille garde sa valeur */ });
  }
  rafraichirPastille();
  window.setInterval(rafraichirPastille, 20000);

  /* ===================================================================
     Build 1.034.0 — « En train d'écrire… »
     Écriture réelle (une toutes les 4 s côté serveur), lecture dans la
     réponse du rafraîchissement. Aucune animation si le navigateur la refuse.
     =================================================================== */
  var frappeDerniere = 0;
  var minuteurFrappe = null;

  function signalerFrappe() {
    if (!frappeUrl || !input) return;
    var maintenant = Date.now();
    if (maintenant - frappeDerniere < 2500) return;
    frappeDerniere = maintenant;
    fetch(frappeUrl, {
      method: "POST",
      credentials: "same-origin",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf() },
      body: JSON.stringify({ room: room, csrf_token: csrf() })
    }).catch(function () { });
  }

  if (input) {
    input.addEventListener("input", function () {
      signalerFrappe();
      window.clearTimeout(minuteurFrappe);
      minuteurFrappe = window.setTimeout(signalerFrappe, 4000);
    }, { passive: true });
  }

  var ligneFrappe = null;
  function afficherFrappe(noms) {
    if (!body) return;
    if (!noms || !noms.length) {
      if (ligneFrappe) { ligneFrappe.hidden = true; }
      return;
    }
    if (!ligneFrappe) {
      ligneFrappe = document.createElement("div");
      ligneFrappe.className = "mz-typing";
      ligneFrappe.innerHTML = '<span class="mz-typing-dots"><i></i><i></i><i></i></span>' +
        '<span class="mz-typing-txt"></span>';
      body.appendChild(ligneFrappe);
    }
    var texte = noms.length === 1
      ? noms[0] + " est en train d'écrire…"
      : noms.slice(0, 2).join(" et ") + " écrivent…";
    ligneFrappe.querySelector(".mz-typing-txt").textContent = texte;
    ligneFrappe.hidden = false;
    if (stickBottom) body.scrollTop = body.scrollHeight;
  }

  /* ===================================================================
     Repères : séparateurs de date + regroupement (build 1.033.0)
     =================================================================== */

  /* Reconstruit, à partir du DOM courant, les séparateurs de jour et le
     regroupement. Idempotent : appelable après chaque ajout, y compris quand
     on remonte l'historique (les repères sont alors recalculés pour tous). */
  function reconstruireReperes() {
    if (!body) return;
    var anciens = body.querySelectorAll(".msgx-day");
    for (var i = 0; i < anciens.length; i++) anciens[i].remove();

    var messages = body.querySelectorAll(".msg");
    var jourPrecedent = null;
    for (var j = 0; j < messages.length; j++) {
      var msg = messages[j];
      var jour = msg.dataset.jour || "";
      if (jour && jour !== jourPrecedent) {
        var sep = document.createElement("div");
        sep.className = "msgx-day";
        sep.dataset.jour = jour;
        var barre = document.createElement("span");
        barre.textContent = libelleJour(msg.dataset.at);
        sep.appendChild(barre);
        body.insertBefore(sep, msg);
        jourPrecedent = jour;
      }
    }

    /* Regroupement : même auteur, même jour, cinq minutes au plus, et aucune
       citation (une citation rend le message autonome). */
    var precedent = null;
    var liste = body.querySelectorAll(".msg");
    for (var k = 0; k < liste.length; k++) {
      var courant = liste[k];
      courant.classList.remove("is-grouped");
      if (precedent) {
        var memeAuteur = precedent.dataset.auteur && precedent.dataset.auteur === courant.dataset.auteur;
        var memeJour = precedent.dataset.jour === courant.dataset.jour;
        var ecart = Math.abs(new Date(courant.dataset.at) - new Date(precedent.dataset.at));
        var court = !isNaN(ecart) && ecart <= 5 * 60 * 1000;
        var autonome = precedent.dataset.reply === "1" || courant.dataset.reply === "1";
        if (memeAuteur && memeJour && court && !autonome) courant.classList.add("is-grouped");
      }
      precedent = courant;
    }
  }

  /* ===================================================================
     Réponse citée (build 1.033.0)
     =================================================================== */
  var replyBox = document.getElementById("chat-reply");
  var replyWho = document.getElementById("chat-reply-who");
  var replyText = document.getElementById("chat-reply-text");
  var replyX = document.getElementById("chat-reply-x");
  var replyTarget = 0;

  function demarrerReponse(message) {
    if (!message || !message.id) return;
    replyTarget = message.id;
    if (replyBox) {
      if (replyWho) replyWho.textContent = "Réponse à " + ((message.sender && message.sender.name) || "ce message");
      if (replyText) {
        var apercu = (message.body || "").trim();
        if (!apercu) {
          apercu = message.sticker ? "Autocollant"
            : message.gift ? "Cadeau"
            : message.attachment ? (message.attachment.name || "Pièce jointe")
            : "Message";
        }
        replyText.textContent = apercu.slice(0, 90);
      }
      replyBox.hidden = false;
    }
    if (input) { input.focus(); }
  }

  function annulerReponse() {
    replyTarget = 0;
    if (replyBox) replyBox.hidden = true;
  }

  if (replyX) replyX.addEventListener("click", annulerReponse);

  /* Ramène au message d'origine (citation cliquée, ou résultat de recherche
     plus haut que la fenêtre chargée). */
  function allerAuMessage(id) {
    if (!id || !body) return;
    var cible = body.querySelector('.msg[data-id="' + id + '"]');
    if (!cible) { toast("Ce message n'est pas affiché. Remontez l'historique.", true); return; }
    cible.scrollIntoView({ block: "center", behavior: "smooth" });
    cible.classList.add("is-cible");
    window.setTimeout(function () { cible.classList.remove("is-cible"); }, 1600);
  }

  /* ===================================================================
     Actions d'un message : répondre, copier (build 1.033.0)
     =================================================================== */
  function actionButton(kind, label, action) {
    var bouton = document.createElement("button");
    bouton.type = "button";
    bouton.className = "bubble-act bubble-act--" + kind;
    bouton.title = label;
    bouton.setAttribute("aria-label", label);
    bouton.innerHTML = '<svg class="ic" width="14" height="14" aria-hidden="true" focusable="false">' +
      '<use href="#i-' + (kind === "reply" ? "received"
        : kind === "reaction" ? "heart" : "copy") + '"></use></svg>';
    bouton.addEventListener("click", function (event) {
      event.stopPropagation();
      action();
    });
    return bouton;
  }

  function copierTexte(message) {
    var texte = (message && message.body ? message.body : "").trim();
    if (!texte) { toast("Ce message ne contient pas de texte à copier.", true); return; }
    function reussi() { toast("Message copié."); }
    function echoue() { toast("Copie impossible sur ce navigateur.", true); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texte).then(reussi).catch(echoue);
      return;
    }
    var zone = document.createElement("textarea");
    zone.value = texte;
    zone.setAttribute("readonly", "");
    zone.style.position = "fixed";
    zone.style.opacity = "0";
    document.body.appendChild(zone);
    zone.select();
    try { document.execCommand("copy") ? reussi() : echoue(); }
    catch (e) { echoue(); }
    zone.remove();
  }

  /* ===================================================================
     Recherche DANS la conversation (build 1.033.0)
     =================================================================== */
  var findToggle = document.getElementById("msgx-find-toggle");
  var findBox = document.getElementById("msgx-find-box");
  var findInput = document.getElementById("msgx-find-input");
  var findCount = document.getElementById("msgx-find-count");
  var findPrev = document.getElementById("msgx-find-prev");
  var findNext = document.getElementById("msgx-find-next");
  var findClose = document.getElementById("msgx-find-close");
  var hits = [];
  var hitIndex = -1;

  function nettoyerSurlignage() {
    if (!body) return;
    var marques = body.querySelectorAll("mark.msgx-mark");
    for (var i = 0; i < marques.length; i++) {
      var marque = marques[i];
      var parent = marque.parentNode;
      if (!parent) continue;
      parent.replaceChild(document.createTextNode(marque.textContent), marque);
      parent.normalize();
    }
    var cibles = body.querySelectorAll(".is-courant-trouve");
    for (var j = 0; j < cibles.length; j++) cibles[j].classList.remove("is-courant-trouve");
    hits = [];
    hitIndex = -1;
  }

  function surligner(terme) {
    nettoyerSurlignage();
    var mot = (terme || "").trim();
    if (mot.length < 2) { majCompteurTrouves(); return; }
    var aiguille = mot.toLowerCase();
    var messages = body.querySelectorAll(".msg");
    for (var i = 0; i < messages.length; i++) {
      var zone = messages[i].querySelector(".bubble-text");
      if (!zone) continue;
      var texte = zone.textContent || "";
      var bas = texte.toLowerCase();
      if (bas.indexOf(aiguille) === -1) continue;

      var morceau = document.createDocumentFragment();
      var position = 0;
      var trouve;
      while ((trouve = bas.indexOf(aiguille, position)) !== -1) {
        if (trouve > position) morceau.appendChild(document.createTextNode(texte.slice(position, trouve)));
        var marque = document.createElement("mark");
        marque.className = "msgx-mark";
        marque.textContent = texte.slice(trouve, trouve + mot.length);
        morceau.appendChild(marque);
        position = trouve + mot.length;
      }
      if (position < texte.length) morceau.appendChild(document.createTextNode(texte.slice(position)));
      zone.textContent = "";
      zone.appendChild(morceau);
      hits.push(messages[i]);
    }
    if (hits.length) { hitIndex = hits.length - 1; marquerCourant(); }
    majCompteurTrouves();
  }

  function marquerCourant() {
    for (var i = 0; i < hits.length; i++) hits[i].classList.toggle("is-courant-trouve", i === hitIndex);
    if (hitIndex >= 0 && hits[hitIndex]) {
      hits[hitIndex].scrollIntoView({ block: "center", behavior: "smooth" });
    }
  }

  function majCompteurTrouves() {
    if (!findCount) return;
    if (!hits.length) {
      findCount.textContent = (findInput && findInput.value.trim().length >= 2) ? "aucun" : "";
      findCount.classList.remove("is-vide");
      if (findInput && findInput.value.trim().length >= 2) findCount.classList.add("is-vide");
      return;
    }
    findCount.classList.remove("is-vide");
    findCount.textContent = (hitIndex + 1) + " / " + hits.length;
  }

  function ouvrirRecherche() {
    if (!findBox) return;
    findBox.hidden = false;
    if (findToggle) findToggle.setAttribute("aria-expanded", "true");
    if (findInput) { findInput.focus(); findInput.select(); }
  }

  function fermerRecherche() {
    if (findBox) findBox.hidden = true;
    if (findToggle) findToggle.setAttribute("aria-expanded", "false");
    if (findInput) findInput.value = "";
    nettoyerSurlignage();
    majCompteurTrouves();
  }

  var minuterieTrouve = null;
  if (findToggle) {
    findToggle.addEventListener("click", function () {
      if (findBox && !findBox.hidden) fermerRecherche(); else ouvrirRecherche();
    });
  }
  if (findClose) findClose.addEventListener("click", fermerRecherche);
  if (findInput) {
    findInput.addEventListener("input", function () {
      window.clearTimeout(minuterieTrouve);
      minuterieTrouve = window.setTimeout(function () { surligner(findInput.value); }, 180);
    });
    findInput.addEventListener("keydown", function (event) {
      if (event.key === "Enter") {
        event.preventDefault();
        if (event.shiftKey) precedentTrouve(); else suivantTrouve();
      }
      if (event.key === "Escape") fermerRecherche();
    });
  }
  function suivantTrouve() {
    if (!hits.length) return;
    hitIndex = (hitIndex + 1) % hits.length;
    marquerCourant(); majCompteurTrouves();
  }
  function precedentTrouve() {
    if (!hits.length) return;
    hitIndex = (hitIndex - 1 + hits.length) % hits.length;
    marquerCourant(); majCompteurTrouves();
  }
  if (findNext) findNext.addEventListener("click", suivantTrouve);
  if (findPrev) findPrev.addEventListener("click", precedentTrouve);

  /* ===================================================================
     Visionneuse d'image (build 1.033.0)
     =================================================================== */
  var vision = document.getElementById("msgx-lightbox");
  var visionImg = document.getElementById("msgx-lightbox-img");
  var visionCap = document.getElementById("msgx-lightbox-cap");
  var visionX = document.getElementById("msgx-lightbox-x");
  /* La classe a changé en 1.034.0 (mz-lightbox) : on accepte les deux. */
  var visionBoite = document.getElementById("msgx-lightbox");

  function ouvrirVision(src, legende) {
    if (!vision || !visionImg) return;
    visionImg.src = src;
    visionImg.alt = legende || "Image du message";
    if (visionCap) visionCap.textContent = legende || "";
    vision.hidden = false;
    document.body.classList.add("vision-ouverte");
  }

  function fermerVision() {
    if (!vision) return;
    vision.hidden = true;
    if (visionImg) visionImg.removeAttribute("src");
    document.body.classList.remove("vision-ouverte");
  }

  if (visionX) visionX.addEventListener("click", fermerVision);
  if (vision) {
    vision.addEventListener("click", function (event) {
      if (event.target === vision) fermerVision();
    });
  }
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    if (vision && !vision.hidden) { fermerVision(); return; }
    if (findBox && !findBox.hidden) { fermerRecherche(); }
  });

  /* Build 1.034.0 — sur écran tactile, toucher une bulle révèle ses actions
     (le survol n'existe pas) ; toucher ailleurs les referme. */
  if (body) {
    body.addEventListener("click", function (event) {
      var msg = event.target.closest ? event.target.closest(".msg") : null;
      if (msg) {
        if (event.target.closest(".bubble-act") || event.target.closest(".bubble-forward")) return;
        var ouverts = body.querySelectorAll(".msg.is-actions");
        for (var i = 0; i < ouverts.length; i++) { if (ouverts[i] !== msg) ouverts[i].classList.remove("is-actions"); }
        msg.classList.add("is-actions");
      }
    });
  }

  /* Une image du fil s'ouvre dans la visionneuse, pas dans un nouvel onglet. */
  if (body) {
    body.addEventListener("click", function (event) {
      var lien = event.target.closest ? event.target.closest(".bubble-image") : null;
      if (!lien) return;
      event.preventDefault();
      var image = lien.querySelector("img");
      ouvrirVision(lien.getAttribute("href"), image ? image.getAttribute("alt") : "");
    });
  }

  /* On garde la vue en bas tant que la personne n'est pas remontée dans
     l'historique : une image qui finit de se charger ne doit jamais pousser le
     dernier message sous la zone de saisie. */
  var stickBottom = true;
  /* Build 1.032.0 — quand on relit plus haut, les messages qui arrivent ne
     doivent ni voler la vue ni passer inaperçus : on compte les nouveaux et on
     propose un bouton pour redescendre. */
  var jump = document.getElementById("chat-jump");
  var nouveaux = 0;

  function majSaut() {
    if (!jump) return;
    if (stickBottom || !nouveaux) {
      jump.hidden = true;
      return;
    }
    jump.hidden = false;
    jump.innerHTML = "\u2193 " + (nouveaux === 1 ? "1 nouveau message"
      : nouveaux + " nouveaux messages");
  }

  if (body) {
    body.addEventListener("scroll", function () {
      var bas = body.scrollHeight - body.scrollTop - body.clientHeight < 90;
      if (bas && !stickBottom) { nouveaux = 0; }
      stickBottom = bas;
      majSaut();
    }, { passive: true });
  }

  if (jump) {
    jump.addEventListener("click", function () { nouveaux = 0; scrollDown(); });
  }

  /* Build 1.032.0 — sur téléphone, la zone de saisie est fixée au-dessus de la
     barre d'onglets. Le fil doit donc s'arrêter JUSTE au-dessus d'elle, sinon
     les derniers messages passent dessous et deviennent illisibles. On mesure
     la place réellement disponible et on la pose en style ; au-delà de 900 px
     la mise en page normale reprend la main. */
  function ajusterFil() {
    /* Build 1.036.0 — cette fonction imposait au fil une hauteur calculée à
       partir de la position du composeur. Le composeur étant désormais dans le
       flux, ce calcul se mordait la queue (la hauteur du fil décidait de la
       position du composeur qui décidait de la hauteur du fil). La feuille de
       style fait ce travail en flex : on se contente d'effacer les anciennes
       valeurs en ligne qui pourraient subsister. */
    if (!body) return;
    body.style.maxHeight = "";
    body.style.paddingBottom = "";
    return;
  }

  function scrollDown() {
    if (!body) return;
    body.scrollTop = body.scrollHeight;
    stickBottom = true;
    nouveaux = 0;
    majSaut();
    /* Build 1.032.0 — sur téléphone, la hauteur du fil dépend d'une mise en
       page qui se termine après coup : on recolle une seconde fois au bas de
       la conversation une fois les styles appliqués, sinon le dernier message
       reste sous la zone de saisie. */
    if (window.requestAnimationFrame) {
      window.requestAnimationFrame(function () { body.scrollTop = body.scrollHeight; });
    }
  }



  /* Build 1.036.0 — un redimensionnement (clavier, rotation) ne doit plus
     ramener de force au dernier message si l'on est en train de relire plus
     haut : c'était la deuxième raison pour laquelle on ne pouvait pas faire
     défiler le fil. On ne recolle en bas que si l'on y était déjà. */
  window.addEventListener("resize", function () { ajusterFil(); if (stickBottom) scrollDown(); });
  window.addEventListener("orientationchange", function () {
    window.setTimeout(function () { ajusterFil(); if (stickBottom) scrollDown(); }, 260);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", function () { ajusterFil(); });
  }

  function load(initial) {
    if (loading) return;
    loading = true;
    fetch(api + "?room=" + encodeURIComponent(room) + "&after=" + (initial ? 0 : lastId), {
      credentials: "same-origin",
      headers: { "X-Requested-With": "XMLHttpRequest" }
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        loading = false;
        if (!data || !data.ok) return;
        if (typeof data.total === "number") total = data.total;
        if (data.reactions) {
          Object.keys(data.reactions).forEach(function (id) {
            updateReactions(id, data.reactions[id]);
          });
        }
        /* Build 1.034.0 — « en train d'écrire… » (donnée réelle du serveur) */
        afficherFrappe(data.typing);
        if (data.receipts || data.delivery) {
          var ids = Object.keys(Object.assign({}, data.receipts || {}, data.delivery || {}));
          ids.forEach(function (id) {
            var node = body.querySelector('.msg[data-id="' + id + '"]');
            if (node) setReceipt(node, {
              reads: (data.receipts || {})[id] || 0,
              delivered: !!(data.delivery || {})[id]
            });
          });
        }
        if (initial) {
          body.innerHTML = "";
          /* Le bouton n'apparaît que s'il reste vraiment de l'historique :
             une fenêtre pleine de 120 messages signifie qu'il y en a d'autres. */
          if (btnOlder) btnOlder.hidden = !(data.messages.length >= 120);
          if (!data.messages.length) {
            var empty = document.createElement("div");
            empty.className = "chat-empty";
            empty.textContent = "Aucun message pour le moment. Lancez la conversation !";
            body.appendChild(empty);
          }
        } else {
          var placeholder = body.querySelector(".chat-empty");
          if (placeholder && data.messages.length) placeholder.remove();
        }
        var ajoutes = 0;
        data.messages.forEach(function (message) {
          if (message.id > lastId) lastId = message.id;
          body.appendChild(bubble(message));
          ajoutes += 1;
          if (!initial && !message.mine) nouveaux += 1;
        });
        /* Build 1.033.0 — séparateurs de date et regroupement, recalculés
           sur l'ensemble du fil, mais SEULEMENT s'il y a du nouveau : les
           reconstruire à chaque rafraîchissement ferait sautiller la vue. */
        if (ajoutes) reconstruireReperes();
        /* On ne force le défilement que si la personne était déjà en bas. */
        if (initial) memoriserPlusAncien();
        if (data.messages.length) {
          if (stickBottom) scrollDown(); else majSaut();
          /* Build 1.032.0 — sur téléphone, la hauteur du fil n'est connue
             qu'une fois la feuille de style appliquée : on recolle au bas une
             seconde fois, sinon le dernier message reste hors de vue. */
          if (initial) {
            ajusterFil();
            window.setTimeout(function () { ajusterFil(); scrollDown(); }, 260);
          }
        }
      })
      .catch(function () { loading = false; });
  }

  /* ------------------- Pièce jointe en attente (privé) -------------------- */
  var fileInput = document.getElementById("chat-file");
  var draft = document.getElementById("chat-draft");
  var draftName = document.getElementById("chat-draft-name");
  var draftX = document.getElementById("chat-draft-x");
  var draftIc = document.getElementById("chat-draft-ic");
  var sheet = document.getElementById("chat-sheet");
  var plus = document.getElementById("chat-plus");
  var maxMo = parseFloat((form && form.dataset.maxMo) || "10");
  var MAX_BYTES = maxMo * 1024 * 1024;
  var pending = null;            // {file: File} ou null

  var draftImg = document.getElementById("chat-draft-img");
  var apercuUrl = null;

  /* Poids d'une pièce jointe, en français : « 812 Ko », « 3,4 Mo ». */
  function poidsLisible(octets) {
    if (!octets) return "0 Ko";
    if (octets < 1024 * 1024) return Math.max(1, Math.round(octets / 1024)) + " Ko";
    return (octets / (1024 * 1024)).toFixed(1).replace(".", ",") + " Mo";
  }

  function showDraft(file) {
    if (!draft) return;
    pending = file;
    draft.hidden = !file;
    if (file && draftName) {
      draftName.textContent = file.name + " · " + poidsLisible(file.size);
    }
    /* Build 1.034.0 — aperçu local de l'image AVANT l'envoi (rien ne part
       au serveur à ce stade : l'adresse est créée dans le navigateur). */
    if (apercuUrl) { window.URL.revokeObjectURL(apercuUrl); apercuUrl = null; }
    if (draftImg) {
      if (file && file.type && file.type.indexOf("image/") === 0) {
        apercuUrl = window.URL.createObjectURL(file);
        draftImg.src = apercuUrl;
        draftImg.hidden = false;
      } else {
        draftImg.removeAttribute("src");
        draftImg.hidden = true;
      }
    }
    if (draftIc) draftIc.hidden = !!(file && file.type && file.type.indexOf("image/") === 0);
    /* Le bandeau pousse le fil vers le haut : on garde le dernier message visible. */
    if (file) window.setTimeout(function () { if (stickBottom) scrollDown(); }, 60);
  }

  function closeSheet() {
    if (!sheet) return;
    sheet.hidden = true;
    if (plus) plus.setAttribute("aria-expanded", "false");
  }

  if (plus && sheet) {
    plus.addEventListener("click", function () {
      sheet.hidden = !sheet.hidden;
      plus.setAttribute("aria-expanded", sheet.hidden ? "false" : "true");
    });
    document.addEventListener("click", function (event) {
      if (sheet.hidden) return;
      if (sheet.contains(event.target) || plus.contains(event.target)) return;
      closeSheet();
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeSheet();
    });
  }

  if (fileInput) {
    fileInput.addEventListener("change", function () {
      var file = fileInput.files && fileInput.files[0];
      if (!file) return;
      if (file.size > MAX_BYTES) {
        toast("Fichier trop lourd : " + maxMo + " Mo au plus.", true);
        fileInput.value = "";
        return;
      }
      showDraft(file);
      closeSheet();
    });
  }
  if (draftX) {
    draftX.addEventListener("click", function () {
      showDraft(null);
      if (fileInput) fileInput.value = "";
    });
  }

  /* Envoi commun : un objet JSON, ou un FormData quand un fichier est joint. */
  function libererBouton() {
    /* Build 1.032.0 — un bouton de soumission désactivé empêche le navigateur
       de soumettre sur Entrée. On s'assure qu'il est toujours réutilisable. */
    var b = form ? form.querySelector('button[type="submit"]') : null;
    if (b) { b.disabled = false; b.classList.remove("is-loading"); b.removeAttribute("aria-busy"); }
  }

  function envoyer(charge, formData) {
    var options = {
      method: "POST",
      credentials: "same-origin",
      headers: { "X-CSRF-Token": csrf() }
    };
    if (formData) {
      options.body = formData;
    } else {
      options.headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(Object.assign({ csrf_token: csrf() }, charge));
    }
    return fetch(sendUrl, options)
      .then(function (r) { return r.json(); })
      .then(function (data) { libererBouton(); return data; })
      .catch(function (err) { libererBouton(); throw err; });
  }

  function poser(data) {
    if (data && data.ok) {
      ecrireBrouillon("");
      if (input) { input.value = ""; majCompteur(); }
      var placeholder = body.querySelector(".chat-empty");
      if (placeholder) placeholder.remove();
      body.appendChild(bubble(data.message));
      lastId = Math.max(lastId, data.message.id);
      reconstruireReperes();
      scrollDown();
      /* Build 1.037.0 — le module premium vide la sélection de destinataires
         et annonce à qui le message vient d'être envoyé. */
      if (window.mzApresEnvoi) window.mzApresEnvoi(data);
      return true;
    }
    toast((data && data.error) || "Envoi impossible.", true);
    return false;
  }

  /* Build 1.032.0 — le brouillon survit au changement de conversation.
     Changer de salon recharge la page : le texte en cours était perdu sans
     avertissement. Il est gardé dans le navigateur (jamais envoyé au serveur)
     et restitué au retour. */
  var CLE_BROUILLON = "ticmaster.brouillon." + (window.TIC && window.TIC.userId ? window.TIC.userId : "moi") + "." + room;

  function lireBrouillon() {
    try { return window.localStorage.getItem(CLE_BROUILLON) || ""; } catch (e) { return ""; }
  }
  function ecrireBrouillon(valeur) {
    try {
      if (valeur) window.localStorage.setItem(CLE_BROUILLON, valeur);
      else window.localStorage.removeItem(CLE_BROUILLON);
    } catch (e) { /* navigation privée : on continue sans brouillon */ }
  }

  var compteur = document.getElementById("chat-count");
  var LIMITE = 2000;

  function majCompteur() {
    if (!input) return;
    var n = (input.value || "").length;
    if (compteur) {
      /* N'apparaît qu'à l'approche de la limite : inutile de distraire. */
      compteur.hidden = n < LIMITE * 0.9;
      compteur.textContent = n + " / " + LIMITE;
      compteur.classList.toggle("is-plein", n >= LIMITE);
    }
  }

  if (input) {
    var brouillon = lireBrouillon();
    if (brouillon && !input.value) input.value = brouillon;
    majCompteur();
    input.addEventListener("input", function () {
      ecrireBrouillon(input.value);
      majCompteur();
    });
  }

  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var value = (input.value || "").trim();
      if (!value && !pending) return;
      if (pending) {
        var donnees = new FormData();
        donnees.append("attachment", pending);
        donnees.append("room", room);
        donnees.append("body", value);
        if (replyTarget) donnees.append("reply_to", replyTarget);
        /* Build 1.037.0 — message de classe adressé à certains élèves. */
        var ciblesJointes = (window.mzRecipients && window.mzRecipients()) || [];
        if (ciblesJointes.length) donnees.append("recipients", ciblesJointes.join(","));
        donnees.append("csrf_token", csrf());
        var fichier = pending;
        showDraft(null);
        input.value = "";
        if (fileInput) fileInput.value = "";
        envoyer(null, donnees).then(poser).catch(function () {
          showDraft(fichier);
          input.value = value;
          toast("Connexion perdue. Réessayez.", true);
        });
        return;
      }
      /* Build 1.037.0 — avant un envoi à une classe, on annonce le nombre
         exact de destinataires : un message collectif ne se rattrape pas. */
      var cibles = (window.mzRecipients && window.mzRecipients()) || [];
      var garde = window.mzConfirmer ? window.mzConfirmer(value, cibles) : Promise.resolve(true);
      garde.then(function (ok) {
        if (!ok) { return; }
        input.value = "";
        var charge = { room: room, body: value };
        if (replyTarget) charge.reply_to = replyTarget;
        if (cibles.length) charge.recipients = cibles;
        envoyer(charge).then(function (data) {
          if (poser(data)) annulerReponse(); else input.value = value;
        }).catch(function () {
          toast("Connexion perdue. Réessayez.", true);
          input.value = value;
        });
      });
    });
  }

  /* Boutons du tiroir : image, fichier, GIF, cadeau, autocollant */
  if (sheet) {
    sheet.addEventListener("click", function (event) {
      var bouton = event.target.closest("button");
      if (!bouton) return;

      if (bouton.dataset.pick === "image") {
        if (fileInput) { fileInput.accept = "image/png,image/jpeg,image/gif,image/webp"; fileInput.click(); }
        closeSheet();
        return;
      }
      if (bouton.dataset.pick === "file") {
        if (fileInput) {
          fileInput.accept = ".pdf,.doc,.docx,.ppt,.pptx,.xls,.xlsx,.txt,.csv,.zip";
          fileInput.click();
        }
        closeSheet();
        return;
      }
      if (bouton.dataset.gif) {
        var pause = bouton.innerHTML;
        bouton.innerHTML = "…";
        envoyer({ room: room, gif: bouton.dataset.gif }).then(function (data) {
          bouton.innerHTML = pause;
          poser(data);
          closeSheet();
        }).catch(function () { bouton.innerHTML = pause; toast("Connexion perdue. Réessayez.", true); });
        return;
      }
      if (bouton.dataset.gift) {
        envoyer({ room: room, gift: bouton.dataset.gift }).then(function (data) {
          poser(data);
          closeSheet();
        }).catch(function () { toast("Connexion perdue. Réessayez.", true); });
        return;
      }
      if (bouton.dataset.sticker) {
        envoyer({ room: room, sticker: bouton.dataset.sticker }).then(function (data) {
          poser(data);
          closeSheet();
        }).catch(function () { toast("Connexion perdue. Réessayez.", true); });
      }
    });
  }

  /* ------------------------- Transfert d'un message ------------------------- */
  var dialog = document.getElementById("forward-dialog");
  var dialogSelect = document.getElementById("forward-target");
  var dialogPreview = document.getElementById("forward-preview");
  var pendingId = null;

  function openForward(id) {
    if (!dialog || !dialogSelect) return;
    var node = body.querySelector('.msg[data-id="' + id + '"]');
    var text = node ? node.querySelector(".bubble-text") : null;
    pendingId = id;
    if (dialogPreview) dialogPreview.textContent = text ? "« " + text.textContent.slice(0, 120) + " »" : "";
    dialog.hidden = false;
    dialog.classList.add("is-open");
    document.body.classList.add("confirm-open");
    var first = dialogSelect.querySelector('option:not([disabled])');
    if (first) first.selected = true;
    dialogSelect.focus();
  }

  function closeForward() {
    if (dialog) {
      dialog.classList.remove("is-open");
      dialog.hidden = true;
    }
    document.body.classList.remove("confirm-open");
    pendingId = null;
  }

  if (dialog) {
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog || event.target.closest("[data-forward-close]")) closeForward();
      if (event.target.closest("[data-forward-send]")) {
        if (!pendingId || !dialogSelect) return;
        var target = dialogSelect.value;
        if (!target) return toast("Choisissez une destination.", true);
        fetch("/api/messages/forward", {
          method: "POST",
          credentials: "same-origin",
          headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf() },
          body: JSON.stringify({ message_id: pendingId, room: target, csrf_token: csrf() })
        })
          .then(function (r) { return r.json(); })
          .then(function (data) {
            if (!data || !data.ok) return toast((data && data.error) || "Transfert impossible.", true);
            closeForward();
            toast("Message transféré.");
            if (data.room === room) {
              var placeholder = body.querySelector(".chat-empty");
              if (placeholder) placeholder.remove();
              body.appendChild(bubble(data.message));
              lastId = Math.max(lastId, data.message.id);
              scrollDown();
            }
          })
          .catch(function () { toast("Connexion perdue. Réessayez.", true); });
      }
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !dialog.hidden) closeForward();
    });
  }

  body.addEventListener("click", function (event) {
    var button = event.target.closest("[data-forward-id]");
    if (button) {
      event.preventDefault();
      openForward(button.dataset.forwardId);
    }
  });

  // Sur téléphone, la bande des conversations défile : on amène la
  // conversation ouverte sous les yeux de l'utilisateur (sans déplacer la page).
  var strip = document.querySelector(".chat-rooms");
  var activeRoom = document.querySelector(".chat-room.is-active");
  /* Seulement quand la liste est une bande horizontale (téléphone) : sur
     ordinateur, ce recentrage décalait la colonne et rognait les libellés. */
  var bande = strip && window.getComputedStyle(strip).display === "flex";
  if (bande && activeRoom && strip.scrollWidth > strip.clientWidth + 4) {
    strip.scrollLeft = Math.max(0, activeRoom.offsetLeft - strip.clientWidth / 2 + activeRoom.offsetWidth / 2);
  }

  /* -------- Recherche de salon + nuancier d'emojis (build 1.015.0) ------- */
  var recherche = document.getElementById("msgx-q");
  var listeSalons = document.getElementById("msgx-rooms");
  var aucun = document.getElementById("msgx-noresult");
  /* Build 1.034.0 — la recherche de conversation fonctionne désormais sur les
     nouvelles lignes (`.mz-room`) et tient compte de la pastille active
     (Toutes / Groupes / Privés). */
  var pastilleActive = "tous";
  if (recherche && listeSalons) {
    var filtrer = function () {
      var q = recherche.value.trim().toLowerCase();
      var vus = 0;
      Array.prototype.forEach.call(listeSalons.querySelectorAll(".chat-room, .mz-room"), function (ligne) {
        var type = ligne.dataset.type || "";
        var bonType = pastilleActive === "tous"
          || (pastilleActive === "groupes" && type === "groupe")
          || (pastilleActive === "prives" && type === "prive");
        var texte = (ligne.dataset.search || ligne.textContent || "").toLowerCase();
        var montre = bonType && (!q || texte.indexOf(q) !== -1);
        ligne.hidden = !montre;
        if (montre) vus += 1;
      });
      Array.prototype.forEach.call(listeSalons.querySelectorAll(".msgx-group, .mz-group"), function (titre) {
        var suivant = titre.nextElementSibling, reste = false;
        while (suivant && !(suivant.classList.contains("msgx-group") || suivant.classList.contains("mz-group"))) {
          if ((suivant.classList.contains("chat-room") || suivant.classList.contains("mz-room"))
              && !suivant.hidden) { reste = true; break; }
          suivant = suivant.nextElementSibling;
        }
        titre.hidden = !reste;
      });
      if (aucun) aucun.hidden = vus > 0;
    };
    recherche.addEventListener("input", filtrer);

    /* Pastilles Toutes / Groupes / Privés */
    var puces = document.querySelectorAll(".mz-chip");
    for (var pc = 0; pc < puces.length; pc++) {
      puces[pc].addEventListener("click", function () {
        for (var k = 0; k < puces.length; k++) {
          puces[k].classList.remove("is-on");
          puces[k].setAttribute("aria-selected", "false");
        }
        this.classList.add("is-on");
        this.setAttribute("aria-selected", "true");
        pastilleActive = this.dataset.filtre || "tous";
        filtrer();
      });
    }
  }

  var emojiBtn = document.getElementById("msgx-emoji");
  var emojiPanel = document.getElementById("msgx-emoji-panel");
  if (emojiBtn && emojiPanel && input) {
    emojiBtn.addEventListener("click", function () {
      emojiPanel.hidden = !emojiPanel.hidden;
      emojiBtn.setAttribute("aria-expanded", emojiPanel.hidden ? "false" : "true");
    });
    emojiPanel.addEventListener("click", function (event) {
      var touche = event.target.closest("[data-emoji]");
      if (!touche) return;
      input.value += touche.dataset.emoji;
      input.focus();
      emojiPanel.hidden = true;
      emojiBtn.setAttribute("aria-expanded", "false");
    });
    document.addEventListener("click", function (event) {
      if (emojiPanel.hidden) return;
      if (emojiPanel.contains(event.target) || emojiBtn.contains(event.target)) return;
      emojiPanel.hidden = true;
      emojiBtn.setAttribute("aria-expanded", "false");
    });
  }

  /* Build 1.032.0 — remonter dans l'historique au-delà des 120 derniers
     messages. `before` est le plus petit identifiant affiché. */
  var btnOlder = document.getElementById("chat-older");
  var oldest = 0;

  function memoriserPlusAncien() {
    var premier = body ? body.querySelector(".msg[data-id]") : null;
    oldest = premier ? parseInt(premier.dataset.id, 10) || 0 : 0;
  }

  function chargerPlusAnciens() {
    if (!oldest || !btnOlder) return;
    btnOlder.disabled = true;
    fetch(api + "?room=" + encodeURIComponent(room) + "&before=" + oldest, {
      credentials: "same-origin", headers: { "X-Requested-With": "XMLHttpRequest" }
    })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        btnOlder.disabled = false;
        if (!data || !data.ok) return;
        if (!data.messages.length) { btnOlder.hidden = true; return; }
        var hauteurAvant = body.scrollHeight;
        var posAvant = body.scrollTop;
        /* On insère par le haut, dans l'ordre, sans toucher à la vue. */
        var ancre = body.firstChild;
        data.messages.forEach(function (message) {
          body.insertBefore(bubble(message), ancre);
        });
        body.scrollTop = posAvant + (body.scrollHeight - hauteurAvant);
        reconstruireReperes();
        memoriserPlusAncien();
        nouveaux = 0;
        majSaut();
      })
      .catch(function () { btnOlder.disabled = false; });
  }

  if (btnOlder) btnOlder.addEventListener("click", chargerPlusAnciens);

  if (body) load(true);
  // Messages : 4 s quand la conversation est regardée, 30 s quand l'onglet est
  // caché, et reprise immédiate au retour. `TIC.rythme` vit dans app.js ;
  // la minuterie classique reste le repli si ce fichier n'est pas chargé.
  if (window.TIC && window.TIC.rythme) {
    window.TIC.rythme(function () { load(false); }, 4000, 30000);
  } else {
    setInterval(function () { load(false); }, 4000);
  }
  // Les accusés évoluent même sans nouveau message : on les relit toutes les
  // 12 secondes (requête légère, uniquement le salon ouvert).
  setInterval(function () {
    fetch(api + "?room=" + encodeURIComponent(room) + "&after=0", { credentials: "same-origin" })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        if (!data || !data.ok) return;
        if (typeof data.total === "number") total = data.total;
        if (data.reactions) {
          Object.keys(data.reactions).forEach(function (id) {
            updateReactions(id, data.reactions[id]);
          });
        }
        var ids = Object.keys(Object.assign({}, data.receipts || {}, data.delivery || {}));
        ids.forEach(function (id) {
          var node = body.querySelector('.msg[data-id="' + id + '"]');
          if (node) setReceipt(node, {
            reads: (data.receipts || {})[id] || 0,
            delivered: !!(data.delivery || {})[id]
          });
        });
      })
      .catch(function () {});
  }, 12000);
})();
