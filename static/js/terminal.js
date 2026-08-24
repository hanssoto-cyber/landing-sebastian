(function () {
    "use strict";

    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    /* ---------- Menú móvil ---------- */
    var toggle = document.getElementById("navToggle");
    var links = document.getElementById("navLinks");
    if (toggle && links) {
        toggle.addEventListener("click", function () {
            var open = links.classList.toggle("is-open");
            toggle.setAttribute("aria-expanded", open ? "true" : "false");
        });
        links.querySelectorAll("a").forEach(function (a) {
            a.addEventListener("click", function () {
                links.classList.remove("is-open");
                toggle.setAttribute("aria-expanded", "false");
            });
        });
    }

    /* ---------- Reveal al hacer scroll ---------- */
    var reveals = document.querySelectorAll(".reveal");
    if (reduceMotion || !("IntersectionObserver" in window)) {
        reveals.forEach(function (el) { el.classList.add("is-visible"); });
    } else {
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) {
                if (e.isIntersecting) {
                    e.target.classList.add("is-visible");
                    io.unobserve(e.target);
                }
            });
        }, { threshold: 0.12 });
        reveals.forEach(function (el) { io.observe(el); });
    }

    /* ---------- Efecto de tipeo en el hero ---------- */
    var heroCmd = document.getElementById("heroCmd");
    if (heroCmd) {
        var text = "cat perfil.json | grep --color skills";
        if (reduceMotion) {
            heroCmd.textContent = text;
        } else {
            var i = 0;
            (function type() {
                if (i <= text.length) {
                    heroCmd.textContent = text.slice(0, i++);
                    setTimeout(type, 55);
                }
            })();
        }
    }

    /* ---------- Matrix rain ---------- */
    var canvas = document.getElementById("matrix");
    if (canvas && !reduceMotion) {
        var ctx = canvas.getContext("2d");
        var chars = "01ｱｲｳｴｵｶｷｸ<>/{}[]#$%&*+=ABCDEF0123456789".split("");
        var fontSize = 14;
        var columns, drops;

        function resize() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            columns = Math.floor(canvas.width / fontSize);
            drops = [];
            for (var x = 0; x < columns; x++) {
                drops[x] = Math.random() * -100;
            }
        }
        resize();
        window.addEventListener("resize", resize);

        function draw() {
            ctx.fillStyle = "rgba(5, 8, 5, 0.08)";
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = "#00ff41";
            ctx.font = fontSize + "px monospace";
            for (var i = 0; i < drops.length; i++) {
                var ch = chars[Math.floor(Math.random() * chars.length)];
                ctx.fillText(ch, i * fontSize, drops[i] * fontSize);
                if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
                    drops[i] = 0;
                }
                drops[i]++;
            }
        }
        setInterval(draw, 55);
    }
})();
