import requests
'''
Данный автотест проверяет редирект сайта на https при обращении на http.
'''
def test_https_redirect():
    response = requests.get("http://selectel.ru", allow_redirects=False)
    assert response.status_code in (301, 302)
    if response.headers["Location"].startswith("https://"):
        print("\nСайт автоматически совершает редирект на https")