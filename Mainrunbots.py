import requests
import websocket
import threading
import json
import time

BINANCE_REST = "https://api.binance.com/api/v3/ticker/price?symbol=XRPUSDT"
BINANCE_WS = "wss://stream.binance.com:9443/ws/xrpusdt@ticker"

def test_rest():
    print("----- TESTING BINANCE REST API -----")
    try:
        r = requests.get(BINANCE_REST, timeout=5)
        print("REST STATUS:", r.status_code)
        print("REST DATA:", r.json())
    except Exception as e:
        print("REST ERROR:", e)

def ws_on_message(ws, msg):
    data = json.loads(msg)
    print("WS DATA:", data.get("c"))
    ws.close()

def ws_on_error(ws, err):
    print("WS ERROR:", err)

def ws_on_close(ws):
    print("WS CLOSED")

def test_websocket():
    print("\n----- TESTING BINANCE WEBSOCKET -----")
    ws = websocket.WebSocketApp(
        BINANCE_WS,
        on_message=ws_on_message,
        on_error=ws_on_error,
        on_close=ws_on_close
    )
    
    wst = threading.Thread(target=ws.run_forever)
    wst.start()

    time.sleep(5)  # wait 5 sec then close
    ws.close()

if __name__ == "__main__":
    test_rest()
    test_websocket()