(() => {
    "use strict";
    function initialize() {
        document.querySelectorAll("[data-ai-deploy-memory]").forEach(root => {
            if (root.dataset.ready) return;
            root.dataset.ready = "1";
            const q = key => root.querySelector("[data-mem-" + key + "]");
            const update = () => {
                const n = Math.max(0, Number(q("params").value) || 0);
                const p = Number(root.querySelector("[data-mem-precision]:checked").value);
                q("original").textContent = (n * 4 / 1e6).toFixed(3) + " MB";
                q("optimized").textContent = (n * p / 8 / 1e6).toFixed(3) + " MB";
                q("bar").value = p / 32 * 100;
                q("reduction").textContent = (100 - p / 32 * 100).toFixed(0) + "%";
            };
            root.addEventListener("input", update);
            root.addEventListener("change", update);
            update();
        });
        document.querySelectorAll("[data-ai-deploy-latency]").forEach(root => {
            if (root.dataset.ready) return;
            root.dataset.ready = "1";
            const q = key => root.querySelector("[data-lat-" + key + "]");
            const update = () => {
                const pre = Number(q("pre").value);
                const inf = Number(q("infer").value);
                const post = Number(q("post").value);
                const total = pre + inf + post;
                [["pre", pre], ["infer", inf], ["post", post]].forEach(([k,v]) => {
                    q(k+"-value").textContent = v + " ms";
                    q(k+"-bar").style.width = (v / total * 100) + "%";
                });
                q("total").textContent = total + " ms";
                q("fps").textContent = (1000 / total).toFixed(1) + " FPS";
            };
            root.addEventListener("input", update);
            update();
        });
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initialize, {once:true});
    else initialize();
})();
