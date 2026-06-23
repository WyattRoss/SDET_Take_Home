import http.client
import pytest
import json

class TestJSONPlaceholderAPI:
    # Needs to be run before each test
    @pytest.fixture(autouse=True)
    def setup(self):
        self.host = "jsonplaceholder.typicode.com"
        self.connection = http.client.HTTPSConnection(self.host, 443)

    def test_fetch_user_successfully(self):
        self.connection.request("GET", "/users/1")
        response = self.connection.getresponse()
        response_data = json.loads(response.read())

        assert response.status == 200
        assert response_data["id"] is not None
        assert response_data["name"] is not None
        assert response_data["email"] is not None


    """
    Note: the last step of this test will attempt to verify the creation of a post. JSONPlaceholder doesn't actually do that, so this test will fail. That is expected behavior.
    """
    def test_create_new_post(self):
        payload = json.dumps({
            "title": "foo",
            "body": "bar",
            "userID": 1,
            })
        self.connection.request("POST", "/posts", body=payload)

        post_response = self.connection.getresponse()
        post_response_data = json.loads(post_response.read())

        assert post_response.status == 201
        assert post_response_data["id"] is not None

        self.connection.request("GET", f"/posts/{post_response_data["id"]}")
        response = self.connection.getresponse()
        response_data = json.loads(response.read())

        assert response.status == 200 # Will fail here on a 404 error
        assert response_data["title"] == "foo"
        assert response_data["body"] == "bar"
        assert response_data["id"] == post_response_data["id"]

    def test_handle_nonexistent_user(self):
        self.connection.request("GET", "/users/999")
        response = self.connection.getresponse()
        response_data = json.loads(response.read())

        assert response.status == 404
        assert response_data == {}
