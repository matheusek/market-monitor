from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd
import yfinance as yf


class PriceCollector:
    """Collect OHLCV market data for one or more tickers using Yahoo Finance."""

    def __init__(self, data_dir: str | Path = "data") -> None:
        self.data_dir = Path(data_dir)

    def download(
        self,
        tickers: str | Iterable[str],
        start: str | None = None,
        end: str | None = None,
        interval: str = "1d",
        save_parquet: bool = False,
        progress: bool = False,
    ) -> pd.DataFrame:
        """Download OHLCV data and return it in long format.

        Returned columns:
        `date`, `ticker`, `open`, `high`, `low`, `close`, `adj_close`, `volume`.
        """
        ticker_list = self._normalize_tickers(tickers)

        raw = yf.download(
            tickers=ticker_list,
            start=start,
            end=end,
            interval=interval,
            group_by="ticker",
            auto_adjust=False,
            progress=progress,
            threads=True,
        )

        if raw.empty:
            raise ValueError("No data returned from yfinance for the provided parameters.")

        frame = self._to_long_dataframe(raw, ticker_list)

        if save_parquet:
            self._save_parquet(frame)

        return frame

    def _to_long_dataframe(self, raw: pd.DataFrame, ticker_list: list[str]) -> pd.DataFrame:
        frames: list[pd.DataFrame] = []

        if isinstance(raw.columns, pd.MultiIndex):
            for ticker in ticker_list:
                if ticker not in raw.columns.get_level_values(0):
                    continue
                ticker_frame = raw[ticker].copy()
                ticker_frame["ticker"] = ticker
                frames.append(ticker_frame)
        else:
            ticker_frame = raw.copy()
            ticker_frame["ticker"] = ticker_list[0]
            frames.append(ticker_frame)

        if not frames:
            raise ValueError("No ticker data found in yfinance response.")

        df = pd.concat(frames)
        df = df.reset_index()

        rename_map = {
            "Date": "date",
            "Datetime": "date",
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Adj Close": "adj_close",
            "Volume": "volume",
        }
        df = df.rename(columns=rename_map)

        expected_order = [
            "date",
            "ticker",
            "open",
            "high",
            "low",
            "close",
            "adj_close",
            "volume",
        ]

        available_order = [col for col in expected_order if col in df.columns]
        df = df[available_order]
        df = df.sort_values(by=["ticker", "date"]).reset_index(drop=True)

        return df

    def _save_parquet(self, df: pd.DataFrame) -> None:
        out_dir = self.data_dir / "prices"
        out_dir.mkdir(parents=True, exist_ok=True)

        for ticker, ticker_frame in df.groupby("ticker", sort=False):
            safe_ticker = ticker.replace("/", "-")
            output_file = out_dir / f"{safe_ticker}.parquet"
            ticker_frame.to_parquet(output_file, index=False)

    @staticmethod
    def _normalize_tickers(tickers: str | Iterable[str]) -> list[str]:
        if isinstance(tickers, str):
            tickers = [tickers]

        normalized = [ticker.strip().upper() for ticker in tickers if ticker and ticker.strip()]
        if not normalized:
            raise ValueError("At least one ticker must be provided.")
        return normalized
