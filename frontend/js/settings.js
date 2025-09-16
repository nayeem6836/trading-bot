const form = document.getElementById("settingsForm");

form.addEventListener("submit", (e) => {
  e.preventDefault();

  const apiKey = document.getElementById("apiKeyInput").value.trim();
  const redirectUri = document.getElementById("redirectInput").value.trim();
  const sandbox = document.getElementById("sandboxToggle").checked;

  // Store in local storage or send securely to your backend
  window.localStorage.setItem("upstox_api_key", apiKey);
  window.localStorage.setItem("upstox_redirect_uri", redirectUri);
  window.localStorage.setItem("upstox_sandbox", sandbox);

  alert("Settings saved! Reload the app for changes to take effect.");
});
