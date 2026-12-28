import requests
import pytest
pytestmark = pytest.mark.api

def test_get(base_url):
    response = requests.get(base_url + '/api/items/1', timeout=5)
    assert response.status_code == 200
    assert response.json() == {'id': 1, 'name': 'Notebook'}

def test_create(base_url):
    response = requests.post(base_url + '/api/items', json={'name': 'Pen'}, timeout=5)
    assert response.status_code == 201
    assert response.json()['name'] == 'Pen'

def test_invalid(base_url):
    response = requests.post(base_url + '/api/items', json={}, timeout=5)
    assert response.status_code == 400
    assert response.json()['error'] == 'Name required'

def test_missing(base_url):
    response = requests.get(base_url + '/api/items/999', timeout=5)
    assert response.status_code == 404
