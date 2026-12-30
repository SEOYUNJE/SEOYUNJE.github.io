// Dark is the default once; the theme toggle still wins afterwards
if (!localStorage.getItem("sp-space-default")) {
  localStorage.setItem("sp-space-default", "1");
  if (typeof setThemeSetting === "function") setThemeSetting("dark");
}

// Drifting star field with occasional meteors.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;
  const KEY = "sp-paused";
  let paused = localStorage.getItem(KEY) === "1";
  root.classList.toggle(KEY, paused);
  const skies = [];
  const buttons = [];

  document.querySelectorAll(".sp-hero").forEach((hero) => {
    const canvas = hero.querySelector(".sp-stars");
    const ctx = canvas.getContext("2d");
    let seed = 7;
    const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const stars = Array.from({ length: 220 }, () => ({ x: rand(), y: rand(), r: rand() ** 3 * 1.8 + 0.4, p: rand() * 6.3, blue: rand() < 0.18 }));
    let w = 0;
    let h = 0;
    let meteor = null;
    let nextMeteor = 2.5;
    let visible = true;

    const line = (x, y, tx, ty, width, color) => {
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(tx, ty);
      ctx.stroke();
    };

    // t: seconds of motion so far
    const draw = (t) => {
      ctx.clearRect(0, 0, w, h);
      const ease = reduced ? 1 : 1 - (1 - Math.min(t / 1.4, 1)) ** 3;
      const spread = 0.35 + 0.65 * ease;
      const tail = (1 - ease) * 0.22;
      for (const s of stars) {
        // bigger stars drift faster (parallax)
        const fx = (((s.x - t * s.r * 0.006) % 1) + 1) % 1;
        const dx = (fx - 0.5) * w;
        const dy = (s.y - 0.5) * h;
        const x = w / 2 + dx * spread;
        const y = h / 2 + dy * spread;
        ctx.globalAlpha = 0.65 + 0.35 * Math.sin(t * 2 + s.p);
        // zero-length lines are not painted
        line(x, y, x - dx * tail - 0.1, y - dy * tail, s.r, s.blue ? "#2496ed" : "#e5f2fc");
      }
      if (meteor) {
        const age = (t - meteor.t) / 0.9;
        const x = meteor.x * w - age * 320;
        const y = meteor.y * h + age * 140;
        ctx.globalAlpha = Math.sin(Math.PI * Math.min(age, 1));
        const glow = ctx.createLinearGradient(x, y, x + 120, y - 52);
        glow.addColorStop(0, "#fff");
        glow.addColorStop(1, "rgba(36, 150, 237, 0)");
        line(x, y, x + 120, y - 52, 2, glow);
        if (age >= 1) meteor = null;
      }
      ctx.globalAlpha = 1;
    };

    let time = 0;
    new ResizeObserver(() => {
      const dpr = devicePixelRatio || 1;
      w = canvas.clientWidth;
      h = canvas.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw(time);
    }).observe(canvas);

    if (reduced) return;
    new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(hero);
    skies.push((dt) => {
      if (!visible) return;
      time += dt;
      if (time > nextMeteor) {
        meteor = { t: time, x: 0.4 + Math.random() * 0.6, y: Math.random() * 0.35 };
        nextMeteor = time + 3 + Math.random() * 4;
      }
      draw(time);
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
    // a paused reload still needs the warp-in finished
    if (!paused) skies.forEach((step) => step(dt));
    requestAnimationFrame(loop);
  };
  if (paused) skies.forEach((step) => step(2));
  requestAnimationFrame(loop);
})();
