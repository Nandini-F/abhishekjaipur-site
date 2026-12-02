/* Abhishek Enterprises · Google Analytics 4 with Consent Mode and a cookie banner
   Europe, UK and Switzerland: no analytics cookies until the visitor clicks Accept.
   Everywhere else: analytics on unless the visitor clicks Decline.
   Advertising storage is always off; the site runs no ads. */
(function () {
  "use strict";

  var GA_ID = "__GA_MEASUREMENT_ID__";
  var STORE_KEY = "ae-cookie-choice";
  var OPT_IN_REGIONS = [
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE",
    "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
    "IS", "LI", "NO", "GB", "CH"
  ];

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;

  var adsOff = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" };
  gtag("consent", "default", Object.assign({ analytics_storage: "denied", region: OPT_IN_REGIONS, wait_for_update: 500 }, adsOff));
  gtag("consent", "default", Object.assign({ analytics_storage: "granted" }, adsOff));

  function readChoice() {
    try { return window.localStorage.getItem(STORE_KEY); } catch (e) { return null; }
  }
  function saveChoice(value) {
    try { window.localStorage.setItem(STORE_KEY, value); } catch (e) { /* storage blocked: choice lasts this page only */ }
  }

  var stored = readChoice();
  if (stored === "granted" || stored === "denied") {
    gtag("consent", "update", { analytics_storage: stored });
  }

  var tag = document.createElement("script");
  tag.async = true;
  tag.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA_ID);
  document.head.appendChild(tag);
  gtag("js", new Date());
  gtag("config", GA_ID);

  /* Clicks on WhatsApp and email links anywhere on the site.
     Catalogue PDF downloads are counted by GA4's enhanced measurement (file_download). */
  document.addEventListener("click", function (e) {
    var link = e.target.closest ? e.target.closest("a[href]") : null;
    if (!link) return;
    var href = link.getAttribute("href") || "";
    var where = link.closest("header") ? "header" : link.closest("footer") ? "footer" : "page";
    if (href.indexOf("https://wa.me/") === 0) {
      gtag("event", "click_whatsapp", { link_location: where, page_path: location.pathname });
    } else if (href.indexOf("mailto:") === 0) {
      gtag("event", "click_email", { link_location: where, page_path: location.pathname });
    }
  });

  /* Cookie banner */
  var banner;
  function choose(value) {
    saveChoice(value);
    gtag("consent", "update", { analytics_storage: value });
    if (banner) banner.hidden = true;
  }

  function buildBanner() {
    banner = document.createElement("div");
    banner.className = "cookie-banner";
    banner.setAttribute("role", "region");
    banner.setAttribute("aria-label", "Cookie choice");
    banner.innerHTML =
      '<div class="cookie-inner">' +
        '<p>We use Google Analytics cookies to see which pages and products buyers look at. ' +
        'You can accept or decline. <a href="/privacy">Privacy notice</a></p>' +
        '<div class="cookie-actions">' +
          '<button type="button" class="btn btn-light" data-choice="granted">Accept</button>' +
          '<button type="button" class="btn btn-ghost-light" data-choice="denied">Decline</button>' +
        '</div>' +
      '</div>';
    banner.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-choice]");
      if (btn) choose(btn.getAttribute("data-choice"));
    });
    document.body.appendChild(banner);
  }

  function showBanner() {
    if (!banner) buildBanner();
    banner.hidden = false;
  }

  function init() {
    if (stored !== "granted" && stored !== "denied") showBanner();
    document.querySelectorAll("[data-cookie-settings]").forEach(function (el) {
      el.addEventListener("click", showBanner);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
