import json
import logging
import webbrowser
from fyers_apiv3 import fyersModel

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load credentials from config.json
try:
    with open('config.json', 'r') as f:
        config = json.load(f)
    FYERS_CLIENT_ID = config['client_id']
    FYERS_APP_SECRET = config['app_secret']
    FYERS_REDIRECT_URI = config['redirect_uri']
except FileNotFoundError:
    logging.error("config.json not found. Using hardcoded credentials.")
    FYERS_CLIENT_ID = "your-fyers-client-id"  # Replace only for testing, avoid in production
    FYERS_APP_SECRET = "your-fyers-app-secret"
    FYERS_REDIRECT_URI = "your-redirect-uri"

# Initialize session
app_session = fyersModel.SessionModel(
    client_id=FYERS_CLIENT_ID,
    secret_key=FYERS_APP_SECRET,
    redirect_uri=FYERS_REDIRECT_URI,
    response_type="code",
    state="sample_state",
    grant_type="authorization_code"
)

# Generate and open login URL
generate_token_url = app_session.generate_authcode()
logging.info(f"Login URL: {generate_token_url}")
webbrowser.open(generate_token_url)

# Prompt for auth code
auth_code = input("Enter the auth_code from the redirect URL: ")

# Generate access token
try:
    app_session.set_token(auth_code)
    response = app_session.generate_token()
    if "access_token" in response:
        access_token = response["access_token"]
        logging.info(f"Access Token: {access_token}")
        # Save token to a file for reuse
        with open('access_token.txt', 'w') as f:
            f.write(access_token)
    else:
        logging.error(f"Error generating token: {response}")
except Exception as e:
    logging.error(f"Authentication failed: {str(e)}")

# Initialize Fyers API client
fyers = fyersModel.FyersModel(
    client_id=FYERS_CLIENT_ID,
    token=access_token,
    is_async=False,
    log_path="fyers_logs"
)

# Test API call
try:
    profile = fyers.get_profile()
    logging.info(f"Profile: {profile}")
except Exception as e:
    logging.error(f"API call failed: {str(e)}")