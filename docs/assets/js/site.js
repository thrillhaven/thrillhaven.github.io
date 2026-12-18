// Thrillhaven site: progressive enhancement only. The pages work without this file.
// Adds a Copy button to each command block.
(function () {
  if (!navigator.clipboard) return;
  document.querySelectorAll('.code pre').forEach(function (pre) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-btn';
    button.textContent = 'Copy';
    button.setAttribute('aria-label', 'Copy command');
    button.addEventListener('click', function () {
      navigator.clipboard.writeText(pre.innerText.trim()).then(function () {
        button.textContent = 'Copied';
        setTimeout(function () { button.textContent = 'Copy'; }, 1600);
      }, function () {
        button.textContent = 'Select it';
      });
    });
    pre.parentNode.appendChild(button);
  });
})();

// Opens a folded section when a link points at it or at something inside it.
(function () {
  function openTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    var target = id && document.getElementById(id);
    if (!target) return;
    var fold = target.closest('details');
    if (fold && !fold.open) { fold.open = true; target.scrollIntoView(); }
  }
  openTarget();
  window.addEventListener('hashchange', openTarget);
})();
