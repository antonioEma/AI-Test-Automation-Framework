from unittest.mock import patch, Mock
import requests
from ai.failure_analyzer import analyze

def test_ai_response():
    with patch('ai.failure_analyzer.requests.post') as post:
        post.return_value = Mock()
        post.return_value.json.return_value = {'response': 'Check locator'}
        assert analyze('Element missing') == 'Check locator'
        assert post.call_args.kwargs['json']['stream'] is False

def test_ai_unavailable():
    with patch('ai.failure_analyzer.requests.post', side_effect=requests.Timeout):
        assert 'unavailable' in analyze('Failure')
