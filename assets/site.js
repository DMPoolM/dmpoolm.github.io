// Navigation remains fully functional without JavaScript.
// Mark the current section for assistive technology as the reader scrolls.
const sectionLinks = [...document.querySelectorAll('nav a')];
const sections = [...document.querySelectorAll('main section[id]')];
if ('IntersectionObserver' in window && sections.length) {
  const observer = new IntersectionObserver(entries => {
    const current = entries.find(entry => entry.isIntersecting);
    if (!current) return;
    sectionLinks.forEach(link => {
      if (link.hash === `#${current.target.id}`) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }, { rootMargin: '-15% 0px -60% 0px', threshold: 0 });
  sections.forEach(section => observer.observe(section));
}

// Fictional [density, tensile modulus, melting point] rows only.
const demo = document.querySelector('#grade-demo');
if (demo) {
  const globalGrades = [[890, 1100, 165], [930, 850, 130], [1000, 2200, 190], [1060, 2800, 220], [1150, 2450, 255], [1210, 3100, 185], [1330, 4500, 270], [1450, 3800, 235]];
  const caeGrades = [[900, 1200, 150], [990, 1550, 180], [1100, 2100, 200], [1120, 2900, 250], [1280, 3600, 225], [1380, 4100, 260], [1420, 3300, 280]];
  // Fixed PCA fit for globalGrades. Rows are the first two right singular
  // vectors of the standardised matrix, divided by each column's population
  // std. Mean centring cancels when projecting grade minus target.
  const projection = [[0.003146643125545884, 0.0005137173622171588, 0.01257727686992625], [0.003207807438473357, 0.00014616754314252344, -0.01786201844391066]];
  const sliders = [...demo.querySelectorAll('input')];
  const lists = demo.querySelectorAll('ol');
  function rankGrades() {
    const target = sliders.map(input => {
      input.previousElementSibling.textContent = input.value;
      return input.valueAsNumber;
    });
    [globalGrades, caeGrades].forEach((grades, group) => {
      const ranked = grades.map((grade, i) => {
        const delta = projection.map(row =>
          row.reduce((sum, weight, j) => sum + weight * (grade[j] - target[j]), 0));
        return { id: (group ? 'C' : 'G') + (i + 1), distance: Math.hypot(...delta) };
      }).sort((a, b) => a.distance - b.distance);
      lists[group].replaceChildren(...ranked.slice(0, 5).map(match => {
        const item = document.createElement('li');
        item.textContent = match.id + ' · ' + match.distance.toFixed(2);
        return item;
      }));
    });
  }
  sliders.forEach(input => input.addEventListener('input', rankGrades));
  rankGrades();
  demo.hidden = false;
}
