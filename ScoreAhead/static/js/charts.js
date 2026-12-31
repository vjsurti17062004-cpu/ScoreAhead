/**
 * static/js/charts.js
 * Chart.js Visualizations for ScoreAhead.
 */

window.ScoreAheadCharts = {
  renderTrajectoryChart: function (canvasId, t1Score, t2Score, predScore, scoreUnit, t1Name, t2Name, targetName) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    new Chart(ctx, {
      type: "line",
      data: {
        labels: [t1Name || "Term 1", t2Name || "Term 2", targetName || "Predicted Target"],
        datasets: [
          {
            label: "Actual Historic Scores",
            data: [t1Score, t2Score, null],
            borderColor: "#3b82f6",
            backgroundColor: "rgba(59, 130, 246, 0.1)",
            borderWidth: 3,
            pointBackgroundColor: "#1d4ed8",
            pointRadius: 6,
            tension: 0.25,
            fill: true,
          },
          {
            label: "AI Predicted Target",
            data: [null, t2Score, predScore],
            borderColor: "#8b5cf6",
            borderDash: [6, 6],
            backgroundColor: "rgba(139, 92, 246, 0.08)",
            borderWidth: 3,
            pointBackgroundColor: "#7c3aed",
            pointRadius: 8,
            pointHoverRadius: 10,
            tension: 0.25,
            fill: true,
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: "top",
            labels: { font: { family: "'Plus Jakarta Sans', sans-serif", weight: 600 } }
          },
          tooltip: {
            callbacks: {
              label: function (context) {
                return `${context.dataset.label}: ${context.parsed.y} ${scoreUnit}`;
              }
            }
          }
        },
        scales: {
          y: {
            beginAtZero: false,
            grid: { color: "#f1f5f9" },
            ticks: { font: { family: "'Plus Jakarta Sans', sans-serif" } }
          },
          x: {
            grid: { display: false },
            ticks: { font: { family: "'Plus Jakarta Sans', sans-serif", weight: 600 } }
          }
        }
      }
    });
  },

  renderRadarReadinessChart: function (canvasId, metrics) {
    const ctx = document.getElementById(canvasId);
    if (!ctx) return;

    // metrics: { study: 1-5, attendance: 0-100, assignments: 1-4, exam_prep: 1-4, time_mgmt: 1-4 }
    // Scale each to 0-100%
    const studyPct = (metrics.study / 5.0) * 100.0;
    const attPct = metrics.attendance;
    const assignPct = (metrics.assignments / 4.0) * 100.0;
    const prepPct = (metrics.exam_prep / 4.0) * 100.0;
    const timePct = (metrics.time_mgmt / 4.0) * 100.0;

    new Chart(ctx, {
      type: "radar",
      data: {
        labels: ["Study Habits", "Attendance", "Assignment Delivery", "Exam Prep Strategy", "Time Discipline"],
        datasets: [{
          label: "Your Academic Readiness",
          data: [studyPct, attPct, assignPct, prepPct, timePct],
          fill: true,
          backgroundColor: "rgba(79, 70, 229, 0.2)",
          borderColor: "#4f46e5",
          pointBackgroundColor: "#4f46e5",
          pointBorderColor: "#fff",
          pointHoverBackgroundColor: "#fff",
          pointHoverBorderColor: "#4f46e5",
          borderWidth: 2
        },
        {
          label: "Top Performer Benchmark",
          data: [85, 90, 95, 85, 85],
          borderColor: "#10b981",
          borderDash: [4, 4],
          backgroundColor: "transparent",
          pointRadius: 0,
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        elements: { line: { tension: 0.1 } },
        scales: {
          r: {
            angleLines: { color: "#e2e8f0" },
            grid: { color: "#f1f5f9" },
            suggestedMin: 20,
            suggestedMax: 100,
            ticks: { display: false }
          }
        },
        plugins: {
          legend: { position: "bottom", labels: { font: { family: "'Plus Jakarta Sans', sans-serif" } } }
        }
      }
    });
  }
};
window.EduPredictCharts = window.ScoreAheadCharts;
