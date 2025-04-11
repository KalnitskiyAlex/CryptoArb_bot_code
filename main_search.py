import ccxt
from datetime import datetime

exchanges = {
    'binance': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'bybit': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'okx': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'kucoin': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'gate': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'mexc': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'bitget': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'huobi': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'bingx': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None},
    'coinbase': {'pairs': ['ETH/USDT', 'ETH/BTC'], 'withdraw': None}
}
import ccxt
print(ccxt.exchanges)

# def get_exchange_data(exchange_id):
#     try:
#         exchange = getattr(ccxt, exchange_id)()
#         exchange.load_markets()
#
#         # Получаем данные по стакану
#         data = {}
#         for pair in exchanges[exchange_id]['pairs']:
#             orderbook = exchange.fetch_order_book(pair)
#             data[pair] = {
#                 'bid': orderbook['bids'][0][0] if len(orderbook['bids']) > 0 else None,
#                 'ask': orderbook['asks'][0][0] if len(orderbook['asks']) > 0 else None
#             }
#
#         # Проверяем статус вывода
#         currencies = exchange.fetch_currencies()
#         if 'ETH' in currencies:
#             exchanges[exchange_id]['withdraw'] = currencies['ETH'].get('withdraw', False)
#
#         return data
#
#     except Exception as e:
#         print(f"Ошибка на {exchange_id}: {str(e)}")
#         return None
#
#
# if __name__ == "__main__":
#     # Сбор данных
#     results = {}
#     for exchange_id in exchanges:
#         results[exchange_id] = get_exchange_data(exchange_id)
#
#     # Анализ данных
#     usdt_bids = []
#     print(usdt_bids)
#     usdt_asks = []
#     print(usdt_asks)
#
#     for exchange_id, data in results.items():
#         if data and 'ETH/USDT' in data:
#             usdt_bids.append((exchange_id, data['ETH/USDT']['bid']))
#             usdt_asks.append((exchange_id, data['ETH/USDT']['ask']))
#
#     min_bid = min(usdt_bids, key=lambda x: x[1])
#     max_ask = max(usdt_asks, key=lambda x: x[1])
#     spread = ((max_ask[1] - min_bid[1]) / min_bid[1]) * 100
#
#     # Вывод результатов
#     print(f"Актуальные данные на {datetime.now().strftime('%Y-%m-%d %H:%M')}:")
#     print(f"Биржа с минимальной ценой покупки: {min_bid[0]} ({min_bid[1]} USDT)")
#     print(f"Биржа с максимальной ценой продажи: {max_ask[0]} ({max_ask[1]} USDT)")
#     print(f"Спред: {spread:.2f}%")
