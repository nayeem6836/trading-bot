from upstox_client import ApiClient, Configuration
import webbrowser

API_KEY = "your_upstox_api_key_here"
API_SECRET = "your_upstox_api_secret_here"
REDIRECT_URI = "https://your.redirect.url"  # As registered with Upstox

def get_login_url():
    base_url = (
        "https://api.upstox.com/v2/login/authorization/dialog"
        "?response_type=code"
        f"&client_id={API_KEY}"
        f"&redirect_uri={REDIRECT_URI}"
        "&scope=all"
        "&state=xyz"
    )
    return base_url

def exchange_code_for_token(code):
    configuration = Configuration(api_key=API_KEY, api_secret=API_SECRET)
    api_client = ApiClient(configuration)
    # Exchange the code for access token (you need to implement HTTP POST to Upstox token URL here)
    # This example does not include full token exchange HTTP call code because Upstox requires a manual step.
    pass

if __name__ == "__main__":
    print("Open this URL in your browser to login:")
    login_url = get_login_url()
    print(login_url)

    # Optionally open automatically
    webbrowser.open(login_url)

    code = input("Enter code from redirected URL: ").strip()
    # exchange_code_for_token(code)  # Implement this call to get token
