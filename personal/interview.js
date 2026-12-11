"use strict";
const byId = id => document.getElementById(id);
const statusLine = byId("status");
const answer = byId("answer");
const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const mic = byId("mic");
let listening = null;
let count = 0;

async function request(path, data = {}) {
  const response = await fetch(path, {
    method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(data)
  });
  const result = await response.json();
  if (response.status === 401) showConnection(false);
  if (!response.ok) throw new Error(result.error || "Request failed.");
  return result;
}

function showConnection(connected) {
  byId("login").hidden = connected;
  byId("connected").hidden = !connected;
}

async function run(task) {
  const controls = document.querySelectorAll("button, textarea, select, input");
  controls.forEach(control => control.disabled = true);
  statusLine.textContent = "Working…";
  try {
    await task();
    statusLine.textContent = "";
  } catch (error) {
    statusLine.textContent = error.message;
  } finally {
    controls.forEach(control => control.disabled = false);
  }
}

byId("connect").onclick = () => run(async () => {
  location.assign((await request("/login")).url);
});
byId("logout").onclick = () => run(async () => {
  listening?.abort();
  window.speechSynthesis?.cancel();
  await request("/logout");
  location.replace("/mock-interview/");
});

function readPdf(file) {
  if (!file) return "";
  if (file.size > 2000000) throw new Error("Choose a PDF up to 2 MB.");
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result.split(",")[1]);
    reader.onerror = () => reject(new Error("Unable to read this file."));
    reader.readAsDataURL(file);
  });
}

async function turn(action) {
  if (listening) {
    listening.stop();
    statusLine.textContent = "Check your transcript before submitting.";
    return;
  }
  window.speechSynthesis?.cancel();
  const data = {action, answer: answer.value};
  if (action === "start") {
    data.focus = byId("focus").value;
    data.level = byId("level").value;
    data.pdf = await readPdf(byId("pdf").files[0]);
    data.resume = byId("resume").value;
    count = 0;
  } else if (action === "answer" && !data.answer.trim()) {
    throw new Error("Type or dictate your answer first.");
  }
  const {text} = await request("/turn", data);
  answer.value = "";
  byId("setup").hidden = true;
  byId("interview").hidden = action === "finish";
  byId("report").hidden = action !== "finish";
  if (action === "finish") {
    const report = byId("feedback");
    report.replaceChildren();
    for (const line of text.split("\n")) {
      const paragraph = document.createElement("p");
      paragraph.textContent = line;
      report.append(paragraph);
    }
    return;
  }
  byId("progress").textContent = "Question " + (++count);
  byId("question").textContent = text;
  if (byId("voice").checked && window.speechSynthesis) {
    speechSynthesis.speak(new SpeechSynthesisUtterance(text));
  }
}

byId("start").onclick = () => run(() => turn("start"));
byId("answerButton").onclick = () => run(() => turn("answer"));
byId("finish").onclick = () => run(() => turn("finish"));
byId("restart").onclick = () => location.reload();
byId("voice").onchange = () => window.speechSynthesis?.cancel();
mic.hidden = !Recognition;
mic.onclick = () => {
  if (listening) return listening.stop();
  window.speechSynthesis?.cancel();
  const recognition = new Recognition();
  recognition.lang = "en-IN";
  recognition.continuous = true;
  recognition.onresult = event => {
    for (let i = event.resultIndex; i < event.results.length; i++) {
      if (event.results[i].isFinal) answer.value = (answer.value + " " + event.results[i][0].transcript).trim();
    }
  };
  recognition.onerror = () => statusLine.textContent = "Dictation unavailable. Type your answer instead.";
  recognition.onend = () => {
    listening = null;
    mic.textContent = "Dictate answer";
  };
  recognition.start();
  listening = recognition;
  mic.textContent = "Stop dictation";
};
run(async () => showConnection((await request("/status")).connected)).then(() => {
  if (location.search.includes("signin=failed")) statusLine.textContent = "Sign-in failed. Retry and allow ChatGPT plan access.";
});
