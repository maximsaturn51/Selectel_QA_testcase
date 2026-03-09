import pytest
import requests

"""
Этот автотест проверяет доступность основных страниц сайта. 
В нем специально добавлены заведомо неверные пути, чтобы показать, что автотест работает.
"""

@pytest.mark.parametrize(
    argnames="url_path",
    argvalues=["/", "/services", "/tariffs", "/about", "/contacts", "/blog", "/prices", "/solutions", "/courses"]
)

def test_page_availability(url_path):
    response = requests.get(f"https://selectel.ru{url_path}")
    assert response.status_code == 200
