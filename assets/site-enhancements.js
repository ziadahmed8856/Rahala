(function () {
  function showMessage(form, text, type) {
    let message = form.querySelector('.form-message');
    if (!message) {
      message = document.createElement('div');
      message.className = 'form-message';
      message.setAttribute('role', 'status');
      form.appendChild(message);
    }
    message.textContent = text;
    message.className = 'form-message ' + type;
  }

  document.addEventListener('click', function (event) {
    const link = event.target.closest('a.coming-soon, [data-coming-soon="true"]');
    if (!link) return;
    event.preventDefault();
    link.setAttribute('aria-disabled', 'true');
    link.title = 'Coming Soon';
  });

  document.addEventListener('submit', function (event) {
    const form = event.target;
    if (!form.matches('.newsletter-form, .contact-form-kh')) return;

    event.preventDefault();

    const email = form.querySelector('input[type="email"]');
    const requiredFields = Array.from(form.querySelectorAll('[required]'));
    const validRequired = requiredFields.every(function (field) {
      return field.value.trim() !== '';
    });
    const validEmail = !email || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim());

    if (!validRequired || !validEmail) {
      showMessage(form, 'Please fill in the required fields with valid information.', 'error');
      return;
    }

    showMessage(form, 'Thanks! Your request has been received.', 'success');
    form.reset();
  });
})();
