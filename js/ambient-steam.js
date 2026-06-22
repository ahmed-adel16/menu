(function () {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  var isCategories = document.body.classList.contains("categories-hub");
  var coverPage = document.querySelector(".cover-page");
  if (!isCategories && !coverPage) return;

  var layer = document.createElement("div");
  layer.className = "ambient-steam";
  layer.setAttribute("aria-hidden", "true");

  if (coverPage) {
    coverPage.classList.add("has-cover-steam");
    var inner = coverPage.querySelector(".page-inner");
    coverPage.insertBefore(layer, inner);
  } else {
    document.body.classList.add("has-ambient-steam");
    document.body.prepend(layer);
  }

  var mobile = window.matchMedia("(max-width: 900px)").matches;
  var maxPuffs = mobile ? 32 : 44;
  var active = 0;
  var vh = window.innerHeight || 700;

  function spawn() {
    if (active >= maxPuffs) return;
    active++;

    var roll = Math.random();
    var kind = roll < 0.38 ? "dot" : roll < 0.72 ? "puff" : "plume";
    var puff = document.createElement("span");
    puff.className = "steam-" + kind;

    var size;
    var peak;
    var dur;

    if (kind === "dot") {
      size = 16 + Math.random() * 20;
      peak = 0.22 + Math.random() * 0.2;
      dur = 10000 + Math.random() * 8000;
    } else if (kind === "puff") {
      size = 64 + Math.random() * 72;
      peak = 0.18 + Math.random() * 0.18;
      dur = 13000 + Math.random() * 9000;
    } else {
      size = 90 + Math.random() * 90;
      peak = 0.14 + Math.random() * 0.16;
      dur = 15000 + Math.random() * 10000;
    }

    var x = 2 + Math.random() * 96;
    var y = 96 + Math.random() * 22;
    var dx = (Math.random() - 0.5) * (kind === "dot" ? 70 : 120);
    var dy = -(vh * (1.08 + Math.random() * 0.38) + size * 1.2);
    var scale0 = 0.4 + Math.random() * 0.15;
    var heightMul = kind === "plume" ? 1.1 + Math.random() * 0.5 : 0.9 + Math.random() * 0.55;

    puff.style.left = x + "%";
    puff.style.top = y + "%";
    puff.style.width = size + "px";
    puff.style.height = size * heightMul + "px";
    puff.style.setProperty("--dx", dx + "px");
    puff.style.setProperty("--dy", dy + "px");
    puff.style.setProperty("--peak", String(peak));
    puff.style.setProperty("--s0", String(scale0));
    puff.style.setProperty("--dur", dur + "ms");

    layer.appendChild(puff);
    puff.addEventListener("animationend", function () {
      puff.remove();
      active--;
    });
  }

  function schedule() {
    spawn();
    if (Math.random() < 0.55 && active < maxPuffs - 3) {
      window.setTimeout(spawn, 180 + Math.random() * 320);
    }
    window.setTimeout(schedule, 550 + Math.random() * 750);
  }

  var initial = mobile ? 14 : 12;
  for (var i = 0; i < initial; i++) {
    window.setTimeout(spawn, i * 160);
  }
  schedule();
})();
