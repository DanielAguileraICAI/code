/* Contents links to a case open that case in the practice view. */
(function () {
  document.querySelectorAll('a.qz-case-link').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var s = document.getElementById('qz-test'); if (!s) return;
      e.preventDefault(); s.value = a.dataset.case; s.dispatchEvent(new Event('change'));
    });
  });
})();
