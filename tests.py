from data import GoogleMapBody
from service import GoogleMapAPI


def compare_values(value_name, current_value, expected_value):
    print(f"\n{value_name}\n{current_value=}\n{expected_value=}")
    assert current_value == expected_value, f"Incorrect value {current_value}"
    print(f"PASSED: Value '{current_value}' is correct!")


def test_edit_location():
    print("START TEST: test edit location")
    # Создаем экземпляр класса для отправки запросов API.
    api = GoogleMapAPI()
    # Создаем экземпляр dataclass'а для формирования body (JSON).
    body = GoogleMapBody()

    # Отправляем запрос для создания локации и проверям статус код.
    post_response = api.create_location(str(body))
    print(post_response.json())
    compare_values("POST STATUS CODE", post_response.status_code, 200)
    place_id = post_response.json().get('place_id')

    # Отправляем запрос для изменения адреса и проверям статус код и MSG.
    put_response = api.edit_location(body.get_body_for_put_request(place_id))
    print(put_response.json())
    compare_values("PUT STATUS CODE", put_response.status_code, 200)
    compare_values(
        "PUT MSG",
        put_response.json().get('msg'),
        "Address successfully updated"
    )

    # Отправляем запрос для получения измененной локации
    # и проверяем статус код и новый адрес.
    get_response = api.get_location(place_id)
    print(get_response.json())
    compare_values("GET STATUS CODE", get_response.status_code, 200)
    compare_values(
        "CHECK NEW ADDRESS",
        get_response.json().get('address'),
        body.new_address)
    print("TEST PASSED!")