// Friendly checks in the browser. Flask checks again on the server.
(function () {
  var form = document.getElementById("predict-form");
  var rules = {
    previous_score: ["Previous exam score", 0, 100],
    attendance: ["Attendance", 0, 100],
    study_hours: ["Daily study hours", 0, 24],
    assignment_completion: ["Assignment completion", 0, 100]
  };

  function show(id, message) {
    var el = form.querySelector('[data-for="' + id + '"]');
    if (el) el.textContent = message;
    var input = document.getElementById(id);
    if (input) input.classList.toggle("invalid", !!message);
  }

  function check(id) {
    var value = document.getElementById(id).value.trim();
    if (id === "name") {
      show(id, value ? "" : "Enter the student's name.");
      return !!value;
    }
    var r = rules[id], num = Number(value);
    var msg = "";
    if (value === "") msg = r[0] + " is required.";
    else if (isNaN(num)) msg = r[0] + " must be a number.";
    else if (num < r[1] || num > r[2]) msg = r[0] + " must be between " + r[1] + " and " + r[2] + ".";
    show(id, msg);
    return !msg;
  }

  var ids = ["name"].concat(Object.keys(rules));
  ids.forEach(function (id) {
    document.getElementById(id).addEventListener("blur", function () { check(id); });
  });
  form.addEventListener("submit", function (e) {
    var ok = ids.map(check).every(Boolean);
    if (!ok) {
      e.preventDefault();
      form.querySelector(".invalid").focus();
    }
  });
})();
