/* Sesson Strategic Solutions — small, dependency-free behaviours (menu, enquiry form). */
(function () {
  "use strict";

  // mobile menu
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        burger.setAttribute("aria-expanded", "false");
        burger.focus();
      }
    });
  }

  // enquiry form: accessible validation. On the Wix build this is a native Wix Form that emails the business inbox.
  var form = document.getElementById("enquiry");
  if (!form) { return; }
  var sent = document.getElementById("sent");
  function check(field) {
    var input = field.querySelector("input, textarea, select");
    if (!input || !input.required) { return true; }
    var ok = input.value.trim() !== "" && (input.type !== "email" || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(input.value.trim()));
    field.classList.toggle("invalid", !ok);
    input.setAttribute("aria-invalid", ok ? "false" : "true");
    return ok;
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var first = null;
    Array.prototype.forEach.call(form.querySelectorAll(".field"), function (field) {
      if (!check(field) && !first) { first = field.querySelector("input, textarea, select"); }
    });
    if (first) { first.focus(); return; }
    sent.classList.add("show");
    sent.focus();
    form.reset();
  });
  Array.prototype.forEach.call(form.querySelectorAll(".field"), function (field) {
    field.addEventListener("focusout", function () { if (field.classList.contains("invalid")) { check(field); } });
  });
})();
