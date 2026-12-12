import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / 'test.db'))
    app.config['TESTING'] = True
    return app.test_client()

def test_index(client):
    assert client.get('/').status_code == 200

def test_health(client):
    assert client.get('/health').json == {'status': 'ok'}

def test_add(client):
    response = client.post('/tasks', data={'title': 'CI demo'}, follow_redirects=True)
    assert b'CI demo' in response.data

@pytest.mark.parametrize('title', ['', '   ', 'x'*201])
def test_invalid(client, title):
    assert client.post('/tasks', data={'title': title}).status_code == 400

def test_toggle(client):
    client.post('/tasks', data={'title': 'CI demo'})
    assert b'class="done">CI demo' in client.post('/tasks/1/toggle', follow_redirects=True).data
    assert b'class="done">CI demo' not in client.post('/tasks/1/toggle', follow_redirects=True).data

def test_delete(client):
    client.post('/tasks', data={'title': 'CI demo'})
    assert b'CI demo' not in client.post('/tasks/1/delete', follow_redirects=True).data

def test_missing(client):
    assert client.post('/tasks/999/toggle').status_code == 404
    assert client.post('/tasks/999/delete').status_code == 404
