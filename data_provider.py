import yfinance as yf
import matplotlib.pyplot as plt
import os

def save_stock_chart(symbol, days=20):
    try:
        tkr = yf.Ticker(symbol)
        # 一度 history ではなく fast_info などで接続確認をするか、
        # 取得失敗時に備えて例外処理を入れます
        hist = tkr.history(period=f'{days}d')
        
        # yfinanceが None を返したり、空のデータを返した場合の処理
        if hist is None or hist.empty:
            print(f"警告: {symbol} のデータが取得できませんでした。")
            return None

        plt.figure(figsize=(10, 6))
        plt.plot(hist.index, hist['Close'], label='Close Price', color='#1f77b4')
        plt.title(f'{symbol} Stock Price - Last {days} Days')
        plt.xlabel('Date')
        plt.ylabel('Price (USD)')
        plt.grid(True, alpha=0.3)
        
        file_path = f"{symbol}_chart.png"
        plt.savefig(file_path)
        plt.close()
        
        return file_path

    except Exception as e:
        print(f"yfinance取得中にエラーが発生しました: {e}")
        return None
    
def get_stock_news(symbol):
    """
    yfinanceの最新構造(2026年版)に対応したニュース取得
    """
    tkr = yf.Ticker(symbol)
    news_list = tkr.news

    if not news_list:
        return "ニュースは見つかりませんでした。"

    news_summary = ""
    for i, item in enumerate(news_list[:3]):
        # content辞書の中からデータを取得
        content = item.get('content', {})
        title = content.get('title', 'タイトルなし')
        
        # provider辞書の中から配信元名を取得
        provider = content.get('provider', {})
        publisher = provider.get('displayName', '不明な配信元')
        
        news_summary += f"{i+1}. {title} ({publisher})\n"
    
    return news_summary