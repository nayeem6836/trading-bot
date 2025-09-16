import pandas as pd
from ta.momentum import RSIIndicator
from config import API_KEY, API_SECRET, LOT_SIZE, ACCESS_TOKEN
import upstox_client
from upstox_client.rest import ApiException

# Global variables
api_client = None
order_api = None
market_api = None
instruments_cache = None

def initialize_upstox(access_token):
    global api_client, order_api, market_api, instruments_cache

    configuration = upstox_client.Configuration(
        api_key=API_KEY,
        access_token=access_token,
        sandbox=True  # Set to False for live environment
    )
    api_client = upstox_client.ApiClient(configuration)
    order_api = upstox_client.OrderApiV3(api_client)
    market_api = upstox_client.MarketQuoteV3Api(api_client)

    # Load instruments and cache for token lookup
    instruments_cache = {}
    try:
        instruments = api_client.call_api(
            '/market/instruments', 'GET', response_type='json'
        )
        for inst in instruments:
            instruments_cache[inst['tradingsymbol']] = inst['instrument_token']
    except ApiException as e:
        print(f"Error fetching instruments: {e}")

def get_tradingsymbol(option_type, strike_price):
    suffix = "CE" if option_type == "CE" else "PE"
    return f"NIFTY{strike_price}{suffix}"

def get_instrument_token(tradingsymbol):
    if instruments_cache is None:
        raise Exception("Instruments cache not loaded. Call initialize_upstox first.")
    token = instruments_cache.get(tradingsymbol)
    if token is None:
        raise ValueError(f"Instrument token not found for {tradingsymbol}")
    return token

def place_order(option_type, strike_price, lots):
    if api_client is None or order_api is None:
        raise Exception("Upstox API client not initialized. Call initialize_upstox first.")

    tradingsymbol = get_tradingsymbol(option_type, strike_price)
    instrument_token = get_instrument_token(tradingsymbol)
    quantity = lots * LOT_SIZE

    body = upstox_client.PlaceOrderV3Request(
        quantity=quantity,
        product="D",  # Delivery, change accordingly
        validity="DAY",
        price=0,  # market order
        tag="auto_trade",
        instrument_token=instrument_token,
        order_type="MARKET",
        transaction_type="BUY",
        disclosed_quantity=0,
        trigger_price=0.0,
        is_amo=False
    )

    try:
        response = order_api.place_order(body)
        order_id = response.order_id if hasattr(response, 'order_id') else None
        print(f"Order placed with ID {order_id} for {quantity} units of {tradingsymbol}")
        return order_id
    except ApiException as e:
        print(f"Error placing order: {e}")
        return None

def check_order_status(order_id):
    if api_client is None or order_api is None or market_api is None:
        raise Exception("Upstox API client not initialized. Call initialize_upstox first.")

    try:
        orders = order_api.get_orders()
        for order in orders:
            if order.order_id == order_id:
                tradingsymbol = order.tradingsymbol
                instrument_token = get_instrument_token(tradingsymbol)
                quote_response = market_api.get_ltp([instrument_token])
                current_price = quote_response.ltp[instrument_token].last_traded_price
                return {"status": order.status, "current_price": current_price}
        return {"status": "unknown", "current_price": None}
    except ApiException as e:
        print(f"Error checking order status: {e}")
        return {"status": "error", "current_price": None}

def fetch_option_data(option_type, strike_price):
    if api_client is None or market_api is None:
        raise Exception("Upstox API client not initialized. Call initialize_upstox first.")

    tradingsymbol = get_tradingsymbol(option_type, strike_price)
    instrument_token = get_instrument_token(tradingsymbol)

    try:
        # Get latest price
        quote_response = market_api.get_ltp([instrument_token])
        ltp = quote_response.ltp[instrument_token].last_traded_price

        # Fetch historical data for RSI: upstox-python-sdk does not directly expose historical API yet,
        # So, need to implement historical data fetching or use alternate source or mock RSI for now.
        # For example, fallback RSI neutral value:
        rsi = 50
        return ltp, rsi
    except ApiException as e:
        print(f"Error fetching option data: {e}")
        return 0, 50  # fallback price 0 and neutral RSI

def calculate_rsi(close_prices, period=14):
    if len(close_prices) < period:
        return 50  # neutral RSI if not enough data
    series = pd.Series(close_prices)
    rsi_indicator = RSIIndicator(series, window=period)
    rsi = rsi_indicator.rsi().iloc[-1]
    return rsi
