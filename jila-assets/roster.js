const roster = document.getElementById('roster');
const snapshot = document.getElementById('snapshot');

function positionRoster() {
  // Keep the divider and white space above the alumni panel at row 6675.
  const start = snapshot.height * (6675 - 84) / 8631;
  const remaining = snapshot.height - start;
  snapshot.style.marginBottom = Math.max(0, roster.clientHeight - remaining) + 'px';
  roster.scrollTop = start;
}

if (snapshot.complete) positionRoster();
else snapshot.addEventListener('load', positionRoster, { once: true });
