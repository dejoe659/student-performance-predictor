// Draws the three dashboard charts with Chart.js.
(function () {
  var d = JSON.parse(document.getElementById("data").textContent);
  var s = d.student;
  var css = getComputedStyle(document.documentElement);
  var C = { low: "#d1495b", average: "#e0a030", high: "#2a9d6f", ink: "#12355b", soft: "#9fb3c8" };
  Chart.defaults.font.family = "'Source Sans 3', system-ui, sans-serif";
  Chart.defaults.color = "#44566c";

  // Scale every habit to 0-100 so they fit on one chart
  function scale(v) { return [v[0], v[1], v[2] / 6 * 100, v[3]].map(function (n) { return Math.min(100, Math.round(n * 10) / 10); }); }
  var labels = ["Previous score", "Attendance", "Study hours", "Assignments"];
  var me = scale([s.previous_score, s.attendance, s.study_hours, s.assignment_completion]);

  new Chart(document.getElementById("compareChart"), {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        { label: s.name, data: me, backgroundColor: C.ink },
        { label: "Low group", data: scale(d.averages.Low), backgroundColor: C.low },
        { label: "Average group", data: scale(d.averages.Average), backgroundColor: C.average },
        { label: "High group", data: scale(d.averages.High), backgroundColor: C.high }
      ]
    },
    options: { maintainAspectRatio: false, scales: { y: { beginAtZero: true, max: 100 } }, plugins: { legend: { position: "bottom" } } }
  });

  new Chart(document.getElementById("probChart"), {
    type: "doughnut",
    data: {
      labels: ["Low", "Average", "High"],
      datasets: [{ data: ["Low", "Average", "High"].map(function (k) { return d.probabilities[k] || 0; }),
                   backgroundColor: [C.low, C.average, C.high], borderWidth: 2 }]
    },
    options: { maintainAspectRatio: false, cutout: "62%", plugins: { legend: { position: "bottom" } } }
  });

  new Chart(document.getElementById("hoursChart"), {
    type: "bar",
    data: {
      labels: ["Low", "Average", "High", s.name],
      datasets: [{ data: [d.averages.Low[2], d.averages.Average[2], d.averages.High[2], s.study_hours],
                   backgroundColor: [C.low, C.average, C.high, C.ink] }]
    },
    options: { maintainAspectRatio: false, plugins: { legend: { display: false } },
               scales: { y: { beginAtZero: true, title: { display: true, text: "Hours per day" } } } }
  });
})();
