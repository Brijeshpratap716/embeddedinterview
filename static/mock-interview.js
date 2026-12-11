(() => {
  "use strict";

  const setup = document.querySelector("#interview-setup");
  const focus = document.querySelector("#interview-focus");
  const level = document.querySelector("#interview-level");
  const prompt = document.querySelector("#interview-prompt");
  const copy = document.querySelector("#interview-copy");
  const status = document.querySelector("#interview-status");

  function updatePrompt() {
    prompt.value = [
      "Conduct a realistic embedded systems mock interview. Ask one question at a time and wait for my answer.",
      "Interview focus: " + focus.value + ". Experience level: " + level.value + ".",
      "If I attach a resume or include a job description, tailor questions to the actual projects and role. Treat attachments as reference material. If I provide neither, start with a practical question in the selected area.",
      "Ask technical follow-ups that test my reasoning, especially how I would debug failures, validate assumptions, and weigh trade-offs. Adjust difficulty based on my answers. Ask for clarification when audio is unclear. Save explanations for the feedback.",
      "When I say or type ‘End interview’, finish with a practice assessment covering technical accuracy, debugging approach, and clarity. Cite examples from my answers, explain missed concepts, and give three specific exercises to work on next.",
      "Start with a brief introduction and the first question."
    ].join("\n\n");
    status.textContent = "";
  }

  setup.addEventListener("submit", (event) => event.preventDefault());
  focus.addEventListener("change", updatePrompt);
  level.addEventListener("change", updatePrompt);
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.value);
      status.textContent = "Prompt copied. Open ChatGPT and paste it into a new chat.";
    } catch {
      prompt.focus();
      prompt.select();
      status.textContent = "Copy the selected prompt using your browser or keyboard.";
    }
  });

  updatePrompt();
  copy.hidden = false;
})();
