// Dark is the default once; the theme toggle still wins afterwards
if (!localStorage.getItem("sp-space-default")) {
  localStorage.setItem("sp-space-default", "1");
  if (typeof setThemeSetting === "function") setThemeSetting("dark");
}

// Star field with the projects orbiting the portrait.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;
  const KEY = "sp-paused";
  const COLORS = ["#e5f2fc", "#2496ed", "#9ccfff", "#5aaeff"];
  const PHASES = [0.6, 2.7, 4.4, 0.1];
  const TAU = Math.PI * 2;
  let paused = localStorage.getItem(KEY) === "1";
  root.classList.toggle(KEY, paused);
  const skies = [];
  const buttons = [];

  // new projects in the About list become new planets
  const names = [...document.querySelectorAll(".sp-repos a")].map((a) => a.textContent);

  document.querySelectorAll(".sp-hero").forEach((hero) => {
    const canvas = hero.querySelector(".sp-stars");
    const ctx = canvas.getContext("2d");
    const inner = hero.querySelector(".sp-hero-inner");
    const system = hero.querySelector(".sp-system");
    let seed = 7;
    const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const stars = Array.from({ length: 170 }, () => ({ x: rand(), y: rand(), r: rand() ** 3 * 1.3 + 0.4, p: rand() * TAU }));
    let w = 0;
    let h = 0;
    let time = 0;
    let visible = true;

    const dot = (x, y, r, color, alpha = 1) => {
      ctx.globalAlpha = alpha;
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.arc(x, y, r, 0, TAU);
      ctx.fill();
      ctx.globalAlpha = 1;
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (const s of stars) dot(s.x * w, s.y * h, s.r, "#e5f2fc", 0.45 + 0.35 * Math.sin(time * 1.3 + s.p));

      const box = system?.getBoundingClientRect();
      const origin = canvas.getBoundingClientRect();
      const cx = box ? box.left - origin.left + box.width / 2 : w * 0.85;
      const cy = box ? box.top - origin.top + box.height / 2 : h * 0.55;
      const outer = Math.max(60, Math.min(box ? 250 : 170, box ? w - cx - 16 : w * 0.3));
      const count = system ? names.length : COLORS.length;
      if (!system) dot(cx, cy, 14, "#2496ed");
      ctx.font = `600 ${w < 900 ? 11 : 13}px "Exo 2", sans-serif`;
      ctx.textAlign = "center";

      for (let i = 0; i < count; i++) {
        const rx = outer * (0.55 + (0.45 * i) / Math.max(count - 1, 1));
        const ry = rx * 0.55;
        const color = COLORS[i % COLORS.length];
        const angle = PHASES[i % PHASES.length] + (time * 0.2) / (1 + i * 0.6);
        const at = (a) => [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry];
        ctx.strokeStyle = "rgba(156, 207, 255, 0.25)";
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.ellipse(cx, cy, rx, ry, 0, 0, TAU);
        ctx.stroke();
        for (let k = 1; k < 22; k++) dot(...at(angle - k * 0.022), 2, color, 0.5 * (1 - k / 22));
        const [x, y] = at(angle);
        dot(x, y, 14, color, 0.2);
        dot(x, y, system ? 8 : 5, color);
        if (system) {
          const half = ctx.measureText(names[i]).width / 2 + 6;
          ctx.fillStyle = "#e5f2fc";
          ctx.fillText(names[i], Math.min(Math.max(x, half), w - half), y + 24);
        }
      }
    };

    new ResizeObserver(() => {
      const dpr = devicePixelRatio || 1;
      w = canvas.clientWidth;
      h = canvas.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw();
    }).observe(canvas);
    document.fonts.ready.then(draw);

    if (reduced) return;
    new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(hero);
    skies.push((dt) => {
      if (!visible) return;
      time += dt;
      draw();
    });

    const button = document.createElement("button");
    button.type = "button";
    button.className = "sp-pause";
    button.addEventListener("click", () => {
      paused = !paused;
      localStorage.setItem(KEY, paused ? "1" : "0");
      root.classList.toggle(KEY, paused);
      label();
    });
    hero.append(button);
    buttons.push(button);
  });

  const label = () =>
    buttons.forEach(
      (b) =>
        (b.textContent = location.pathname.startsWith("/en/") ? (paused ? "Play motion" : "Pause motion") : paused ? "움직임 켜기" : "움직임 멈추기")
    );
  label();

  if (reduced || !skies.length) return;
  let last = performance.now();
  const loop = (now) => {
    const dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!paused) skies.forEach((step) => step(dt));
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
})();
