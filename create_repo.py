import urllib.request, json, base64

api_key = "NOqVwmXYtB9UzgtqeWtf72ssbPzarYmrzZtQoQGZrtmAlK8RyOsCYWy1hcsgC6Ug0s_RCL4TgvbJkQt65EguQD2ySXmIs5BnyMs"
base = "https://gateway.maton.ai/github"

# Create repo
data = json.dumps({"name": "hello-maven", "description": "A simple Maven project", "private": False, "auto_init": False}).encode()
req = urllib.request.Request(f"{base}/user/repos", data=data, method="POST")
req.add_header("Authorization", f"Bearer {api_key}")
req.add_header("Content-Type", "application/json")
result = json.load(urllib.request.urlopen(req))
print(f"Repo created: {result['html_url']}")
