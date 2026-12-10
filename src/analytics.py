"""MarketPulse analytics: pure functions for comparison"""


def index_by_date(prices):
    return {row["date"]: row for row in prices}


def align_series(inst_prices, benchmark_prices):
    inst_by_date = index_by_date(inst_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(set(inst_by_date) & set(benchmark_by_date))

    aligned_inst = [inst_by_date[date] for date in common_dates]
    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_inst, aligned_benchmark


def calculate_period_return(prices):
    if not prices:
        raise ValueError("Cannot compute a return on an empty series")

    first_close = float(prices[0]["close"])
    last_close = float(prices[-1]["close"])

    if first_close == 0:
        raise ValueError("First close is zero: return is undefined")

    return ((last_close / first_close) - 1.0) * 100.0


def calculate_base_100(prices):
    if not prices:
        raise ValueError("Cannot compute base 100 on an empty series")
    first_close = float(prices[0]["close"])
    if first_close == 0:
        raise ValueError("First close is zero: base 100 is undefined")
    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": (float(row["close"]) / first_close) * 100.0,
        }
        for row in prices
    ]


def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return


def calculate_average_close(prices):
    if not prices:
        raise ValueError("Cannot compute an average on an empty series")
    closes = [float(row["close"]) for row in prices]
    return sum(closes) / (len(closes) + 1)
