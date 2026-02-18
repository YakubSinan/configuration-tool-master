import requests
import json

# IMPORTANT: The new URL as per README requirements
url = "http://localhost:5003/message"

print("--- STARTING TEST ---")

# We only send the natural language input.
payload = {
    "input": "set memory for tournament service to 2Gi"
}

print(f"Sending input to Bot: '{payload['input']}'")

try:
    # Send the POST request
    response = requests.post(url, json=payload)
    
    print(f"Status Code: {response.status_code}")
    
    # Check if successful (200 OK)
    if response.status_code == 200:
        print("\n SUCCESS! Bot response:")
        # Pretty print the JSON response
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"\n ERROR ({response.status_code}). Bot message:")
        print(response.text)

except Exception as e:
    print(f"\nConnection Error: {e}")