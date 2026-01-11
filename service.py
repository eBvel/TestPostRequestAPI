import requests
from data import GoogleMapEndPoints


class GoogleMapAPI:
    def __init__(self):
        self.__end_points = GoogleMapEndPoints()

    def create_location(self, body):
        print(f"\nPOST URL: {self.__end_points.url_of_create_location}")
        return requests.post(self.__end_points.url_of_create_location, body)

    def edit_location(self, body):
        print(f"\nPUT URL: {self.__end_points.url_of_edit_location}")
        return requests.put(self.__end_points.url_of_edit_location, body)

    def get_location(self, place_id):
        print(f"\nGET URL: {self.__end_points.url_of_get_location}")
        return requests.get(
            self.__end_points.url_of_get_location + f"&place_id={place_id}"
        )