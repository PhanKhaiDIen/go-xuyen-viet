// Giao diện pixel: nạp TRONG <head>, trước style.css có hiệu lực.
// 1) Phông Tiny5 chỉ sắc khi mỗi "pixel chữ" (= 1/8 cỡ chữ) bằng số NGUYÊN pixel thiết bị → tính cỡ chữ
//    và độ dày viền theo devicePixelRatio (Windows 125% / 150% vẫn sắc), ghi vào --f1 --f2 --u.
// 2) Icon pixel 8×8 bằng SVG thay emoji: <i data-ic="house"></i> hoặc pxIcon('house') trong JS.
(function () {
  const dpr = window.devicePixelRatio || 1;
  // cỡ chữ sắc, KHÔNG vượt quá cssPx (HUD chỉ cao 28px)
  const fit = (cssPx) => (Math.max(2, Math.floor((cssPx * dpr) / 8)) * 8) / dpr;
  const root = document.documentElement.style;
  root.setProperty('--f1', fit(16) + 'px');
  root.setProperty('--f2', fit(24) + 'px');
  root.setProperty('--u', Math.max(1, Math.round(dpr * 1.5)) / dpr + 'px');

  // '#' = màu chữ hiện tại, '+' = màu nhấn (--ic2), '.' = trống
  const ICONS = {
    house: ['...##...', '..####..', '.######.', '########', '.#++++#.', '.#+##+#.', '.#+##+#.', '.######.'],
    keys: ['........', '########', '#+.+.+.#', '#.+.+.+#', '#+.+.+.#', '#..++..#', '########', '........'],
    flame: ['...#....', '...##...', '..#+#...', '..#++#.#', '.#+++#.#', '#++#++##', '#+###+#.', '.######.'],
    book: ['######..', '#++++#..', '#+##+###', '#++++#+#', '#+##+#+#', '######+#', '..#++++#', '..######'],
    train: ['..####..', '.#++++#.', '.#+##+#.', '.######.', '.#+..+#.', '.######.', '..#..#..', '.#....#.'],
    pin: ['..####..', '.#++++#.', '#++##++#', '#++##++#', '.#++++#.', '..#++#..', '...##...', '........'],
    x: ['##....##', '###..###', '.######.', '..####..', '..####..', '.######.', '###..###', '##....##'],
    eye: ['........', '.##..##.', '#++##++#', '#++##++#', '#++..++#', '#++..++#', '.##..##.', '........'],
    hide: ['..####..', '..#++#..', '..#++#..', '###++###', '.#++++#.', '..#++#..', '...##...', '########'],
    check: ['........', '.......#', '......##', '#....##.', '##..##..', '.####...', '..##....', '........'],
    note: ['..######', '..#....#', '..#....#', '..#....#', '.##...##', '###..###', '###..###', '.#....#.'],
    mute: ['...#....', '..##....', '##+#.#.#', '#++#..#.', '#++#.#.#', '##+#....', '..##....', '...#....'],
    sound1: ['...#....', '..##....', '##+#.#..', '#++#.#..', '#++#.#..', '##+#.#..', '..##....', '...#....'],
    sound2: ['...#....', '..##..#.', '##+#.#.#', '#++#.#.#', '#++#.#.#', '##+#.#.#', '..##..#.', '...#....'],
    chart: ['#.......', '#....##.', '#....#+.', '#.##.#+.', '#.#+.#+.', '#.#+.#+.', '#.#+.#+.', '########'],
  };
  function pxIcon(name) {
    const rows = ICONS[name];
    if (!rows) return '';
    let a = '', b = '';
    rows.forEach((r, y) => [...r].forEach((c, x) => {
      if (c === '#') a += `M${x} ${y}h1v1h-1z`;
      else if (c === '+') b += `M${x} ${y}h1v1h-1z`;
    }));
    return `<svg class="ic" viewBox="0 0 8 8" aria-hidden="true" shape-rendering="crispEdges">` +
      `<path d="${a}" fill="currentColor"/>${b ? `<path d="${b}" fill="var(--ic2, currentColor)"/>` : ''}</svg>`;
  }
  window.pxIcon = pxIcon;
  const fill = () => document.querySelectorAll('i[data-ic]').forEach((el) => {
    if (!el.firstChild) el.innerHTML = pxIcon(el.dataset.ic);
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fill);
  else fill();
})();
