(() => {
    "use strict";
    function start() {
        document.querySelectorAll("[data-ai-roofline]").forEach(root => {
            if (root.dataset.ready) return;
            root.dataset.ready = "1";
            const q = k => root.querySelector("[data-roof-" + k + "]");
            function update() {
                const tops = +q("tops").value, bw = +q("bw").value, intensity = +q("intensity").value;
                const bound = bw * intensity / 1000, achieved = Math.min(tops, bound);
                q("tops-value").textContent = tops + " TOPS";
                q("bw-value").textContent = bw + " GB/s";
                q("intensity-value").textContent = intensity + " ops/byte";
                q("achieved").textContent = achieved.toFixed(2) + " TOPS";
                q("util").textContent = (achieved / tops * 100).toFixed(1) + "%";
                q("bar").value = achieved / tops * 100;
                q("bottleneck").textContent = bound < tops ? "Memory-bound" : bound === tops ? "Balanced" : "Compute-bound";
                q("ridge").textContent = (tops * 1000 / bw).toFixed(1) + " operations/byte";
            }
            root.addEventListener("input", update);
            update();
        });
        document.querySelectorAll("[data-ai-camera-bandwidth]").forEach(root => {
            if (root.dataset.ready) return;
            root.dataset.ready = "1";
            const q = k => root.querySelector("[data-cam-" + k + "]");
            function update() {
                const [w,h] = q("resolution").value.split("x").map(Number);
                const fps = +q("fps").value, bpp = +q("bpp").value, copies = +q("copies").value;
                const frame = w*h*bpp, raw = frame*fps/1e9;
                q("fps-value").textContent = fps + " FPS";
                q("copies-value").textContent = copies;
                q("frame").textContent = (frame/1e6).toFixed(2) + " MB";
                q("raw").textContent = raw.toFixed(3) + " GB/s";
                q("extra").textContent = (raw*2*copies).toFixed(3) + " GB/s";
                q("total").textContent = (raw*(1+2*copies)).toFixed(3) + " GB/s";
            }
            root.addEventListener("input", update);
            root.addEventListener("change", update);
            update();
        });
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start, {once:true});
    else start();
})();