import pytest
from validator import valid_transfer

@pytest.mark.parametrize('amount,expected', [('9.99',False),('10',True),('10.01',True),('49999.99',True),('50000',True),('50000.01',False),('0',False),('-1',False),('10.001',False),('2500.50',True)])
def test_transfer_limits(amount, expected):
    assert valid_transfer(amount) == expected

def test_daily_limit():
    assert not valid_transfer('10001', daily='90000')
    assert valid_transfer('10000', daily='90000')

def test_balance():
    assert not valid_transfer('2500', balance='1000')
