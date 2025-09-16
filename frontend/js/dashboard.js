document.getElementById("logoutBtn").addEventListener("click", () => {
  window.localStorage.removeItem("upstox_access_token");
  window.location.href = "index.html";
});

// Example to show saved token (you'll integrate your data fetching here)
const accessToken = window.localStorage.getItem("upstox_access_token");
const priceInfo = document.getElementById("priceInfo");

if (!accessToken) {
  priceInfo.textContent = "Not authenticated. Please login.";
} else {
  priceInfo.textContent = "Authenticated. Access Token: " + accessToken;
  // Fetch and update live market data using your backend or Upstox endpoint
}
