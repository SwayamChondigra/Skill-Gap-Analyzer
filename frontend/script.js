document.getElementById("form").addEventListener("submit", async (e) => {
  e.preventDefault();

  const file = document.getElementById("resume").files[0];
  const job = document.getElementById("job").value;

  const formData = new FormData();
  formData.append("resume", file);
  formData.append("job", job);

  const res = await fetch("http://127.0.0.1:5000/analyze", {
    method: "POST",
    body: formData
  });

  const data = await res.json();

  document.getElementById("result").classList.remove("hidden");

  // Progress bar
  const percent = data.qualification_percentage;
  document.getElementById("progressBar").style.width = percent + "%";
  document.getElementById("percentageText").textContent =
    percent + "% Interview Ready";

const circle = document.getElementById("circleProgress");
const circleText = document.getElementById("circleText");

const radius = 60;
const circumference = 2 * Math.PI * radius;

circle.style.strokeDasharray = circumference;
circle.style.strokeDashoffset = circumference;

const offset =
  circumference - (percent / 100) * circumference;

circle.style.strokeDashoffset = offset;
circleText.textContent = percent + "%";


  // Fill skill lists
  fillList("matchedMain", data.matched_main_skills);
  fillList("missingMain", data.missing_main_skills);
  fillList("matchedOptional", data.matched_optional_skills);
  fillList("missingOptional", data.missing_optional_skills);
});

function fillList(id, items) {
  const ul = document.getElementById(id);
  ul.innerHTML = "";
  items.forEach(skill => {
    const li = document.createElement("li");
    li.textContent = skill;
    ul.appendChild(li);
  });
}

const labels = [
  ...data.matched_main_skills,
  ...data.missing_main_skills
];

const values = labels.map(skill =>
  data.matched_main_skills.includes(skill) ? 100 : 30
);

const ctx = document.getElementById("skillRadar").getContext("2d");

if (window.radarChart) {
  window.radarChart.destroy();
}

window.radarChart = new Chart(ctx, {
  type: "radar",
  data: {
    labels: labels,
    datasets: [{
      label: "Skill Level",
      data: values,
      backgroundColor: "rgba(102,126,234,0.2)",
      borderColor: "#667eea",
      borderWidth: 2,
      pointBackgroundColor: "#667eea"
    }]
  },
  options: {
    scales: {
      r: {
        min: 0,
        max: 100,
        ticks: { display: false }
      }
    }
  }
});
