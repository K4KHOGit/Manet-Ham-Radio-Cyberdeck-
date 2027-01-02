// Follow the MANET panel colour (green/amber/red). Cached so the page never flashes the wrong colour.
(function () {
  const set = n => { if (!["green", "amber", "red", "day"].includes(n)) return;
    const h = document.documentElement; h.classList.remove("manet-green", "manet-amber", "manet-red", "manet-day"); h.classList.add("manet-" + n);
    try { localStorage.manetTheme = n; } catch (e) {} };
  try { set(localStorage.manetTheme || "green"); } catch (e) { set("green"); }
  const poll = () => fetch("http://127.0.0.1:8095/theme", { cache: "no-store" }).then(r => r.json()).then(j => set(j.name)).catch(() => {});
  poll(); setInterval(poll, 3000);
})();
