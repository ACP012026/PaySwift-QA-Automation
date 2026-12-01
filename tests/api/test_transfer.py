import requests
import pytest

@pytest.fixture(scope='module')
def transfer():
    payload = dict(senderId='USR_9981', receiverId='USR_4420', amount=2500.50, currency='INR', idempotencyKey='txn-uuid-12345')
    return payload, requests.post('https://jsonplaceholder.typicode.com/posts', json=payload, timeout=15)

def test_status(transfer):
    assert transfer[1].status_code == 201

def test_latency(transfer):
    assert transfer[1].elapsed.total_seconds() < 1

def test_content_type(transfer):
    assert 'application/json' in transfer[1].headers['Content-Type']

def test_payload(transfer):
    payload, response = transfer
    body = response.json()
    assert all(body[k] == v for k,v in payload.items())
    assert type(body['id']) is int
