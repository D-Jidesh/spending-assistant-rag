from typing import Optional

from langchain_core.tools import tool

import analysis
from banking_client import BankingClient

_client = BankingClient()

MAX_ROWS = 50


def _slim(txn):
    return {
        "id": txn["id"],
        "date": txn["transactionDate"][:10],
        "description": txn["description"],
        "amount": txn["amount"],
        "type": txn["type"],
        "category": txn["category"],
    }


@tool
def list_transactions(
    category: Optional[str] = None,
    txn_type: Optional[str] = None,
    year: Optional[int] = None,
    month: Optional[int] = None,
):
    """List the user's transactions, newest first. All filters are optional.

    category: one of SALARY, FOOD, TRANSPORT, SHOPPING, UTILITIES, ENTERTAINMENT, HEALTHCARE, OTHER
    txn_type: CREDIT (money in) or DEBIT (money out)
    year / month: e.g. year=2026, month=11
    Returns at most 50 rows.
    """
    txns = analysis.filter_transactions(
        _client.get_transactions(), category, txn_type, year, month
    )
    return [_slim(t) for t in txns[:MAX_ROWS]]


TOOLS = [list_transactions]