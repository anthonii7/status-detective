import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

DESCRIPTIONS = {
    200: "Request succeeded - resource returned",
    201: "Created - new resource was made",
    204: "Succeeded - nothing to send back",
    400: "Bad request - check the data you sent",
    401: "Unauthorized - missing or bad login token",
    403: "Forbidden - you don't have permission",
    404: "Not found - wrong URI or the resource doesn't exist",
    500: "Server error - something broke on the server",
    503: "Service unavailable - server is down, try later",
}


def get_category(code):
    if 200 <= code < 300:
        return "Success"
    if 300 <= code < 400:
        return "Redirect"
    if 400 <= code < 500:
        return "Client Error"
    if code >= 500:
        return "Server Error"
    return "Informational"


def status_report(method, url, data=None):
    """Make a request with any method and URL and return a formatted report."""
    response = requests.request(method, url, json=data, timeout=10)
    code = response.status_code
    description = DESCRIPTIONS.get(code, "See the response body for details")
    path = url.replace(BASE_URL, "")
    return f"{method} {path}\n  Status: {code} ({get_category(code)})\n  Description: {description}"


tests = [
    ("GET", f"{BASE_URL}/posts/1", None),
    ("GET", f"{BASE_URL}/posts/99999", None),
    ("POST", f"{BASE_URL}/posts", {"title": "Status codes", "body": "Testing a POST", "userId": 1}),
    ("DELETE", f"{BASE_URL}/posts/1", None),
    ("GET", f"{BASE_URL}/invalidendpoint", None),
    ("GET", f"{BASE_URL}/users/1/todos", None),
]

for method, url, data in tests:
    print(status_report(method, url, data))
    print()
