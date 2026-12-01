from decimal import Decimal

def valid_transfer(amount, balance='100000', daily='0'):
    a = Decimal(str(amount))
    return a.is_finite() and a == a.quantize(Decimal('0.01')) and Decimal('10') <= a <= Decimal('50000') and a <= Decimal(balance) and a + Decimal(daily) <= Decimal('100000')
