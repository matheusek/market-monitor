import numpy as np
import pandas as pd

from src.collectors.price_collector import PriceCollector


def _build_mock_multi_ticker_frame(tickers: list[str]) -> pd.DataFrame:
    dates = pd.to_datetime(["2024-01-02", "2024-01-03"])
    dates.name = "Date"

    fields = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]
    columns = pd.MultiIndex.from_product([tickers, fields])

    values = np.arange(len(dates) * len(columns), dtype=float).reshape(len(dates), len(columns))
    return pd.DataFrame(values, index=dates, columns=columns)


def test_download_supports_multiple_tickers(monkeypatch):
    tickers = ["PETR4.SA", "VALE3.SA"]

    def fake_download(**kwargs):
        assert kwargs["tickers"] == tickers
        return _build_mock_multi_ticker_frame(tickers)

    monkeypatch.setattr("src.collectors.price_collector.yf.download", fake_download)

    collector = PriceCollector(data_dir="data")
    df = collector.download(tickers=tickers, start="2024-01-01", end="2024-01-10")

    assert set(df["ticker"].unique()) == set(tickers)
    assert len(df) == 4


def test_download_returns_expected_dataframe_format(monkeypatch):
    tickers = ["PETR4.SA", "VALE3.SA"]

    def fake_download(**kwargs):
        return _build_mock_multi_ticker_frame(tickers)

    monkeypatch.setattr("src.collectors.price_collector.yf.download", fake_download)

    collector = PriceCollector(data_dir="data")
    df = collector.download(tickers=tickers)

    expected_columns = [
        "date",
        "ticker",
        "open",
        "high",
        "low",
        "close",
        "adj_close",
        "volume",
    ]

    assert list(df.columns) == expected_columns
    assert pd.api.types.is_datetime64_any_dtype(df["date"])
    assert df["ticker"].isin(tickers).all()
