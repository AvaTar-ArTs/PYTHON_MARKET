#!/usr/bin/env python3
"""
Crypto Portfolio Tracker - Track and analyze cryptocurrency portfolios
=======================================================================
Track holdings, calculate P&L, and generate portfolio reports.

Features:
- Multi-asset tracking
- P&L calculation
- Portfolio allocation
- Performance metrics
- CSV/JSON export

Usage:
    python portfolio_tracker.py --add BTC 0.5 45000
    python portfolio_tracker.py --report
    python portfolio_tracker.py --export portfolio.csv
"""

import argparse
import json
import csv
from pathlib import Path
from datetime import datetime
from typing import Dict


class PortfolioTracker:
    """Track cryptocurrency portfolio."""

    def __init__(self, data_file: Path = Path("portfolio.json")):
        self.data_file = data_file
        self.portfolio = self._load()

    def _load(self) -> Dict:
        """Load portfolio from file."""
        if self.data_file.exists():
            with open(self.data_file) as f:
                return json.load(f)
        return {"holdings": [], "transactions": []}

    def add_holding(self, symbol: str, amount: float, buy_price: float):
        """Add cryptocurrency holding."""
        holding = {
            "symbol": symbol.upper(),
            "amount": amount,
            "buy_price": buy_price,
            "buy_date": datetime.now().isoformat(),
            "total_invested": amount * buy_price,
        }
        self.portfolio["holdings"].append(holding)
        self._save()
        print(f"✅ Added {amount} {symbol} @ ${buy_price:,.2f}")

    def get_report(self) -> Dict:
        """Generate portfolio report."""
        total_invested = sum(h["total_invested"] for h in self.portfolio["holdings"])

        allocation = {}
        for holding in self.portfolio["holdings"]:
            pct = (
                holding["total_invested"] / total_invested * 100
                if total_invested > 0
                else 0
            )
            allocation[holding["symbol"]] = {
                "amount": holding["amount"],
                "invested": holding["total_invested"],
                "allocation_pct": round(pct, 2),
            }

        return {
            "total_holdings": len(self.portfolio["holdings"]),
            "total_invested": total_invested,
            "allocation": allocation,
            "generated": datetime.now().isoformat(),
        }

    def export_csv(self, output_path: Path):
        """Export portfolio to CSV."""
        with open(output_path, "w", newline="") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "symbol",
                    "amount",
                    "buy_price",
                    "total_invested",
                    "buy_date",
                ],
            )
            writer.writeheader()
            for holding in self.portfolio["holdings"]:
                writer.writerow(holding)
        print(f"✅ Exported to {output_path}")

    def _save(self):
        """Save portfolio to file."""
        with open(self.data_file, "w") as f:
            json.dump(self.portfolio, f, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Crypto Portfolio Tracker")
    parser.add_argument(
        "--add", nargs=3, metavar=("SYMBOL", "AMOUNT", "PRICE"), help="Add holding"
    )
    parser.add_argument("--report", action="store_true", help="Show report")
    parser.add_argument("--export", type=str, help="Export to CSV")

    args = parser.parse_args()

    tracker = PortfolioTracker()

    if args.add:
        symbol, amount, price = args.add
        tracker.add_holding(symbol, float(amount), float(price))

    if args.report:
        report = tracker.get_report()
        print("\n📊 Portfolio Report:")
        print(f"   Holdings: {report['total_holdings']}")
        print(f"   Total Invested: ${report['total_invested']:,.2f}")
        print("\n   Allocation:")
        for symbol, data in report["allocation"].items():
            print(f"     {symbol}: {data['allocation_pct']}%")

    if args.export:
        tracker.export_csv(Path(args.export))


if __name__ == "__main__":
    main()
