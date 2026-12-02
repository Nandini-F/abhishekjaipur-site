/* Abhishek Enterprises · abhishekjaipur.com */
(function () {
  "use strict";

  var WHATSAPP_NUMBER = "919828011301";
  var EMAIL = "abhishekfa@gmail.com";

  /* Mobile navigation */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* Reveal on scroll */
  var revealed = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealed.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    revealed.forEach(function (el) { io.observe(el); });
  } else {
    revealed.forEach(function (el) { el.classList.add("in"); });
  }

  /* Catalogue lightbox */
  var lightbox = document.getElementById("lightbox");
  if (lightbox) {
    var lbImg = lightbox.querySelector("img");
    document.querySelectorAll("[data-lightbox]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        lbImg.src = btn.getAttribute("data-lightbox");
        lbImg.alt = btn.getAttribute("data-alt") || "Catalogue page";
        lightbox.showModal();
      });
    });
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox) lightbox.close();
    });
    var closeBtn = lightbox.querySelector(".lb-close");
    if (closeBtn) closeBtn.addEventListener("click", function () { lightbox.close(); });
  }

  /* Enquiry form: opens WhatsApp or the visitor's email app with the message filled in */
  var form = document.getElementById("enquiry-form");
  if (form) {
    var errorEl = form.querySelector(".form-error");

    function fieldValue(name) {
      var el = form.querySelector('[name="' + name + '"]');
      return el ? el.value.trim() : "";
    }

    function buildMessage() {
      var lines = [];
      lines.push("Enquiry from abhishekjaipur.com");
      lines.push("");
      lines.push("Name: " + fieldValue("name"));
      if (fieldValue("company")) lines.push("Company: " + fieldValue("company"));
      if (fieldValue("email")) lines.push("Email: " + fieldValue("email"));
      if (fieldValue("phone")) lines.push("Phone: " + fieldValue("phone"));
      if (fieldValue("country")) lines.push("Country: " + fieldValue("country"));
      if (fieldValue("category")) lines.push("Product range: " + fieldValue("category"));
      lines.push("");
      lines.push(fieldValue("message"));
      return lines.join("\n");
    }

    function validate() {
      if (!fieldValue("name") || !fieldValue("message")) {
        if (errorEl) errorEl.classList.add("show");
        return false;
      }
      if (errorEl) errorEl.classList.remove("show");
      return true;
    }

    function trackLead(method) {
      if (typeof window.gtag === "function") {
        window.gtag("event", "generate_lead", { method: method, product_range: fieldValue("category") || "not set" });
      }
    }

    var waBtn = document.getElementById("send-whatsapp");
    if (waBtn) {
      waBtn.addEventListener("click", function () {
        if (!validate()) return;
        trackLead("whatsapp");
        var url = "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(buildMessage());
        window.open(url, "_blank", "noopener");
      });
    }

    var emailBtn = document.getElementById("send-email");
    if (emailBtn) {
      emailBtn.addEventListener("click", function () {
        if (!validate()) return;
        trackLead("email");
        var subject = fieldValue("category") ? "Enquiry: " + fieldValue("category") : "Enquiry from abhishekjaipur.com";
        window.location.href = "mailto:" + EMAIL +
          "?subject=" + encodeURIComponent(subject) +
          "&body=" + encodeURIComponent(buildMessage());
      });
    }
  }
})();
