// Optional enhancement: the whole site remains readable without JavaScript.
// Show print controls only when their action is available.
document.querySelectorAll("[data-print]").forEach((button) => {
  button.hidden = false;
  button.addEventListener("click", () => window.print());
});

