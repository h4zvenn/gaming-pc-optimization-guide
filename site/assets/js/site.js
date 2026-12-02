(() => {
  const guideMenu = document.querySelector('.guide-menu');
  if (guideMenu) {
    const mobileLayout = window.matchMedia('(max-width: 800px)');
    const syncMenu = () => { guideMenu.open = !mobileLayout.matches; };
    syncMenu();
    mobileLayout.addEventListener('change', syncMenu);

  }

  const labels = {
    copy: document.currentScript.dataset.copy,
    copied: document.currentScript.dataset.copied,
    failed: document.currentScript.dataset.copyFailed
  };

  document.querySelectorAll('main pre > code').forEach((code) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-button';
    button.textContent = labels.copy;
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(code.innerText);
        button.textContent = labels.copied;
      } catch {
        button.textContent = labels.failed;
      }
      window.setTimeout(() => {
        button.textContent = labels.copy;
      }, 2000);
    });
    code.parentElement.appendChild(button);
  });
})();
