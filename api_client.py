import requests
import json

# API URL
url = "https://httpbin.org/get"

try:
    # Send API request with timeout
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Convert response into dictionary
    data = response.json()

    # Select only required fields
    result = {
        "url": data.get("url"),
        "origin": data.get("origin"),
        "method": data.get("headers", {}).get("Host")
    }

    # Save selected data into output.json
    with open("output.json", "w") as file:
        json.dump(result, file, indent=4)

    print("API request successful!")
    print("URL:", result["url"])
    print("Origin:", result["origin"])
    print("Output saved to output.json")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

except (ValueError, OSError) as error:
    print("Data processing or file error:", error)