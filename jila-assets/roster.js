const roster = document.getElementById('roster');
const snapshot = document.getElementById('snapshot');

function positionRoster() {
  // The portrait starts at row 7443 in the original 8631-pixel screenshot.
  const start = snapshot.height * (7443 - 15) / 8631;
  const remaining = snapshot.height - start;
  snapshot.style.marginBottom = Math.max(0, roster.clientHeight - remaining) + 'px';
  roster.scrollTop = start;
}

if (snapshot.complete) positionRoster();
else snapshot.addEventListener('load', positionRoster, { once: true });
