import { init_chat, form, sendButton, input } from "./generate.js";

init_chat();

input.addEventListener('input', () => {
  input.style.height = 'auto';
  input.style.height = `${Math.min(input.scrollHeight, 140)}px`;
  sendButton.disabled = input.value.trim().length === 0;
});

input.addEventListener('keydown', (event) => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    if (input.value.trim()) form.requestSubmit();
  }
});
