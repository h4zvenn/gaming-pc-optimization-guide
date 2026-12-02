(() => {
  document.querySelectorAll('.game-art img').forEach((img) => {
    const hideBroken = () => { img.hidden = true; };
    img.addEventListener('error', hideBroken, { once: true });
    if (img.complete && img.naturalWidth === 0) hideBroken();
  });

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
