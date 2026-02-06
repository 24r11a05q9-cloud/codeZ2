const form = document.getElementById('curriculum-form');
const results = document.getElementById('results');
const actions = document.getElementById('actions');
const pdfBtn = document.getElementById('pdf-btn');

let latestCurriculum = null;

function renderCurriculum(data) {
  results.innerHTML = '';
  const title = document.createElement('h2');
  title.textContent = data.program_title;
  results.appendChild(title);

  data.semesters.forEach((sem) => {
    const semCard = document.createElement('div');
    semCard.className = 'card';
    semCard.innerHTML = `<h3>Semester ${sem.semester}</h3><p>Suggested weekly hours: ${sem.weekly_hours_suggestion}</p>`;

    sem.courses.forEach((course) => {
      const courseCard = document.createElement('div');
      courseCard.className = 'card';
      const topics = course.topics.map((t) => `<li>${t}</li>`).join('');
      courseCard.innerHTML = `
        <h4>${course.name} (${course.credits} credits)</h4>
        <p>${course.description}</p>
        <ul>${topics}</ul>
      `;
      semCard.appendChild(courseCard);
    });

    results.appendChild(semCard);
  });
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());

  const resp = await fetch('/api/generate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  latestCurriculum = await resp.json();
  renderCurriculum(latestCurriculum);
  actions.classList.remove('hidden');
});

pdfBtn.addEventListener('click', async () => {
  if (!latestCurriculum) return;
  const resp = await fetch('/api/export-pdf', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(latestCurriculum),
  });

  const blob = await resp.blob();
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'genai_curriculum.pdf';
  a.click();
  window.URL.revokeObjectURL(url);
});
