import requests
'''
Данный автотест проверяет скорость ответа сервера.
'''
def test_response_time():
    response = requests.get("https://selectel.ru")
    assert response.elapsed.total_seconds() < 1.0
    if response.elapsed.total_seconds() < 1.0:
        print("\nСервер успевает за определенное время реагировать на запрос.")