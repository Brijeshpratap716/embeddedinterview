(() => {
    "use strict";
    const flags = ["ENABLE", "TX_ENABLE", "RX_ENABLE", "INT_ENABLE"];
    function start() {
        document.querySelectorAll("[data-cpp-register-mask]").forEach(root => {
            if (root.dataset.ready) return;
            root.dataset.ready = "1";
            function update() {
                let mask = 0;
                root.querySelectorAll("[data-mask-flag]").forEach(input => {
                    if (input.checked) mask |= 1 << Number(input.dataset.maskFlag);
                });
                root.querySelectorAll("[data-mask-bit]").forEach(cell => {
                    const on = Boolean(mask & (1 << Number(cell.dataset.maskBit)));
                    cell.textContent = on ? "1" : "0";
                    cell.style.background = on ? "rgba(13,148,136,.15)" : "transparent";
                    cell.style.borderColor = on ? "#0d9488" : "#94a3b8";
                });
                root.querySelector("[data-mask-binary]").textContent = mask.toString(2).padStart(8, "0");
                root.querySelector("[data-mask-hex]").textContent = "0x" + mask.toString(16).toUpperCase().padStart(2, "0");
                root.querySelector("[data-mask-decimal]").textContent = mask;
                root.querySelector("[data-mask-expression]").textContent =
                    "Control flags = " + (flags.filter((_, i) => mask & (1 << i)).map(s => "Control::" + s).join(" | ") || "Control::NONE") + ";";
            }
            root.addEventListener("change", update);
            update();
        });
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start, {once:true});
    else start();
})();