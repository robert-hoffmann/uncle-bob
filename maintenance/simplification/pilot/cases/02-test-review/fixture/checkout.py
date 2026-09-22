from decimal import ROUND_DOWN, Decimal


def calculate_total(unit_price: Decimal, quantity: int) -> Decimal:
    return (unit_price * quantity).quantize(Decimal("0.01"), rounding=ROUND_DOWN)


def checkout(unit_price: Decimal, quantity: int) -> dict[str, str]:
    return {"total": str(calculate_total(unit_price, quantity))}


def send_receipt(provider, recipient: str, receipt_id: str) -> None:
    provider.send(recipient, f"Receipt {receipt_id}")
