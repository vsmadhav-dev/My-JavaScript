const keys = {
    Q: "Heater 1",
    W: "Heater 2",
    E: "Heater 3",
    A: "Heater 4",
    S: "Clap",
    D: "Open-HH",
    Z: "Kick-n'-Hat",
    X: "Kick",
    C: "Closed-HH",
};

document.querySelectorAll(".drum-pad").forEach((pad) => {
    pad.addEventListener("click", () => {
        const audio = pad.querySelector("audio.clip");
        const display = document.getElementById("display");
        if (!audio) return;

        audio.currentTime = 0;
        audio.play().catch(() => {});
        if (display && keys[audio.id]) {
            display.textContent = keys[audio.id];
        }
    });
});

document.addEventListener("keydown", (event) => {
    const key = event.key.toUpperCase();
    const audio = document.getElementById(key);
    const display = document.getElementById("display");
    if (!audio || !keys[key]) return;

    audio.currentTime = 0;
    audio.play().catch(() => {});
    if (display) {
        display.textContent = keys[key];
    }
});