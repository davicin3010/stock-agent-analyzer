import yfinance as yf

def obtener_precio(ticker):
    accion = yf.Ticker(ticker)
    precio_actual = accion.history(period="1d")['Close'].iloc[-1]
    print(f"El precio actual de {ticker} es: ${precio_actual:.2f}")

if __name__ == "__main__":
    # Probamos con Apple
    obtener_precio("AAPL")