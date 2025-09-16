import time
from data_fetcher import fetch_option_data
from broker_api import place_order, check_order_status, initialize_upstox
from config import (
    MARKET_PRICE,
    CE_STRIKE,
    PE_STRIKE,
    PROFIT_TARGET_PERCENT,
    STOP_LOSS_PERCENT,
    ACCESS_TOKEN,  # Make sure ACCESS_TOKEN is defined in config.py
)

def calculate_lots_ce(rsi):
    if 11 <= rsi < 16:
        return 4
    elif 16 <= rsi < 18:
        return 2
    elif 18 <= rsi <= 20:
        return 1
    return 0

def calculate_lots_pe(rsi):
    if 90 <= rsi < 95:
        return 2
    elif 95 <= rsi:
        return 4
    elif 80 <= rsi < 85:
        return 1
    return 0

def execute_trade(option_type, strike_price):
    price, rsi = fetch_option_data(option_type, strike_price)
    lots = 0
    if option_type == "CE":
        lots = calculate_lots_ce(rsi)
    elif option_type == "PE":
        lots = calculate_lots_pe(rsi)
    
    if lots > 0:
        order_id = place_order(option_type, strike_price, lots)
        entry_price = price
        print(f"Entry price: {entry_price:.2f}, RSI: {rsi:.2f}, Lots: {lots}")
        monitor_trade(order_id, entry_price)
    else:
        print(f"No trading opportunity for {option_type} based on RSI")

def monitor_trade(order_id, entry_price):
    while True:
        status_info = check_order_status(order_id)
        current_price = status_info["current_price"]
        profit_percent = ((current_price - entry_price) / entry_price) * 100
        loss_percent = ((entry_price - current_price) / entry_price) * 100

        print(f"Order {order_id} current price: {current_price:.2f}, P/L%: {profit_percent:.2f}")

        if profit_percent >= PROFIT_TARGET_PERCENT:
            print(f"Target profit reached. Exiting order {order_id}.")
            break
        if loss_percent >= STOP_LOSS_PERCENT:
            print(f"Stop loss triggered. Exiting order {order_id}.")
            break
        
        time.sleep(5)

if __name__ == "__main__":
    # Initialize Upstox API client with access token before trading
    initialize_upstox(ACCESS_TOKEN)

    # Start trading logic after authentication setup
    execute_trade("CE", CE_STRIKE)
    execute_trade("PE", PE_STRIKE)
