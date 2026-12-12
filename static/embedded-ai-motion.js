(() => {
    "use strict";
    function init(root) {
        if (root.dataset.ready) return;
        root.dataset.ready = "1";
        const q = (name) => root.querySelector("[data-motion-" + name + "]");
        const a = q("acc"), g = q("gyro");
        function update() {
            const av = Number(a.value), gv = Number(g.value);
            const score = 4.25 * av + 2.73 * gv - 1.82;
            const prob = 1 / (1 + Math.exp(-score));
            q("acc-value").textContent = av.toFixed(2) + " m/s²";
            q("gyro-value").textContent = gv.toFixed(2) + " rad/s";
            q("score").textContent = score.toFixed(3);
            q("prob").textContent = (prob * 100).toFixed(1) + "%";
            q("bar").value = prob * 100;
            q("dot").setAttribute("cx", 45 + 275 * av / 3);
            q("dot").setAttribute("cy", 192 - 180 * gv / 3);
            q("dot").setAttribute("fill", score > 0 ? "#0d9488" : "#3b82f6");
            q("prediction").textContent = score > 0 ? "MOVING" : "STATIONARY";
        }
        a.addEventListener("input", update);
        g.addEventListener("input", update);
        q("stationary").addEventListener("click", () => {
            a.value = "0.05"; g.value = "0.05"; update();
        });
        q("moving").addEventListener("click", () => {
            a.value = "1.65"; g.value = "1.75"; update();
        });
        update();
    }
    function start() {
        document.querySelectorAll("[data-motion-ai-simulator]").forEach(init);
    }
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", start, { once: true });
    } else {
        start();
    }
})();
