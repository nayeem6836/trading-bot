// Parse URL parameters to get 'code'
function getQueryParam(param) {
  const urlParams = new URLSearchParams(window.location.search);
  return urlParams.get(param);
}

const statusText = document.getElementById("statusText");

async function exchangeCodeForToken(code) {
  try {
    // Example API endpoint for exchanging authorization code for access token
    // Replace with your backend endpoint that performs this securely
    const response = await fetch("/api/exchange_token", {  
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code }),
    });
    const data = await response.json();

    if (data.access_token) {
      statusText.textContent = "Login successful! Redirecting to dashboard...";
      // Save token securely here (e.g., localStorage/sessionStorage) and redirect
      window.localStorage.setItem("upstox_access_token", data.access_token);
      setTimeout(() => window.location.href = "dashboard.html", 1500);
    } else {
      statusText.textContent = "Failed to get access token.";
    }
  } catch (err) {
    statusText.textContent = "Error during token exchange: " + err.message;
  }
}

const code = getQueryParam("code");
if (code) {
  exchangeCodeForToken(code);
} else {
  statusText.textContent = "No code found in URL. Please login again.";
}
