{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fmodern\fcharset0 Courier;}
{\colortbl;\red255\green255\blue255;\red0\green0\blue0;}
{\*\expandedcolortbl;;\cssrgb\c0\c0\c0;}
\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\partightenfactor0

\f0\fs26 \cf0 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 from flask import Flask, jsonify\
import pandas as pd, requests, time\
from ta.trend import EMAIndicator\
from ta.momentum import RSIIndicator\
\
app = Flask(__name__)\
\
PAIRS = ["BTCUSDT", "ETHUSDT"]\
\
def get_price(pair):\
    try:\
        r = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol=\{pair\}")\
        return float(r.json()["price"])\
    except:\
        return None\
\
def generate_signal(pair):\
    prices = []\
    for _ in range(30):\
        p = get_price(pair)\
        if p:\
            prices.append(p)\
        time.sleep(0.1)\
    s = pd.Series(prices)\
    ema5 = EMAIndicator(s, window=5).ema_indicator().iloc[-1]\
    ema13 = EMAIndicator(s, window=13).ema_indicator().iloc[-1]\
    rsi = RSIIndicator(s, window=14).rsi().iloc[-1]\
    signal = "WAIT"\
    if ema5 > ema13 and rsi > 50:\
        signal = "BUY"\
    elif ema5 < ema13 and rsi < 50:\
        signal = "SELL"\
    return \{"pair": pair, "signal": signal, "rsi": round(rsi, 2)\}\
\
@app.route("/")\
def home():\
    result = \{p: generate_signal(p) for p in PAIRS\}\
    return jsonify(result)\
\
if __name__ == "__main__":\
    app.run(host="0.0.0.0", port=10000)\
}