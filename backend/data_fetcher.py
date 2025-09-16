from broker_api import fetch_option_data

def fetch_option_data_wrapper(option_type, strike_price):
    """
    Real live data fetch using Upstox API.
    Calls the function implemented in broker_api.py.
    """
    return fetch_option_data(option_type, strike_price)
