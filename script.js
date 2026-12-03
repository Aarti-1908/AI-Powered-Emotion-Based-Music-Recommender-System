const feelingInput = document.getElementById("feeling");
const recommendBtn = document.getElementById("recommendBtn");
const result = document.getElementById("result");
const voiceBtn = document.getElementById("voiceBtn");

recommendBtn.addEventListener("click", async () => {
  const text = feelingInput.value.trim();
  if (!text) {
    alert("Please describe how you feel first.");
    feelingInput.focus();
    return;
  }

  recommendBtn.disabled = true;
  recommendBtn.textContent = "Finding music...";
  try {
    const response = await fetch("/recommend", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");

    document.getElementById("emotion").textContent = data.emotion;
    document.getElementById("message").textContent = data.message;
    const songs = document.getElementById("songs");
    songs.innerHTML = "";
    data.songs.forEach(song => {
      const card = document.createElement("div");
      card.className = "song";
      const title = document.createElement("strong");
      title.textContent = song.title;
      const details = document.createElement("span");
      details.textContent = `${song.artist} • ${song.type}`;
      card.append(title, details);
      songs.appendChild(card);
    });
    result.classList.remove("hidden");
    result.scrollIntoView({ behavior: "smooth" });
  } catch (error) {
    alert(error.message);
  } finally {
    recommendBtn.disabled = false;
    recommendBtn.textContent = "Find My Music";
  }
});

// Optional browser speech-to-text. It fills the text box; Flask handles emotion detection.
voiceBtn.addEventListener("click", () => {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    document.getElementById("voiceStatus").textContent =
      "Speech recognition is not supported in this browser. Please type your feelings.";
    return;
  }
  const recognition = new SpeechRecognition();
  recognition.lang = "en-IN";
  recognition.interimResults = false;
  recognition.onresult = event => {
    feelingInput.value = event.results[0][0].transcript;
    document.getElementById("voiceStatus").textContent = "Voice captured. Click Find My Music.";
  };
  recognition.onerror = () => {
    document.getElementById("voiceStatus").textContent = "Could not capture voice. Please try again or type.";
  };
  recognition.start();
  document.getElementById("voiceStatus").textContent = "Listening...";
});
