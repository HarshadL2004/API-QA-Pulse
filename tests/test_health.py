"""Smoke test del endpoint de salud (sin autenticación)."""
import allure


@allure.feature("Servicio")
@allure.story("Health check")
@allure.title("GET /health responde 200 y estado ok")
def test_health_ok(unauth_client):
    response = unauth_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@allure.feature("API documentation")
@allure.title("Swagger UI shows the project name and custom theme")
def test_docs_page_is_branded(unauth_client):
    response = unauth_client.get("/docs")
    assert response.status_code == 200
    assert "API QA Pulse - API Docs" in response.text
    assert 'class="docs-brand"' in response.text
    assert "/static/docs.css" in response.text

    stylesheet = unauth_client.get("/static/docs.css")
    assert stylesheet.status_code == 200
    assert "linear-gradient" in stylesheet.text
