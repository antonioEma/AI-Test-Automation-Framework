# AI Test Automation Framework

A small AI-generated learning project exploring Python, pytest, Selenium, Playwright, REST API testing and local LLM-assisted failure analysis. It is not production software or evidence of professional experience with these tools.

## Run locally
Requires Python 3.11+, Chrome (for Selenium), and internet access for dependency/browser installation.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

On Windows activate with `.venv\Scripts\activate`. Selenium Manager resolves the Chrome driver. The test fixture starts a local server on a free port; no external test site is needed.

Run only API and mocked AI tests: `python -m pytest tests/test_api.py tests/test_ai.py`.

## Postman
Run `python demo_app/app.py`, import `postman/collection.json`, and run the collection against localhost:8000.

## Optional AI analysis
Install Ollama, run `ollama pull qwen2.5-coder:7b`, and start its service. Run `AI_ANALYSIS=1 python -m pytest`. Only failed test calls trigger analysis; the suggestion never changes the verdict. Use only synthetic data: failure reports can contain sensitive information. The AI unit tests mock HTTP, not actual inference.

## CI and Docker
GitHub Actions runs the suite and uploads JUnit XML. The runner needs Chrome for Selenium. `docker build -t ai-tests .` and `docker run --rm ai-tests` run API, mocked AI and Playwright tests only; Selenium is intentionally excluded from the container.

## Limitations
The demo uses fixed credentials, a fake cookie and non-persistent API responses; never deploy it publicly. The locator fallback is a simple experiment, not autonomous self-healing. No TensorFlow, PyTorch or Azure OpenAI integration. AI output is advisory and may be wrong.

## Learning backlog
- Verify browser tests and CI on the target machine.
- Add a negative session test and a dedicated locator fallback test.
- Review AI output against actual failures before extending the framework.
