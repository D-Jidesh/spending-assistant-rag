def _year_month(txn):
    d = txn["transactionDate"]
    return int(d[0:4]), int(d[5:7])

def filter_transactions(txns, category=None, txn_type=None, year=None, month=None):
    result = []
    for t in txns:
        if category and t["category"].upper() != category.upper():
            continue
        if txn_type and t["type"].upper() != txn_type.upper():
            continue
        y, m = _year_month(t)
        if year and y != year:
            continue
        if month and m != month:
            continue
        result.append(t)
    return result