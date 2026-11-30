/* ==========================================================================
   TIC MASTER — comportements généraux
   Aupairworld MADA
   ========================================================================== */
(function () {
  "use strict";

  var TIC = (window.TIC = window.TIC || {});

  /* ---------- Utilitaires ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function on(el, evt, fn, opts) { if (el) el.addEventListener(evt, fn, opts); }

  function csrf() {
    var meta = $('meta[name="csrf-token"]');
    return meta ? meta.getAttribute("content") : "";
  }
  TIC.csrf = csrf;

  /* ---------- Rythme adaptatif des rafraîchissements (build 1.005.5) -------
     Un onglet caché ou laissé de côté ne doit pas continuer à interroger le
     serveur au même rythme qu'un onglet réellement regardé : on ralentit, et
     on rafraîchit immédiatement dès que la personne revient. Aucune minuterie
     orpheline : `arreter()` arrête définitivement la boucle. */
  function rythme(tache, actifMs, veilleMs) {
    var minuterie = null;
    var arrete = false;
    var actif = Math.max(1000, actifMs || 20000);
    var veille = Math.max(actif, veilleMs || actif * 5);
    function visible() { return !document.hidden && document.visibilityState !== "hidden"; }
    function planifier(delai) {
      window.clearTimeout(minuterie);
      if (arrete) return;
      minuterie = window.setTimeout(tourner, Math.max(800, delai));
    }
    function tourner() {
      if (arrete) return;
      if (!visible()) { planifier(veille); return; }   // onglet caché : on patiente
      try { tache(); } catch (e) { /* une panne réseau ne fige pas la boucle */ }
      planifier(actif);
    }
    function auRetour() {
      if (arrete) return;
      if (!visible()) { planifier(veille); return; }
      try { tache(); } catch (e) {}
      planifier(actif);
    }
    on(document, "visibilitychange", auRetour);
    on(window, "focus", auRetour);
    planifier(actif);
    return {
      arreter: function () { arrete = true; window.clearTimeout(minuterie); },
      actif: actif,
      veille: veille
    };
  }
  TIC.rythme = rythme;

  /* ---------- Toasts ---------- */
  function toast(message, kind, timeout) {
    var root = $("#toast-root");
    if (!root) return;
    var icons = {
      success: '<svg class="ic" width="17" height="17" aria-hidden="true"><use href="#i-check-circle"></use></svg>',
      error: '<svg class="ic" width="17" height="17" aria-hidden="true"><use href="#i-alert"></use></svg>',
      info: '<svg class="ic" width="17" height="17" aria-hidden="true"><use href="#i-info"></use></svg>'
    };
    var el = document.createElement("div");
    el.className = "toast toast--" + (kind || "info");
    el.setAttribute("role", kind === "error" ? "alert" : "status");
    el.innerHTML = (icons[kind] || icons.info) + "<span></span>";
    el.querySelector("span").textContent = message;
    root.appendChild(el);
    window.setTimeout(function () {
      el.classList.add("is-out");
      window.setTimeout(function () { el.remove(); }, 260);
    }, timeout || 3800);
  }
  TIC.toast = toast;
  // Ancien nom utilisé par battle.js / chat.js / exam.js : conservé pour que
  // les messages d'erreur s'affichent enfin (ils étaient silencieux).
  window.ticToast = function (message, isError) {
    toast(message, isError ? "error" : "success");
  };

  /* ---------- Thème clair / sombre ---------- */
  function currentTheme() {
    return document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
  }
  /* Build 1.041.7 — `enregistrer` distingue deux gestes très différents :
     - l'élève clique sur la bascule → c'est un CHOIX, on l'enregistre ;
     - la page s'affiche et applique le thème courant → on n'enregistre RIEN,
       sinon un simple chargement créerait un « choix » qui empêcherait
       ensuite de suivre le mode sombre du téléphone. C'était le vrai défaut :
       `boot()` appelait `applyTheme()` qui écrivait `light` dans localStorage
       dès la première visite, et le réglage du système n'était plus jamais lu. */
  function applyTheme(theme, enregistrer) {
    document.documentElement.setAttribute("data-theme", theme);
    if (enregistrer) {
      try { localStorage.setItem("tic-theme", theme); } catch (e) {}
    }
    var meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", theme === "light" ? "#fdf8ec" : "#171310");
    $$("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", theme === "light" ? "true" : "false");
      btn.setAttribute("title", theme === "light" ? "Passer en thème sombre" : "Passer en thème clair");
      var shell = btn.querySelector(".theme-btn-icon");
      if (shell) shell.innerHTML = '<svg class="ic" width="18" height="18" aria-hidden="true"><use href="#i-' + (theme === "light" ? "sun" : "moon") + '"></use></svg>';
    });
  }
  TIC.theme = {
    get: currentTheme,
    set: function (theme) { applyTheme(theme, true); },          // choix explicite
    appliquer: function (theme) { applyTheme(theme, false); },  // affichage
    toggle: function () { applyTheme(currentTheme() === "light" ? "dark" : "light", true); }
  };

  /* Build 1.041.7 — le téléphone change de thème (le soir, par exemple) : on
     suit, mais seulement si la personne n'a jamais fait de choix explicite. */
  try {
    var mediaSombre = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
    if (mediaSombre) {
      var suivreSysteme = function (e) {
        var enregistre = null;
        try { enregistre = localStorage.getItem("tic-theme"); } catch (err) {}
        var duProfil = document.documentElement.getAttribute("data-theme-pref") || "";
        if (enregistre === "light" || enregistre === "dark") return;
        if (duProfil === "light" || duProfil === "dark") return;
        applyTheme(e.matches ? "dark" : "light", false);
      };
      if (mediaSombre.addEventListener) mediaSombre.addEventListener("change", suivreSysteme);
      else if (mediaSombre.addListener) mediaSombre.addListener(suivreSysteme);
    }
  } catch (err) {}

  /* ---------- Menu latéral (mobile) ---------- */
  function initSidebar() {
    var sidebar = $("#sidebar");
    var overlay = $("#sidebar-overlay");
    var toggle = $("#sidebar-toggle");
    if (!sidebar || !toggle) return;

    function open(openIt) {
      sidebar.classList.toggle("is-open", openIt);
      if (overlay) overlay.classList.toggle("is-open", openIt);
      toggle.setAttribute("aria-expanded", openIt ? "true" : "false");
      document.body.style.overflow = openIt && window.innerWidth < 901 ? "hidden" : "";
      if (openIt) {
        var first = sidebar.querySelector(".nav-link");
        if (first) first.focus();
      }
    }
    on(toggle, "click", function () { open(!sidebar.classList.contains("is-open")); });
    on(overlay, "click", function () { open(false); });
    $$("[data-sidebar-close]").forEach(function (el) { on(el, "click", function () { open(false); }); });
    $$(".nav-link", sidebar).forEach(function (link) {
      on(link, "click", function () { if (window.innerWidth < 901) open(false); });
    });
    on(document, "keydown", function (e) {
      if (e.key === "Escape" && sidebar.classList.contains("is-open")) open(false);
    });
    on(window, "resize", function () {
      if (window.innerWidth > 900 && sidebar.classList.contains("is-open")) open(false);
    });
  }

  /* ---------- Alertes / briques refermables ---------- */
  function initDismiss() {
    document.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-dismiss]");
      if (!btn) return;
      var box = btn.closest(".alert, .toast");
      if (!box) return;
      box.classList.add("is-out");
      window.setTimeout(function () { box.remove(); }, 200);
    });
    $$(".alert[data-auto-dismiss]").forEach(function (el) {
      window.setTimeout(function () {
        el.classList.add("is-out");
        window.setTimeout(function () { el.remove(); }, 220);
      }, parseInt(el.getAttribute("data-auto-dismiss"), 10) || 7000);
    });
  }

  /* ---------- Afficher / masquer le mot de passe ---------- */
  function initPasswordToggles() {
    $$("[data-pw-toggle]").forEach(function (btn) {
      on(btn, "click", function () {
        var input = document.getElementById(btn.getAttribute("data-pw-toggle"));
        if (!input) return;
        var show = input.type === "password";
        input.type = show ? "text" : "password";
        btn.setAttribute("aria-label", show ? "Masquer le mot de passe" : "Afficher le mot de passe");
        btn.setAttribute("aria-pressed", show ? "true" : "false");
        btn.innerHTML = '<svg class="ic" width="18" height="18" aria-hidden="true"><use href="#i-' + (show ? "eye-off" : "eye") + '"></use></svg>';
        input.focus();
      });
    });
  }

  /* ---------- Copier dans le presse-papiers ---------- */
  function initCopy() {
    document.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-copy]");
      if (!btn) return;
      var value = btn.getAttribute("data-copy");
      var target = btn.getAttribute("data-copy-target");
      if (target) {
        var input = document.getElementById(target);
        if (input) value = input.value || input.textContent;
      }
      if (!value) return;
      var done = function () { toast("Copié dans le presse-papiers.", "success", 2200); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(value).then(done, function () { toast("Copie impossible sur ce navigateur.", "error"); });
      } else {
        var ta = document.createElement("textarea");
        ta.value = value; ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); done(); } catch (err) { toast("Copie impossible.", "error"); }
        ta.remove();
      }
    });
  }

  /* ---------- Confirmations (boîte de dialogue intégrée) ----------
     Les navigateurs Android peuvent supprimer définitivement window.confirm()
     (case « Empêcher cette page de créer d'autres boîtes de dialogue ») : le
     formulaire ne partait alors plus jamais — « Suspendre », « Réinitialiser »
     et « Supprimer » semblaient cassés. On dessine donc la confirmation dans
     la page : elle ne peut pas être bloquée, elle est accessible et lisible
     sur téléphone. */
  var confirmBox = null;
  var confirmCallback = null;
  var confirmPreviousFocus = null;

  function buildConfirmBox() {
    var box = document.createElement("div");
    box.className = "confirm-backdrop";
    box.setAttribute("hidden", "");
    box.innerHTML =
      '<div class="confirm-dialog" role="dialog" aria-modal="true" ' +
        'aria-labelledby="confirm-title" aria-describedby="confirm-text">' +
        '<span class="confirm-icon" aria-hidden="true">' +
          '<svg class="ic" width="22" height="22"><use href="#i-alert-triangle"></use></svg>' +
        '</span>' +
        '<h2 class="confirm-title" id="confirm-title">Confirmation</h2>' +
        '<p class="confirm-text" id="confirm-text"></p>' +
        '<div class="confirm-actions">' +
          '<button type="button" class="btn btn-outline" data-confirm-cancel>Annuler</button>' +
          '<button type="button" class="btn btn-primary" data-confirm-ok>Confirmer</button>' +
        '</div>' +
      '</div>';
    document.body.appendChild(box);

    on(box.querySelector("[data-confirm-cancel]"), "click", function () { closeConfirm(false); });
    on(box.querySelector("[data-confirm-ok]"), "click", function () { closeConfirm(true); });
    on(box, "click", function (e) { if (e.target === box) closeConfirm(false); });
    on(document, "keydown", function (e) {
      if (box.hasAttribute("hidden")) return;
      if (e.key === "Escape") { e.preventDefault(); closeConfirm(false); }
      if (e.key === "Tab") {
        var focusables = [box.querySelector("[data-confirm-cancel]"), box.querySelector("[data-confirm-ok]")];
        var index = focusables.indexOf(document.activeElement);
        e.preventDefault();
        var next = e.shiftKey ? index - 1 : index + 1;
        if (next < 0) next = focusables.length - 1;
        if (next >= focusables.length) next = 0;
        focusables[next].focus();
      }
    });
    return box;
  }

  function closeConfirm(accepted) {
    if (!confirmBox || confirmBox.hasAttribute("hidden")) return;
    confirmBox.classList.remove("is-open");
    confirmBox.setAttribute("hidden", "");
    document.body.classList.remove("confirm-open");
    var callback = confirmCallback;
    confirmCallback = null;
    if (confirmPreviousFocus && confirmPreviousFocus.focus) {
      try { confirmPreviousFocus.focus({ preventScroll: true }); } catch (e) {}
    }
    confirmPreviousFocus = null;
    if (accepted && typeof callback === "function") callback();
  }

  function askConfirm(question, options, callback) {
    options = options || {};
    try {
      if (!confirmBox) confirmBox = buildConfirmBox();
      confirmBox.querySelector(".confirm-text").textContent = question;
      confirmBox.querySelector(".confirm-title").textContent = options.title || "Confirmation";
      var ok = confirmBox.querySelector("[data-confirm-ok]");
      ok.textContent = options.ok || "Confirmer";
      ok.className = "btn " + (options.danger ? "btn-danger" : "btn-primary");
      confirmBox.querySelector(".confirm-icon").className =
        "confirm-icon" + (options.danger ? " confirm-icon--danger" : "");
      confirmCallback = callback;
      confirmPreviousFocus = document.activeElement;
      confirmBox.removeAttribute("hidden");
      document.body.classList.add("confirm-open");
      // petit délai : l'animation d'ouverture doit être déclenchée après l'affichage
      window.setTimeout(function () { confirmBox.classList.add("is-open"); }, 16);
      confirmBox.querySelector("[data-confirm-cancel]").focus();
      return true;
    } catch (err) {
      // Environnement très ancien : on retombe sur la boîte native
      var fallback = window.confirm ? window.confirm(question) : true;
      if (fallback && typeof callback === "function") callback();
      return false;
    }
  }
  TIC.askConfirm = askConfirm;

  function optionsFor(el, suffix) {
    return {
      title: el.getAttribute("data-confirm-title" + suffix) || "Confirmation",
      ok: el.getAttribute("data-confirm-ok" + suffix) || "Confirmer",
      danger: el.getAttribute("data-confirm-danger") === "1"
    };
  }

  function initConfirm() {
    // Formulaires : on intercepte avant l'envoi.
    document.addEventListener("submit", function (e) {
      var form = e.target;
      var question = form.getAttribute("data-confirm");
      if (!question || form.dataset.confirmed === "1") return;
      e.preventDefault();
      e.stopPropagation();
      askConfirm(question, optionsFor(form, ""), function () {
        form.dataset.confirmed = "1";
        if (typeof form.requestSubmit === "function") {
          form.requestSubmit();
        } else {
          form.submit();
        }
      });
    }, true);

    // Liens : même boîte de dialogue.
    document.addEventListener("click", function (e) {
      var link = e.target.closest("a[data-confirm]");
      if (!link || link.dataset.confirmed === "1") return;
      e.preventDefault();
      e.stopPropagation();
      askConfirm(link.getAttribute("data-confirm"), optionsFor(link, ""), function () {
        link.dataset.confirmed = "1";
        link.click();
      });
    });
  }

  /* ---------- État de chargement des formulaires ---------- */
  function resetFormButtons() {
    // Android : au retour depuis l'historique (bfcache), un bouton déjà cliqué
    // resterait grisé — on le réactive systématiquement.
    $$("form .btn.is-loading, form button[type=submit][disabled]").forEach(function (btn) {
      btn.disabled = false;
      btn.classList.remove("is-loading");
      btn.removeAttribute("aria-busy");
      var label = btn.querySelector(".btn-label");
      if (label && btn.dataset.labelInitial) {
        label.textContent = btn.dataset.labelInitial;
        delete btn.dataset.labelInitial;
      }
    });
  }

  function initForms() {
    window.addEventListener("pageshow", resetFormButtons);
    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "visible") resetFormButtons();
    });
    $$("form").forEach(function (form) {
      if (form.hasAttribute("data-no-loading")) return;
      on(form, "submit", function () {
        if (form.dataset.confirmed === "1" || !form.getAttribute("data-confirm")) {
          var btn = form.querySelector('button[type="submit"], input[type="submit"]');
          if (btn && !form.querySelector(".quiz-option")) {
            btn.classList.add("is-loading");
            btn.disabled = true;
            btn.setAttribute("aria-busy", "true");
            // Indicateur de chargement : le libellé laisse place à « Connexion en cours… »
            var label = btn.querySelector(".btn-label");
            if (label && btn.dataset.loading && !btn.dataset.labelInitial) {
              btn.dataset.labelInitial = label.textContent;
              label.textContent = btn.dataset.loading;
            }
            window.setTimeout(function () {
              btn.disabled = false;
              btn.classList.remove("is-loading");
              btn.removeAttribute("aria-busy");
              if (label && btn.dataset.labelInitial) {
                label.textContent = btn.dataset.labelInitial;
                delete btn.dataset.labelInitial;
              }
            }, 9000);
          }
        }
      });
    });
  }

  /* ---------- QCM : sélection visuelle ---------- */
  function initQuiz() {
    document.addEventListener("change", function (e) {
      var input = e.target;
      if (input.type !== "radio" || !input.closest(".quiz-option")) return;
      var name = input.name;
      $$('input[type="radio"][name="' + CSS.escape(name) + '"]').forEach(function (r) {
        var label = r.closest(".quiz-option");
        if (label) label.classList.toggle("is-selected", r.checked);
      });
      var form = input.closest("form");
      if (form) {
        var counter = form.querySelector("[data-answered]");
        if (counter) {
          var total = form.querySelectorAll("input[type=radio]").length
            - form.querySelectorAll("input[type=radio]:checked").length;
          counter.textContent = total === 0 ? "Toutes les questions ont une réponse." : total + " question(s) sans réponse";
        }
      }
    });
    $$(".quiz-option input[type=radio]:checked").forEach(function (r) {
      var label = r.closest(".quiz-option");
      if (label) label.classList.add("is-selected");
    });
  }

  /* ---------- Compteurs animés ---------- */
  function initCounters() {
    var nodes = $$("[data-count-to]");
    if (!nodes.length) return;
    if (!("IntersectionObserver" in window)) {
      nodes.forEach(function (n) { n.textContent = n.getAttribute("data-count-to"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var node = entry.target;
        io.unobserve(node);
        var target = parseFloat(node.getAttribute("data-count-to")) || 0;
        var start = performance.now();
        var dur = 900;
        function step(now) {
          var p = Math.min(1, (now - start) / dur);
          var eased = 1 - Math.pow(1 - p, 3);
          node.textContent = Math.round(target * eased).toLocaleString("fr-FR");
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.4 });
    nodes.forEach(function (n) { io.observe(n); });
  }

  /* ---------- Apparition au défilement ---------- */
  /* Build 1.026.0 — correction d'un vrai défaut : tout était mis en pause,
     y compris les blocs très éloignés. Sur une longue page (tableau de bord
     élève) l'impression et les captures sortaient avec de GRANDS VIDES, et
     un observateur muet laissait le contenu invisible pour de bon.
     Règles nouvelles :
       • au chargement, ce qui est déjà à l'écran (ou juste dessous) s'anime
         tout de suite — jamais mis en pause ;
       • le reste s'anime au défilement ;
       • filet de sécurité : tout est relancé au bout de 2,5 s, à l'impression,
         et si l'observateur ne répond pas ;
       • `prefers-reduced-motion` : aucune mise en pause. */
  function initReveal() {
    var nodes = $$(".reveal");
    if (!nodes.length) return;

    var repos = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var toutRelancer = function () {
      nodes.forEach(function (n) { n.style.animationPlayState = "running"; });
    };
    if (repos || !("IntersectionObserver" in window)) { toutRelancer(); return; }

    var limite = window.innerHeight * 1.6;
    var attente = [];
    nodes.forEach(function (n) {
      if (n.getBoundingClientRect().top < limite) return;   // déjà visible : on ne touche à rien
      n.style.animationPlayState = "paused";
      attente.push(n);
    });

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.style.animationPlayState = "running";
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08 });
    attente.forEach(function (n) { io.observe(n); });

    window.addEventListener("beforeprint", toutRelancer);
    setTimeout(toutRelancer, 2500);
  }

  /* ---------- Barre supérieure : ombre au défilement ---------- */
  function initScrollShadow() {
    var bar = $(".topbar");
    if (!bar) return;
    var update = function () {
      bar.classList.toggle("is-scrolled", window.scrollY > 6);
    };
    on(window, "scroll", update, { passive: true });
    update();
  }

  /* ---------- Recherche rapide (raccourci /) ---------- */
  function initShortcuts() {
    on(document, "keydown", function (e) {
      if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
      var tag = (e.target.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select" || e.target.isContentEditable) return;
      var search = $('input[type="search"]');
      if (search) { e.preventDefault(); search.focus(); search.select(); }
    });
  }

  /* ---------- Application installable (Android / iOS) ---------- */
  var deferredPrompt = null;
  function initInstall() {
    window.addEventListener("beforeinstallprompt", function (e) {
      e.preventDefault();
      deferredPrompt = e;
      $$("[data-install-app]").forEach(function (b) { b.hidden = false; });
    });
    document.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-install-app]");
      if (!btn) return;
      if (!deferredPrompt) {
        toast("Utilisez le menu du navigateur « Installer l'application ».", "info", 5200);
        return;
      }
      deferredPrompt.prompt();
      deferredPrompt.userChoice.then(function () {
        deferredPrompt = null;
        btn.hidden = true;
      });
    });
  }

  /* ---------- Service worker (PWA) ---------- */
  function initServiceWorker() {
    if (!("serviceWorker" in navigator)) return;
    var secure = location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1";
    if (!secure) return;
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/service-worker.js").catch(function () { /* silencieux */ });
    });
  }

  /* ---------- État hors ligne ---------- */
  function initOffline() {
    on(window, "offline", function () { toast("Connexion perdue — certaines actions seront indisponibles.", "error", 6000); });
    on(window, "online", function () { toast("Connexion rétablie.", "success"); });
  }

  /* ---------- Copie de lien de partage ---------- */
  function initShareLink() {
    on(document, "click", function (e) {
      var btn = e.target.closest("[data-share]");
      if (!btn) return;
      var url = btn.getAttribute("data-share") || location.href;
      if (navigator.share) {
        navigator.share({ title: document.title, url: url }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () { toast("Lien copié.", "success"); });
      }
    });
  }


  /* ---------- Onglets du profil ---------- */
  function initTabs() {
    var links = $$("[data-tab-link]");
    if (!links.length) return;
    var panels = $$("[data-tab-panel]");
    function show(name) {
      links.forEach(function (link) {
        var active = link.getAttribute("data-tab-link") === name;
        link.classList.toggle("is-active", active);
        link.setAttribute("aria-selected", active ? "true" : "false");
      });
      panels.forEach(function (panel) {
        panel.classList.toggle("is-active", panel.getAttribute("data-tab-panel") === name);
      });
    }
    links.forEach(function (link) {
      on(link, "click", function (e) {
        e.preventDefault();
        var name = link.getAttribute("data-tab-link");
        show(name);
        if (window.history && history.replaceState) history.replaceState(null, "", "#" + name);
      });
    });
    var initial = (window.location.hash || "").replace("#", "");
    show(initial === "fil" ? "fil" : "infos");
  }

  /* ---------- Fil d'actualité : publier, réagir, commenter ---------- */
  function postJson(url, payload) {
    return window.fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf() },
      credentials: "same-origin",
      body: JSON.stringify(payload || {})
    }).then(function (res) { return res.json().then(function (data) { return { ok: res.ok, data: data }; }); });
  }

  function refreshFeed(feed) {
    var url = feed.getAttribute("data-refresh");
    if (!url) return window.Promise ? window.Promise.resolve() : null;
    return window.fetch(url, { credentials: "same-origin", headers: { "X-Requested-With": "fetch" } })
      .then(function (res) { return res.json(); })
      .then(function (data) { if (data && data.html) feed.innerHTML = data.html; })
      .catch(function () {});
  }

  function initFeed() {
    var feed = $("#feed");
    var form = $("#post-form");
    if (!feed && !form) return;

    /* Publication */
    if (form) {
      var fileInput = $("#post-image");
      var preview = $("#post-preview");
      var fileName = $("#post-file-name");
      var errBox = $("#post-error");
      var submit = $("#post-submit");

      on(fileInput, "change", function () {
        var file = fileInput.files && fileInput.files[0];
        if (!file) {
          if (preview) { preview.hidden = true; preview.querySelector("img").removeAttribute("src"); }
          if (fileName) fileName.textContent = "Aucun fichier sélectionné";
          return;
        }
        if (fileName) fileName.textContent = file.name;
        if (preview && file.type.indexOf("image/") === 0) {
          var url = URL.createObjectURL(file);
          preview.querySelector("img").src = url;
          preview.hidden = false;
        }
      });

      on(form, "submit", function (e) {
        e.preventDefault();
        if (errBox) errBox.hidden = true;
        var body = form.querySelector('textarea[name="body"]');
        var hasFile = fileInput && fileInput.files && fileInput.files.length;
        if ((!body || !body.value.trim()) && !hasFile) {
          if (errBox) { errBox.textContent = "Écrivez un message ou ajoutez une photo."; errBox.hidden = false; }
          return;
        }
        var btn = submit;
        if (btn) { btn.disabled = true; btn.classList.add("is-loading"); }
        window.fetch(form.getAttribute("data-endpoint"), {
          method: "POST",
          headers: { "X-CSRF-Token": csrf() },
          credentials: "same-origin",
          body: new FormData(form)
        }).then(function (res) {
          return res.json().then(function (data) { return { ok: res.ok, data: data }; });
        }).then(function (result) {
          if (!result.ok) {
            if (errBox) { errBox.textContent = (result.data && result.data.error) || "Publication impossible."; errBox.hidden = false; }
            return;
          }
          form.reset();
          if (preview) { preview.hidden = true; preview.querySelector("img").removeAttribute("src"); }
          if (fileName) fileName.textContent = "Aucun fichier sélectionné";
          toast("Publication ajoutée.", "success");
          return refreshFeed(feed);
        }).catch(function () {
          if (errBox) { errBox.textContent = "Erreur réseau, réessayez."; errBox.hidden = false; }
        }).then(function () {
          if (btn) { btn.disabled = false; btn.classList.remove("is-loading"); }
        });
      });
    }

    /* Clics délégués dans le fil (survit aux rafraîchissements) */
    on(document, "click", function (e) {
      var react = e.target.closest ? e.target.closest("[data-react]") : null;
      if (react) {
        var postId = react.getAttribute("data-post");
        postJson("/api/posts/" + postId + "/react", { kind: react.getAttribute("data-react") })
          .then(function (result) {
            if (!result.ok) { toast((result.data && result.data.error) || "Réaction impossible.", "error"); return; }
            var bar = document.querySelector('[data-react-bar="' + postId + '"]');
            if (bar) {
              $$("[data-react]", bar).forEach(function (b) {
                var active = b.getAttribute("data-react") === result.data.current;
                b.classList.toggle("is-active", active);
                b.setAttribute("aria-pressed", active ? "true" : "false");
              });
            }
            var holder = document.querySelector('[data-reaction-summary="' + postId + '"]');
            if (holder) {
              if (!result.data.summary.length) {
                holder.innerHTML = '<span class="text-muted">Aucune réaction</span>';
              } else {
                holder.innerHTML = result.data.summary.map(function (item) {
                  return '<span class="rchip" title="' + item.label + '">' + item.emoji + "<b>" + item.count + "</b></span>";
                }).join("");
              }
            }
          });
        return;
      }

      var toggle = e.target.closest ? e.target.closest("[data-comment-toggle]") : null;
      if (toggle) {
        var box = document.querySelector('[data-comments="' + toggle.getAttribute("data-comment-toggle") + '"]');
        if (box) {
          box.hidden = !box.hidden;
          if (!box.hidden) {
            var field = box.querySelector('input[name="body"]');
            if (field) field.focus();
          }
        }
        return;
      }

      var del = e.target.closest ? e.target.closest("[data-post-delete]") : null;
      if (del) {
        var cible = del.getAttribute("data-post-delete");
        askConfirm("Supprimer définitivement cette publication ?", { danger: true, ok: "Supprimer" },
          function () {
            postJson("/api/posts/" + cible + "/delete", {})
              .then(function (result) {
                if (!result.ok) { toast((result.data && result.data.error) || "Suppression impossible.", "error"); return; }
                toast("Publication supprimée.", "success");
                return refreshFeed(feed);
              });
          });
      }
    });

    /* Commentaires */
    on(document, "submit", function (e) {
      var commentForm = e.target.closest ? e.target.closest("[data-comment-form]") : null;
      if (!commentForm) return;
      e.preventDefault();
      var field = commentForm.querySelector('input[name="body"]');
      var body = field ? field.value.trim() : "";
      if (!body) return;
      var postId = commentForm.getAttribute("data-comment-form");
      field.value = "";
      postJson("/api/posts/" + postId + "/comment", { body: body })
        .then(function (result) {
          if (!result.ok) {
            toast((result.data && result.data.error) || "Commentaire refusé.", "error");
            if (field) field.value = body;
            return;
          }
          refreshFeed(feed).then(function () {
            var box = document.querySelector('[data-comments="' + postId + '"]');
            if (box) box.hidden = false;
          });
        });
    });
  }

  /* ---------- Démarrage ---------- */

  /* ---------- Notifications ----------
     Le panneau est rendu par le serveur (texte déjà nettoyé) ; ici on le
     rafraîchit sans recharger la page : toutes les 25 s, à l'ouverture du
     panneau et au retour sur l'onglet. Chaque action (lire, tout lire,
     supprimer) reprend le compteur renvoyé par le serveur : le badge, le
     sous-titre du panneau et le compteur du menu restent synchronisés. */
  var notifState = { latest: 0, timer: null, ouverte: false, premier: true,
                     initialise: false, items: null, unread: 0, total: 0 };

  function notifRoot() { return $("#notif-root"); }
  function notifPanel() { return $("#notif-panel"); }

  function notifCountLabel(count) {
    if (!count) return "À jour";
    return count + " non lue" + (count > 1 ? "s" : "");
  }

  function setNotifBadge(count) {
    count = parseInt(count, 10) || 0;
    notifState.unread = count;
    var badge = $("#notif-badge");
    var toggle = $("#notif-toggle");
    var sousTitre = $("#notif-head-count");
    var tout = $("#notif-read-all");
    if (badge) {
      if (count > 0) {
        badge.textContent = count > 99 ? "99+" : String(count);
        badge.removeAttribute("hidden");
      } else {
        badge.setAttribute("hidden", "");
      }
    }
    if (toggle) {
      toggle.setAttribute("aria-label", count > 0
        ? "Notifications (" + count + " non lues)" : "Notifications");
      if (count > 0) toggle.classList.add("has-news");
      else toggle.classList.remove("has-news");
    }
    if (sousTitre) sousTitre.textContent = notifCountLabel(count);
    if (tout) {
      if (count > 0) tout.removeAttribute("hidden");
      else tout.setAttribute("hidden", "");
    }
    document.querySelectorAll(".nav-count").forEach(function (el) {
      if (count > 0) {
        el.textContent = count > 99 ? "99+" : String(count);
        el.removeAttribute("hidden");
      } else {
        el.setAttribute("hidden", "");
      }
    });
  }

  function notifIcon(name, size) {
    var propre = String(name || "bell").toLowerCase().replace(/[^a-z0-9-]/g, "") || "bell";
    var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", "ic");
    svg.setAttribute("width", size || 17);
    svg.setAttribute("height", size || 17);
    svg.setAttribute("aria-hidden", "true");
    var use = document.createElementNS("http://www.w3.org/2000/svg", "use");
    use.setAttribute("href", "#i-" + propre);
    svg.appendChild(use);
    return svg;
  }

  function notifSpan(className, texte) {
    var el = document.createElement("span");
    el.className = className;
    if (texte !== undefined && texte !== null) el.textContent = texte;
    return el;
  }

  function notifDeleteForm(item) {
    var form = document.createElement("form");
    form.className = "notif-del-form";
    form.method = "post";
    form.action = "/notifications/" + item.id + "/supprimer";
    form.setAttribute("data-notif-delete", String(item.id));
    var jeton = document.createElement("input");
    jeton.type = "hidden";
    jeton.name = "csrf_token";
    jeton.value = csrf();
    form.appendChild(jeton);
    var bouton = document.createElement("button");
    bouton.type = "submit";
    bouton.className = "notif-del";
    bouton.title = "Supprimer cette notification";
    bouton.setAttribute("aria-label", "Supprimer la notification « " + (item.title || "") + " »");
    bouton.appendChild(notifIcon("trash", 14));
    form.appendChild(bouton);
    return form;
  }

  function renderNotifEmpty(list) {
    var vide = document.createElement("li");
    vide.className = "notif-empty";
    var pastille = notifSpan("notif-empty-ic");
    pastille.appendChild(notifIcon("bell", 20));
    vide.appendChild(pastille);
    var titre = document.createElement("strong");
    titre.textContent = "Tout est à jour";
    vide.appendChild(titre);
    vide.appendChild(notifSpan("", "Les annonces, messages et battles apparaîtront ici."));
    list.appendChild(vide);
  }

  /* Construit une ligne du panneau — uniquement avec textContent : aucun
     contenu venu du serveur n'est interprété comme du HTML. */
  function renderNotifList(items) {
    var list = $("#notif-list");
    if (!list) return;
    list.textContent = "";
    if (!items || !items.length) { renderNotifEmpty(list); return; }

    items.forEach(function (item) {
      var li = document.createElement("li");
      li.className = "notif-item" + (item.read ? "" : " is-unread");
      li.dataset.id = String(item.id);

      var a = document.createElement("a");
      a.className = "notif-link";
      a.setAttribute("href", item.url || "/notifications");
      a.setAttribute("data-notif-open", "");
      if (!item.read) a.setAttribute("aria-label", (item.title || "") + " (non lue)");

      var ic = notifSpan("notif-ic notif-ic--" + (item.kind || "system"));
      ic.appendChild(notifIcon(item.icon, 17));

      var boite = notifSpan("notif-txt");
      var haut = notifSpan("notif-top");
      var titre = document.createElement("strong");
      titre.className = "notif-title";
      titre.textContent = item.title || "Notification";
      haut.appendChild(titre);
      if (!item.read) {
        var point = notifSpan("notif-dot");
        point.setAttribute("aria-label", "Non lue");
        haut.appendChild(point);
      }
      boite.appendChild(haut);

      if (item.body) boite.appendChild(notifSpan("notif-body", item.body));

      var meta = notifSpan("notif-meta");
      meta.appendChild(notifSpan("notif-kind", item.label || "Notification"));
      meta.appendChild(notifSpan("notif-sep", "·"));
      var quand = document.createElement("time");
      quand.textContent = item.at || "";
      if (item.iso) quand.setAttribute("datetime", item.iso);
      meta.appendChild(quand);
      boite.appendChild(meta);

      a.appendChild(ic);
      a.appendChild(boite);
      li.appendChild(a);
      li.appendChild(notifDeleteForm(item));
      list.appendChild(li);
    });
  }

  function notifFetch(url, options) {
    return fetch(url, options).then(function (r) {
      return r.json().catch(function () { return null; }).then(function (data) {
        return { status: r.status, ok: r.ok, data: data };
      });
    });
  }

  function markAllRead() {
    notifFetch("/api/notifications/tout-lire", {
      method: "POST",
      headers: { "X-CSRF-Token": csrf(), "Content-Type": "application/json" },
      body: "{}"
    }).then(function (res) {
      if (!res.data || !res.data.ok) return;
      setNotifBadge(res.data.count || 0);
      if (notifState.items) {
        notifState.items.forEach(function (item) { item.read = true; });
        renderNotifList(notifState.items);
      }
      toast("Toutes les notifications sont marquées comme lues.", "success", 2600);
    }).catch(function () {});
  }

  function markOneRead(id) {
    if (!id) return;
    fetch("/api/notifications/" + encodeURIComponent(id) + "/lue", {
      method: "POST",
      headers: { "X-CSRF-Token": csrf(), "Content-Type": "application/json" },
      body: "{}",
      keepalive: true                     // la navigation ne coupe pas la requête
    }).catch(function () {});
  }

  function deleteNotification(form) {
    var id = form.getAttribute("data-notif-delete");
    if (!id) return;
    var bouton = form.querySelector("button");
    if (bouton) bouton.disabled = true;
    notifFetch("/api/notifications/" + encodeURIComponent(id), {
      method: "DELETE",
      headers: { "X-CSRF-Token": csrf(), "Accept": "application/json" }
    }).then(function (res) {
      if (!res.data || !res.data.ok) {
        if (bouton) bouton.disabled = false;
        toast((res.data && res.data.error) || "Suppression impossible.", "error");
        return;
      }
      var li = form.closest(".notif-item");
      if (li) li.remove();
      notifState.items = (notifState.items || []).filter(function (item) {
        return String(item.id) !== String(id);
      });
      if (!notifState.items.length) renderNotifList([]);
      setNotifBadge(res.data.count || 0);
      toast("Notification supprimée.", "success", 2200);
    }).catch(function () {
      if (bouton) bouton.disabled = false;
    });
  }

  function openNotifPanel(open) {
    var panel = notifPanel();
    var toggle = $("#notif-toggle");
    if (!panel || !toggle) return;
    notifState.ouverte = open;
    if (open) {
      panel.removeAttribute("hidden");
      toggle.setAttribute("aria-expanded", "true");
      window.setTimeout(function () { panel.classList.add("is-open"); }, 10);
      if (notifState.items) renderNotifList(notifState.items);
      pollNotifications();       // données fraîches : le panneau n'est jamais en retard
    } else {
      panel.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      window.setTimeout(function () {
        if (!notifState.ouverte) panel.setAttribute("hidden", "");
      }, 160);
    }
  }

  function pollNotifications() {
    if (document.hidden) return;
    var url = "/api/notifications";
    // Premier appel : sans « since » (aucune bannière). Ensuite on demande les
    // nouveautés, même quand le compteur est à zéro.
    if (notifState.initialise) url += "?since=" + notifState.latest;
    fetch(url, { headers: { "Accept": "application/json" } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data || !data.ok) return;
        setNotifBadge(data.count || 0);
        notifState.latest = data.latest_id || 0;
        notifState.total = data.total || 0;
        notifState.items = data.items || notifState.items;

        // Le panneau ouvert suit les données du serveur (jamais de doublon :
        // c'est la même liste qui est réaffichée, pas ajoutée).
        if (notifState.ouverte) renderNotifList(data.items || []);

        // Bannière discrète pour les nouveautés (jamais au premier chargement).
        // L'élève peut la désactiver dans Paramètres : le choix est enregistré
        // sur son compte (data-notif-banner="0").
        var banniereActive = document.body.getAttribute("data-notif-banner") !== "0";
        if (banniereActive && !notifState.premier && data.new && data.new.length) {
          data.new.slice(0, 3).forEach(function (item) {
            toast(item.title || "Nouvelle notification", "info", 6000);
          });
        }
        notifState.premier = false;
        notifState.initialise = true;
      })
      .catch(function () {});
  }

  function initNotifications() {
    var root = notifRoot();
    if (!root) return;
    // Page « changement de mot de passe obligatoire » : l'API est fermée,
    // inutile d'interroger la cloche (cela produirait une erreur 428).
    if (window.location.pathname.indexOf("/auth/changer-mot-de-passe") === 0) return;

    var toggle = $("#notif-toggle");
    on(toggle, "click", function (e) {
      e.stopPropagation();
      openNotifPanel(!notifState.ouverte);
    });

    var tout = $("#notif-read-all");
    on(tout, "click", function (e) {
      e.stopPropagation();
      markAllRead();
    });

    // Un clic sur une notification la marque comme lue puis suit son lien.
    root.addEventListener("click", function (e) {
      var lien = e.target.closest("[data-notif-open]");
      if (!lien) return;
      var item = lien.closest(".notif-item");
      if (item && item.classList.contains("is-unread")) markOneRead(item.dataset.id);
    });

    // Suppression : sans JavaScript le formulaire POST fonctionne, ici on
    // reste sur la page et le compteur se met à jour tout de suite.
    root.addEventListener("submit", function (e) {
      var form = e.target.closest("[data-notif-delete]");
      if (!form) return;
      e.preventDefault();
      e.stopPropagation();
      deleteNotification(form);
    });

    on(document, "click", function (e) {
      if (notifState.ouverte && !e.target.closest("#notif-root")) openNotifPanel(false);
    });
    on(document, "keydown", function (e) {
      if (e.key === "Escape" && notifState.ouverte) openNotifPanel(false);
    });

    pollNotifications();                       // premier état (sans bannière)
    // 25 s devant l'écran, 2 minutes quand l'onglet est caché ; retour = mise
    // à jour immédiate (le rythme adaptatif s'en charge).
    notifState.rythme = rythme(pollNotifications, 25000, 120000);
  }

  /* Actions inline remplacées par des attributs (CSP sans « unsafe-inline ») */
  /* ---------- Présence : qui est connecté, en direct ---------- */
  /* Rafraîchit les compteurs et l'état des sessions sans recharger la page. */
  function initPresence() {
    var compteurs = $$("[data-presence-count]");
    var sessionsEls = $$("[data-presence-sessions]");
    var badge = $("[data-presence-badge]");
    var liste = $("[data-presence-list]");
    var cartes = $$("[data-session-state]");
    if (!compteurs.length && !sessionsEls.length && !liste && !cartes.length) return;

    var url = document.body.getAttribute("data-presence-url") || "/admin/api/presence";
    var dernier = 0;
    var etiquettes = { online: "En ligne", idle: "Inactive", expired: "Expirée", revoked: "Révoquée" };
    var classes = { online: "success", idle: "neutral", expired: "warning", revoked: "danger" };

    function peindreEtat(carte, etat) {
      carte.setAttribute("data-session-state", etat);
      var pastille = carte.querySelector(".badge");
      if (!pastille) return;
      pastille.className = "badge badge--" + (classes[etat] || "neutral");
      var point = pastille.querySelector(".state-dot");
      pastille.textContent = "";
      if (point) pastille.appendChild(point);
      pastille.appendChild(document.createTextNode(" " + (etiquettes[etat] || etat)));
    }

    function peindre(data) {
      if (!data || !data.ok) return;
      var c = data.counts || {};
      compteurs.forEach(function (el) { el.textContent = c.online_users || 0; });
      sessionsEls.forEach(function (el) { el.textContent = c.online_sessions || 0; });
      if (badge) {
        badge.textContent = (c.online_users || 0) + " en ligne";
        badge.classList.toggle("badge-neutral", !c.online_users);
        badge.classList.toggle("badge-success", !!c.online_users);
      }

      var parId = {};
      (data.sessions || []).forEach(function (row) { parId[row.id] = row; });

      // Page « Utilisateurs connectés » : on met à jour l'état sans toucher au reste
      cartes.forEach(function (carte) {
        var row = parId[carte.getAttribute("data-session-row")];
        if (!row) return;
        if (carte.getAttribute("data-session-state") !== row.state) peindreEtat(carte, row.state);
      });

      if (!liste) return;
      var enLigne = (data.sessions || []).filter(function (row) { return row.online; });
      var cle = JSON.stringify(enLigne.map(function (row) { return row.user_id + row.device; }));
      if (cle === dernier) return;          // rien n'a changé : on ne touche pas au DOM
      dernier = cle;

      if (!enLigne.length) {
        liste.innerHTML = '<p class="text-sm text-muted" style="margin:0">' +
          "Personne n'est connecté pour le moment.</p>";
        return;
      }
      var vus = {};
      liste.innerHTML = "";
      enLigne.forEach(function (row) {
        if (vus[row.user_id]) return;       // une ligne par personne
        vus[row.user_id] = true;
        var item = document.createElement("div");
        item.className = "presence-item";

        var pastille = document.createElement("span");
        pastille.className = "avatar avatar--sm";
        pastille.style.setProperty("--hue", (row.user_id * 47) % 360);
        var initiales = document.createElement("span");
        initiales.className = "avatar-initials";
        initiales.textContent = row.initials || "?";
        pastille.appendChild(initiales);

        var corps = document.createElement("div");
        corps.className = "presence-main";
        var nom = document.createElement("strong");
        nom.textContent = row.name;
        var info = document.createElement("small");
        info.textContent = row.device;
        corps.appendChild(nom);
        corps.appendChild(info);

        var quand = document.createElement("span");
        quand.className = "presence-when";
        quand.textContent = "à l'instant";

        item.appendChild(pastille);
        item.appendChild(corps);
        item.appendChild(quand);
        liste.appendChild(item);
      });
    }

    function rafraichir() {
      if (document.hidden) return;
      fetch(url, { credentials: "same-origin", headers: { Accept: "application/json" } })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(peindre)
        .catch(function () {});
    }

    rafraichir();
    rythme(rafraichir, 20000, 120000);
  }

  /* ---------- Politique de mot de passe (liste cochée en direct) ---------- */
  function initPasswordPolicy() {
    $$("[data-password-policy]").forEach(function (input) {
      var liste = document.querySelector("[data-password-policy] ~ .pw-checks") ||
                  $("#" + (input.getAttribute("aria-describedby") || ""));
      if (!liste) return;
      var regles = {
        length: function (v) { return v.length >= 10; },
        upper: function (v) { return /[A-Z]/.test(v); },
        lower: function (v) { return /[a-z]/.test(v); },
        digit: function (v) { return /\d/.test(v); },
        special: function (v) { return /[^A-Za-z0-9]/.test(v); }
      };
      function maj() {
        var valeur = input.value || "";
        liste.classList.toggle("is-visible", valeur.length > 0);
        liste.querySelectorAll("[data-check]").forEach(function (item) {
          var regle = regles[item.getAttribute("data-check")];
          if (regle) item.classList.toggle("is-ok", regle(valeur));
        });
      }
      on(input, "input", maj);
      maj();
    });
  }

  /* ---------- Amener le message d'erreur sous les yeux ---------- */
  function initErrorFocus() {
    var cible = $("[data-scroll-into-view]");
    if (!cible) return;
    try {
      cible.scrollIntoView({ block: "center", behavior: "smooth" });
      cible.focus({ preventScroll: true });
    } catch (e) {
      cible.scrollIntoView();
    }
  }

  function initInlineActions() {
    $$("[data-auto-submit]").forEach(function (el) {
      on(el, "change", function () { if (el.form) el.form.requestSubmit ? el.form.requestSubmit() : el.form.submit(); });
    });
    $$("[data-reload]").forEach(function (btn) {
      on(btn, "click", function () { window.location.reload(); });
    });
    $$("[data-back]").forEach(function (btn) {
      on(btn, "click", function () { window.history.back(); });
    });
  }

  function boot() {
    // On applique sans enregistrer : le thème affiché n'est pas un choix.
    applyTheme(currentTheme(), false);
    initSidebar();
    initDismiss();
    initPasswordToggles();
    initCopy();
    initConfirm();
    initForms();
    initQuiz();
    initCounters();
    initReveal();
    initScrollShadow();
    initShortcuts();
    initInstall();
    initServiceWorker();
    initOffline();
    initShareLink();
    initTabs();
    initFeed();
    initNotifications();
    initInlineActions();
    initPasswordPolicy();
    initErrorFocus();
    initPresence();
    initLevelScreen();

    $$("[data-theme-toggle]").forEach(function (btn) {
      on(btn, "click", function () { TIC.theme.toggle(); });
    });

    var flashes = $$(".flash-stack .alert");
    if (flashes.length) {
      window.setTimeout(function () {
        flashes.forEach(function (el) {
          el.classList.add("is-out");
          window.setTimeout(function () { el.remove(); }, 220);
        });
      }, 8000);
    }
  }


  // V3.3 — écran « Niveaux » : tout cocher, et le sélecteur du bas qui suit
  // celui du haut (deux selects pour une seule valeur envoyée).
  function initLevelScreen() {
    var form = document.getElementById("form-niveaux");
    if (!form) return;

    var tout = form.querySelector("[data-check-all]");
    var cases = $$("input[name='user_ids']", form);
    if (tout && cases.length) {
      tout.addEventListener("change", function () {
        cases.forEach(function (c) { c.checked = tout.checked; });
      });
      cases.forEach(function (c) {
        c.addEventListener("change", function () {
          tout.checked = cases.every(function (x) { return x.checked; });
        });
      });
    }

    var haut = document.getElementById("level");
    var bas = document.getElementById("level-bas");
    if (haut && bas) {
      haut.addEventListener("change", function () { bas.value = haut.value; });
      bas.addEventListener("change", function () { haut.value = bas.value; });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();

/* ---------- 14. Retour en haut (V3.4) ----------
   Sur les longues pages (cours, listes, bulletins), un appui ramène en haut.
   Le bouton reste hors du parcours clavier tant qu'il est invisible. */
(function initBackToTop() {
  var bouton = document.getElementById("to-top");
  if (!bouton) return;
  var affiche = false;
  var calme = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function jauger() {
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    var doitEtre = y > 600;
    if (doitEtre === affiche) return;
    affiche = doitEtre;
    bouton.classList.toggle("is-visible", affiche);
    bouton.tabIndex = affiche ? 0 : -1;
    bouton.setAttribute("aria-hidden", affiche ? "false" : "true");
  }

  bouton.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: calme ? "auto" : "smooth" });
    var titre = document.getElementById("contenu");
    if (titre) {
      titre.setAttribute("tabindex", "-1");
      try { titre.focus({ preventScroll: true }); } catch (e) {}
    }
  });

  window.addEventListener("scroll", jauger, { passive: true });
  window.addEventListener("resize", jauger);
  jauger();
})();

/* ---------- 15. Navigation à sous-catégories (V3.5) ----------
   Trois gestes :
   • sections du menu latéral repliables, avec compteur et mémoire du choix ;
   • menus déroulants du catalogue (une seule ouverture à la fois) ;
   • groupes de cours repliables, état retenu d'une visite à l'autre.
   Sans JavaScript, tout reste visible : rien n'est jamais caché au serveur. */
(function initNavigationV35() {
  var $$ = function (sel, racine) { return Array.prototype.slice.call((racine || document).querySelectorAll(sel)); };
  var CLE_MENU = "tic-nav-fermes";
  var CLE_GROUPES = "tic-cat-fermes";

  function lire(cle) {
    try { return JSON.parse(localStorage.getItem(cle) || "{}") || {}; } catch (e) { return {}; }
  }
  function ecrire(cle, valeur) {
    try { localStorage.setItem(cle, JSON.stringify(valeur)); } catch (e) {}
  }

  /* --- 15.1 Sections du menu latéral --- */
  var sections = $$(".sidebar-nav .nav-section");
  if (sections.length) {
    var etats = lire(CLE_MENU);
    var petit = window.matchMedia ? window.matchMedia("(max-width: 900px)").matches : false;

    function appliquer(section, bouton, zone, ferme) {
      section.classList.toggle("is-closed", ferme);
      bouton.setAttribute("aria-expanded", ferme ? "false" : "true");
      if (ferme) { zone.setAttribute("inert", ""); }
      else { zone.removeAttribute("inert"); }
    }

    sections.forEach(function (section, i) {
      var bouton = section.querySelector("[data-nav-toggle]");
      var zone = section.querySelector(".nav-links");
      if (!bouton || !zone) return;

      var titre = bouton.querySelector(".nav-title-txt");
      var cle = (titre && titre.textContent.trim()) || ("section-" + i);
      var compteur = bouton.querySelector("[data-nav-count]");
      var nb = zone.querySelectorAll(".nav-link").length;
      if (compteur) compteur.textContent = nb;

      var actif = !!zone.querySelector(".nav-link.is-active");
      section.classList.toggle("has-active", actif);

      var ferme;
      if (actif) { ferme = false; }                 // la page courante reste ouverte
      else if (Object.prototype.hasOwnProperty.call(etats, cle)) { ferme = !!etats[cle]; }
      else { ferme = petit; }                       // sur téléphone, replié au départ
      appliquer(section, bouton, zone, ferme);

      bouton.addEventListener("click", function () {
        var nouveau = !section.classList.contains("is-closed");
        appliquer(section, bouton, zone, nouveau);
        etats[cle] = nouveau;
        ecrire(CLE_MENU, etats);
      });
    });
  }

  /* --- 15.2 Menus déroulants du catalogue --- */
  var menus = $$(".dd[data-dd]");
  if (menus.length) {
    menus.forEach(function (menu) {
      menu.addEventListener("toggle", function () {
        if (!menu.open) return;
        menus.forEach(function (autre) { if (autre !== menu) autre.open = false; });
      });
    });
    document.addEventListener("click", function (e) {
      if (e.target.closest(".dd")) return;
      menus.forEach(function (menu) { menu.open = false; });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      menus.forEach(function (menu) {
        if (!menu.open) return;
        menu.open = false;
        var resume = menu.querySelector("summary");
        if (resume) resume.focus();
      });
    });
    // un lien choisi referme le menu avant de charger la page
    $$(".dd-panel a").forEach(function (lien) {
      lien.addEventListener("click", function () { menus.forEach(function (m) { m.open = false; }); });
    });
  }

  /* --- 15.3 Groupes de cours par sous-catégorie --- */
  var groupes = $$(".catalog-group");
  if (groupes.length) {
    var etatsGroupes = lire(CLE_GROUPES);
    groupes.forEach(function (groupe) {
      var bouton = groupe.querySelector(".catalog-group-head");
      var corps = groupe.querySelector(".catalog-group-body");
      if (!bouton || !corps) return;
      var cle = groupe.getAttribute("data-cat-group") || "";
      var ferme = !!etatsGroupes[cle];

      function poser(fermeMaintenant) {
        groupe.classList.toggle("is-closed", fermeMaintenant);
        bouton.setAttribute("aria-expanded", fermeMaintenant ? "false" : "true");
        if (fermeMaintenant) { corps.setAttribute("inert", ""); }
        else { corps.removeAttribute("inert"); }
      }
      poser(ferme);

      bouton.addEventListener("click", function () {
        var nouveau = !groupe.classList.contains("is-closed");
        poser(nouveau);
        etatsGroupes[cle] = nouveau;
        ecrire(CLE_GROUPES, etatsGroupes);
      });
    });
  }
})();

/* ==========================================================================
   Feuille « Plus » de la barre mobile — build 1.026.0
   --------------------------------------------------------------------------
   La barre de l'élève est ramenée à cinq onglets ; ce panneau rassemble le
   reste (bulletin, battle, messages, classement, profil…). Accessible :
   aria-expanded, aria-modal, Échap pour fermer, focus rendu au bouton,
   clic sur le voile. Aucun script tiers, aucune donnée sensible.
   ========================================================================== */
(function initFeuillePlusMobile() {
  "use strict";
  var bouton = document.querySelector("[data-more-toggle]");
  var feuille = document.getElementById("mobile-more");
  if (!bouton || !feuille) return;

  var voile = document.querySelector(".mobile-more-scrim");
  var fermer = feuille.querySelector(".mobile-more-close");
  var dernierFocus = null;

  function ouvert() { return !feuille.hasAttribute("hidden"); }

  function ouvrir() {
    dernierFocus = document.activeElement;
    feuille.removeAttribute("hidden");
    if (voile) voile.removeAttribute("hidden");
    bouton.setAttribute("aria-expanded", "true");
    document.body.style.overflow = "hidden";
    var premier = feuille.querySelector("a, button");
    if (premier) premier.focus({ preventScroll: true });
  }

  function fermerFeuille() {
    feuille.setAttribute("hidden", "");
    if (voile) voile.setAttribute("hidden", "");
    bouton.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
    if (dernierFocus && dernierFocus.focus) dernierFocus.focus({ preventScroll: true });
  }

  bouton.addEventListener("click", function (evt) {
    evt.preventDefault();
    if (ouvert()) fermerFeuille(); else ouvrir();
  });
  if (fermer) fermer.addEventListener("click", fermerFeuille);
  if (voile) voile.addEventListener("click", fermerFeuille);
  document.querySelectorAll("[data-more-close]").forEach(function (el) {
    if (el !== voile) el.addEventListener("click", fermerFeuille);
  });
  document.addEventListener("keydown", function (evt) {
    if (evt.key === "Escape" && ouvert()) fermerFeuille();
  });
  // Navigation interne : on referme pour ne pas retrouver le panneau ouvert
  // au retour arrière.
  window.addEventListener("pageshow", function () {
    if (ouvert()) fermerFeuille();
  });
})();
