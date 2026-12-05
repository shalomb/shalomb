(function () {
  document.addEventListener('click', function (e) {
    var scrollLink = e.target.closest('.js-scroll-to');
    if (scrollLink) {
      var href = scrollLink.getAttribute('href') || '';
      if (href.charAt(0) === '#' && href.length > 1) {
        var target = document.getElementById(href.slice(1));
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }
      return;
    }

    var toggle = e.target.closest('.js-toggle');
    if (toggle) {
      e.preventDefault();
      var banner = toggle.closest('.feature-banner, .timeline-header, .header');
      var container = banner || toggle.parentElement;
      if (!container) return;
      var items = container.querySelectorAll('.js-toggable');
      var expanding = toggle.textContent.trim().toLowerCase() === 'view all';
      items.forEach(function (el) {
        el.classList.toggle('_hidden', !expanding);
      });
      toggle.textContent = expanding ? 'Show less' : 'View all';
    }
  });
})();
