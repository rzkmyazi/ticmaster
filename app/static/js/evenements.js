/* ==========================================================================
   TIC MASTER — ÉVÉNEMENTS VISUELS · synchronisation (V3.6 build 1.005.4)
   Aupairworld MADA

   Le fondateur active un univers : TOUS les navigateurs ouverts basculent en
   quelques secondes, sans rechargement et sans perdre le travail en cours
   (formulaire, commentaire, exercice). Le serveur reste l'unique source de
   vérité ; ce script ne fait que refléter son état.
   ========================================================================== */
(function () {
  'use strict';

  var html = document.documentElement;
  var INTERVALLE = 40000;          // 40 s : discret et suffisant
  var dernier = -1;
  var enCours = false;
  var minuteur = null;

  function meta(nom) {
    var el = document.querySelector('meta[name="' + nom + '"]');
    return el ? el.getAttribute('content') : '';
  }

  function jeton() {
    var el = document.querySelector('meta[name="csrf-token"]');
    return el ? el.getAttribute('content') : '';
  }

  function versionInitiale() {
    var brut = meta('tic-event-version');
    dernier = brut && /^\d+$/.test(brut) ? parseInt(brut, 10) : 0;
  }

  /* ---------- Bandeau ---------- */
  function conteneurBandeau() {
    var app = document.querySelector('main.content');
    if (app) return app;
    var public_ = document.querySelector('main.public-main');
    if (public_ && public_.firstElementChild &&
        public_.firstElementChild.classList.contains('public-wrap')) {
      return public_.firstElementChild;
    }
    return public_;
  }

  function poserBandeau(infos) {
    var hote = conteneurBandeau();
    if (!hote) return;
    var existant = hote.querySelector('.event-banner');

    if (!infos || !infos.enabled) {
      if (existant) existant.remove();
      return;
    }
    if (!existant) {
      existant = document.createElement('div');
      existant.className = 'event-banner';
      existant.setAttribute('role', 'status');
      existant.innerHTML = '<span class="event-banner-emoji" aria-hidden="true"></span>' +
        '<span class="event-banner-text">' +
        '<span class="event-banner-title"></span>' +
        '<span class="event-banner-sub"></span></span>';
      hote.insertBefore(existant, hote.firstChild);
    }
    existant.setAttribute('data-event-banner', infos.key || '');
    var emoji = existant.querySelector('.event-banner-emoji');
    var titre = existant.querySelector('.event-banner-title');
    var sous = existant.querySelector('.event-banner-sub');
    if (emoji) emoji.textContent = infos.emoji || '🎨';
    if (titre) titre.textContent = infos.title || '';
    if (sous) sous.textContent = infos.sub || '';
  }

  /* ---------- Couche décorative ---------- */
  function poserCouche(cle) {
    var couche = document.querySelector('.evt-layer');
    if (!cle) {
      if (couche) couche.remove();
      return;
    }
    if (!couche) {
      couche = document.createElement('div');
      couche.className = 'evt-layer';
      couche.setAttribute('aria-hidden', 'true');
      document.body.insertBefore(couche, document.body.firstChild);
    }
    couche.setAttribute('data-evt-layer', cle);
  }

  /* ---------- Feuilles de style ---------- */
  function feuille(id, href, apres) {
    var lien = document.getElementById(id);
    if (!href) {
      if (lien) lien.remove();
      return;
    }
    if (!lien) {
      lien = document.createElement('link');
      lien.rel = 'stylesheet';
      lien.id = id;
      var ancre = document.getElementById(apres);
      if (ancre && ancre.parentNode) ancre.parentNode.insertBefore(lien, ancre.nextSibling);
      else document.head.appendChild(lien);
    }
    if (lien.getAttribute('href') !== href) lien.setAttribute('href', href);
  }

  /* ---------- Application complète ---------- */
  function appliquer(charge) {
    var ancienne = html.getAttribute('data-event') || '';
    var nouvelle = charge.key || '';

    if (nouvelle) html.setAttribute('data-event', nouvelle);
    else html.removeAttribute('data-event');

    if (charge.style) html.setAttribute('style', charge.style);
    else html.removeAttribute('style');

    feuille('tic-event-frame', nouvelle ? '/static/css/events/frame.css' : '');
    feuille('tic-event-effects', charge.effects || '', 'tic-event-frame');
    poserCouche(nouvelle);
    poserBandeau(charge.banner);

    if (dernier >= 0 && nouvelle !== ancienne) {
      var nom = charge.name || nouvelle;
      var emoji = charge.emoji || '🎨';
      if (window.TIC && window.TIC.toast) {
        window.TIC.toast(nouvelle ? (emoji + ' ' + nom + ' activé') : 'Design d\'origine restauré', 'info');
      }
    }

    if (typeof charge.version === 'number') {
      dernier = charge.version;
      var m = document.querySelector('meta[name="tic-event-version"]');
      if (m) m.setAttribute('content', String(charge.version));
    }
  }

  /* ---------- Interrogation du serveur ---------- */
  function verifier() {
    if (enCours || document.visibilityState === 'hidden') return;
    enCours = true;
    var url = '/api/evenement-visuel' + (dernier >= 0 ? '?v=' + dernier : '');
    fetch(url, { credentials: 'same-origin', headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (charge) {
        if (!charge || !charge.ok) return;
        if (charge.unchanged) return;
        // Aperçu réservé au fondateur : on n'écrase pas l'aperçu en cours.
        if (document.documentElement.getAttribute('data-apercu') === '1') {
          dernier = charge.version;
          return;
        }
        appliquer(charge);
      })
      .catch(function () { /* hors ligne : on retentera */ })
      .finally(function () { enCours = false; });
  }

  function demarrer() {
    versionInitiale();
    if (!window.fetch) return;
    verifier();
    minuteur = window.setInterval(verifier, INTERVALLE);
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'visible') verifier();
    });
    window.addEventListener('online', verifier);
  }

  window.TIC = window.TIC || {};
  window.TIC.evenement = {
    appliquer: appliquer,
    verifier: verifier,
    version: function () { return dernier; },
    arreter: function () { if (minuteur) window.clearInterval(minuteur); }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', demarrer);
  } else {
    demarrer();
  }
})();
