// Replace these with your actual API key and redirect URI
const API_KEY = "your_upstox_api_key_here";
const REDIRECT_URI = encodeURIComponent("https://your.redirect.uri/here");
const STATE = "xyz";

const loginBtn = document.getElementById("loginBtn");
loginBtn.addEventListener("click", () => {
  const oauthUrl = `https://api.upstox.com/v2/login/authorization/dialog?response_type=code&client_id=${API_KEY}&redirect_uri=${REDIRECT_URI}&scope=all&state=${STATE}`;
  window.location.href = oauthUrl;
});
