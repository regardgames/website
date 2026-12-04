/* Regard Games: melhoria opcional do seletor de idioma (o site funciona sem JavaScript).
   Fecha o menu com Esc (devolvendo o foco) e ao clicar fora dele. Não guarda nada no navegador. */
(function () {
  var menus = document.querySelectorAll('details.lang-menu');
  if (!menus.length) return;
  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape') return;
    menus.forEach(function (menu) {
      if (!menu.open) return;
      menu.open = false;
      menu.querySelector('summary').focus();
    });
  });
  document.addEventListener('click', function (event) {
    menus.forEach(function (menu) {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  });
})();
