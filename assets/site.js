(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('main-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
  }

  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');
  function setErr(id, msg) {
    var input = document.getElementById(id);
    var el = document.getElementById(id + '-err');
    if (!el) return;
    el.textContent = msg || '';
    el.hidden = !msg;
    if (msg) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = form.elements['name'].value.trim();
    var email = form.elements['email'].value.trim();
    var topic = form.elements['topic'].value;
    var msg = form.elements['message'].value.trim();
    var consent = form.elements['consent'].checked;
    var first = null;
    setErr('name', name ? '' : 'יש להזין שם מלא.');
    if (!name) first = first || 'name';
    var okMail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    setErr('email', okMail ? '' : 'יש להזין כתובת דוא״ל תקינה.');
    if (!okMail) first = first || 'email';
    setErr('message', msg ? '' : 'יש לכתוב את תוכן הפנייה.');
    if (!msg) first = first || 'message';
    setErr('consent', consent ? '' : 'יש לאשר את מדיניות הפרטיות.');
    if (!consent) first = first || 'consent';
    if (first) {
      status.textContent = 'בטופס יש שדות שדורשים תיקון.';
      document.getElementById(first).focus();
      return;
    }
    var org = form.elements['org'].value.trim();
    var body = 'שם: ' + name + '\n' + (org ? 'ארגון: ' + org + '\n' : '') +
      'דוא״ל: ' + email + '\nנושא: ' + topic + '\n\n' + msg;
    var href = 'mailto:m.erez@sheco.co.il?cc=L.RAZ@sheco.co.il' +
      '&subject=' + encodeURIComponent('פנייה מהאתר: ' + topic) +
      '&body=' + encodeURIComponent(body);
    status.textContent = 'תוכנת הדואר שלכם נפתחת עם הפנייה. אם היא לא נפתחה, אפשר לכתוב ישירות לכתובת m.erez@sheco.co.il.';
    window.location.href = href;
  });
})();
