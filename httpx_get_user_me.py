import httpx

json_data = {
  "email": "user1@example.com",
  "password": "string123"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=json_data)
login_response_data = login_response.json()

print("Login response:", login_response_data)
print("Status Code:", login_response.status_code)

auth_header = {"Authorization": f"Bearer {login_response_data['token']['accessToken']}"}

get_auth_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=auth_header)
get_auth_response_data = login_response.json()

print("Get user response:", get_auth_response_data)
print("Get user status code:", get_auth_response.status_code)
