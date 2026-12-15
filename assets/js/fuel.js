(() => {
  const panel = document.querySelector('#estimate');
  const inputs = [...panel.querySelectorAll('input')];
  const result = panel.querySelector('output');
  const fmt = new Intl.NumberFormat('en-GB', {maximumFractionDigits: 2});
  function calculate() {
    if (inputs.some(input => !input.validity.valid)) {
      result.textContent = 'Check all three values. The starting consumption must be positive.';
      return;
    }
    const [km, before, after] = inputs.map(input => input.valueAsNumber);
    const diff = km * (before - after) / 100;
    if (Math.abs(diff) < 0.005) {
      result.textContent = 'No measurable annual difference at this precision.';
      return;
    }
    const direction = diff > 0 ? 'less' : 'more';
    const litres = Math.abs(diff);
    result.textContent = fmt.format(litres) + ' L ' + direction + ' diesel · about ' +
      fmt.format(litres * 10.19 / 3.785411784) + ' kg ' + direction + ' tailpipe CO₂ per year';
  }
  panel.addEventListener('input', calculate);
  calculate();
})();
