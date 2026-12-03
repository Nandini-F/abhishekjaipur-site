/* Abhishek Enterprises · abhishekjaipur.com */
(function () {
  "use strict";

  var WHATSAPP_NUMBER = "919828011301";
  var EMAIL = "nandinif03@gmail.com";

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

  /* Hide dated notices (e.g. a trade fair banner) after their end date */
  document.querySelectorAll("[data-until]").forEach(function (el) {
    var until = new Date(el.getAttribute("data-until") + "T00:00:00+05:30");
    if (!isNaN(until) && new Date() >= until) el.hidden = true;
  });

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

  /* Enquiry form: sends through Web3Forms, then shows /thank-you.
     "Send on WhatsApp instead" opens WhatsApp with the same details. */
  var form = document.getElementById("enquiry-form");
  if (form) {
    var statusEl = document.getElementById("form-status");
    var submitBtn = document.getElementById("send-form");

    function el(name) { return form.querySelector('[name="' + name + '"]'); }
    function val(name) { var f = el(name); return f ? f.value.trim() : ""; }
    function products() {
      return Array.prototype.map.call(
        form.querySelectorAll('input[name="Products of interest"]:checked'),
        function (c) { return c.value; }
      ).join(", ");
    }
    function privateLabel() {
      var r = form.querySelector('input[name="Private label"]:checked');
      return r ? r.value : "";
    }

    /* Next 12 months for the delivery dropdown */
    var monthSelect = document.getElementById("f-month");
    if (monthSelect) {
      var now = new Date();
      for (var i = 1; i <= 12; i++) {
        var d = new Date(now.getFullYear(), now.getMonth() + i, 1);
        var o = document.createElement("option");
        o.textContent = d.toLocaleString("en-GB", { month: "long", year: "numeric" });
        monthSelect.insertBefore(o, monthSelect.lastElementChild);
      }
    }

    /* Pre-fill from category pages: /contact?range=Cushion%20Covers&design=6609%20... */
    var params = new URLSearchParams(window.location.search);
    var range = params.get("range");
    var design = params.get("design");
    var priceList = params.get("request") === "price-list";
    var submitLabel = submitBtn ? submitBtn.textContent : "Send enquiry";
    if (priceList) {
      if (el("Request type")) el("Request type").value = "Price list request";
      var note = document.getElementById("request-note");
      if (note) note.hidden = false;
      if (el("Message") && el("Message").value.trim() === "") {
        el("Message").value = "Please send us your price list" + (range ? " for " + range.slice(0, 60) : "") + ".";
      }
      if (submitBtn) { submitBtn.textContent = "Request the price list"; submitLabel = submitBtn.textContent; }
    }
    if (range) {
      Array.prototype.forEach.call(form.querySelectorAll('input[name="Products of interest"]'), function (c) {
        if (c.value === range) c.checked = true;
      });
    }
    if (design && el("Message") && el("Message").value.trim() === "") {
      el("Message").value = "I would like a quote for: " + design.slice(0, 120) + "\nQuantity: \nSize: \n";
    }

    var checks = [
      { id: "e-name", field: "Name", ok: function () { return val("Name") !== ""; } },
      { id: "e-company", field: "Company", ok: function () { return val("Company") !== ""; } },
      { id: "e-email", field: "email", ok: function () { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val("email")); } },
      { id: "e-country", field: "Country", ok: function () { return val("Country") !== ""; } },
      { id: "e-business", field: "Business type", ok: function () { return val("Business type") !== ""; } },
      { id: "e-products", field: null, ok: function () { return products() !== ""; } },
      { id: "e-message", field: "Message", ok: function () { return val("Message") !== ""; } }
    ];

    function showError(check, bad) {
      var msg = document.getElementById(check.id);
      if (msg) msg.hidden = !bad;
      var f = check.field ? el(check.field) : null;
      if (f) f.setAttribute("aria-invalid", bad ? "true" : "false");
    }

    function validateAll() {
      var firstBad = null;
      checks.forEach(function (c) {
        var bad = !c.ok();
        showError(c, bad);
        if (bad && !firstBad) firstBad = c;
      });
      if (firstBad) {
        var target = firstBad.field ? el(firstBad.field) : form.querySelector('input[name="Products of interest"]');
        if (target) target.focus();
        return false;
      }
      return true;
    }

    /* Clear a field's error as soon as it is fixed */
    form.addEventListener("input", function () {
      checks.forEach(function (c) {
        var msg = document.getElementById(c.id);
        if (msg && !msg.hidden && c.ok()) showError(c, false);
      });
    });
    form.addEventListener("change", function () {
      checks.forEach(function (c) {
        var msg = document.getElementById(c.id);
        if (msg && !msg.hidden && c.ok()) showError(c, false);
      });
    });

    function setStatus(text) {
      if (!statusEl) return;
      statusEl.textContent = text;
      statusEl.hidden = !text;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      setStatus("");
      if (!validateAll()) return;

      var data = {
        access_key: val("access_key"),
        subject: (priceList ? "Price list request: " : "New enquiry: ") + (val("Company") || val("Name")) + (val("Country") ? " (" + val("Country") + ")" : ""),
        from_name: val("from_name"),
        botcheck: el("botcheck") && el("botcheck").checked ? "on" : "",
        "Name": val("Name"),
        "Company": val("Company"),
        "email": val("email"),
        "Country": val("Country"),
        "Business type": val("Business type"),
        "Products of interest": products(),
        "Request type": val("Request type") || "Enquiry",
        "Message": val("Message"),
        "Estimated first order": val("Estimated first order") || "Not given",
        "Target delivery month": val("Target delivery month") || "Not given",
        "Private label": privateLabel() || "Not given",
        "Website and phone": val("Website and phone") || "Not given",
        "Sent from page": location.href
      };

      submitBtn.disabled = true;
      submitBtn.textContent = "Sending…";

      fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(data)
      })
        .then(function (res) { return res.json().then(function (json) { return { ok: res.ok, json: json }; }); })
        .then(function (r) {
          if (r.ok && r.json && r.json.success) {
            try {
              sessionStorage.setItem("ae-lead", JSON.stringify({ method: "form", product_range: products(), request_type: priceList ? "price_list" : "enquiry" }));
            } catch (err) { /* storage blocked: the lead is still sent, only the analytics event is skipped */ }
            window.location.href = "/thank-you";
          } else {
            throw new Error("not sent");
          }
        })
        .catch(function () {
          submitBtn.disabled = false;
          submitBtn.textContent = submitLabel;
          setStatus("Sorry, your enquiry did not go through. Please try again, or message us on WhatsApp (+91 98280 11301) or email " + EMAIL + ".");
        });
    });

    function trackLead(method) {
      if (typeof window.gtag === "function") {
        window.gtag("event", "generate_lead", { method: method, product_range: products() || "not set", request_type: priceList ? "price_list" : "enquiry" });
      }
    }

    var waBtn = document.getElementById("send-whatsapp");
    if (waBtn) {
      waBtn.addEventListener("click", function () {
        var nameCheck = checks[0], msgCheck = checks[6];
        var nameBad = !nameCheck.ok(), msgBad = !msgCheck.ok();
        showError(nameCheck, nameBad);
        showError(msgCheck, msgBad);
        if (nameBad || msgBad) { (nameBad ? el("Name") : el("Message")).focus(); return; }
        var lines = [(priceList ? "Price list request" : "Enquiry") + " from abhishekjaipur.com", "", "Name: " + val("Name")];
        [["Company", "Company"], ["email", "Email"], ["Country", "Country"], ["Business type", "Business type"]].forEach(function (p) {
          if (val(p[0])) lines.push(p[1] + ": " + val(p[0]));
        });
        if (products()) lines.push("Products: " + products());
        lines.push("", val("Message"));
        trackLead("whatsapp");
        window.open("https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
      });
    }
  }

  /* Thank-you page: count the lead once, after analytics has loaded */
  if (document.body.classList.contains("page-thank-you")) {
    document.addEventListener("DOMContentLoaded", function () {
      var lead = null;
      try {
        lead = JSON.parse(sessionStorage.getItem("ae-lead") || "null");
        sessionStorage.removeItem("ae-lead");
      } catch (err) { lead = null; }
      if (lead && typeof window.gtag === "function") {
        window.gtag("event", "generate_lead", { method: lead.method, product_range: lead.product_range || "not set", request_type: lead.request_type || "enquiry" });
      }
    });
  }
})();
