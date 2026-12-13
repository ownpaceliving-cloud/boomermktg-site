/* Boomer Marketing forms -> the shared Google Sheet (same free Apps Script as Own Pace Living signups).
   Each row is tagged with list "boomer-..." so the two businesses stay separate. */
(function () {
  var ENDPOINT = "https://script.google.com/macros/s/AKfycbzMHAT6QPnYO-Iz6KDIq56AnVmwHd1UYhKRCYqA7wueSOepKGaCZHuY_wNENSsG_CU/exec";
  document.addEventListener("submit", async function (e) {
    var form = e.target.closest("form[data-list]"); if (!form) return;
    e.preventDefault();
    var email = form.querySelector('input[type="email"]'), msg = form.querySelector(".form-msg");
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) { email && email.focus(); if (msg) msg.textContent = "Please enter a valid email address."; return; }
    var fd = new FormData(form), extra = [];
    fd.forEach(function (v, k) { if (k !== "email" && v) extra.push(k + ": " + v); });
    var body = new URLSearchParams({ email: email.value.trim(), list: (/^zoomer-/.test(form.dataset.list) ? "" : "boomer-") + form.dataset.list, page: location.pathname, result: extra.join(" | ").slice(0, 2000) });
    var btn = form.querySelector('button[type="submit"]'); btn.disabled = true; btn.textContent = "Sending…";
    try {
      await fetch(ENDPOINT, { method: "POST", mode: "no-cors", body: body });
      form.innerHTML = '<p class="form-msg">Thanks! We got it and will reply by email soon.</p>';
    } catch (err) { btn.disabled = false; btn.textContent = "Try again"; if (msg) msg.textContent = "Something went wrong. Please try again."; }
  });
})();
