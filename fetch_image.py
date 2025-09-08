import os
import requests
from urllib.parse import urlparse
import uuid

def main():
    # Step 1: Prompt for URL
    url = input("Enter an image URL: ").strip()

    # Step 2: Create directory
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Step 3: Download image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Step 4: check for HTTP errors

        # Step 5: Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no valid filename, generate one
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(folder, filename)

        # Step 6: Save image in binary mode
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully saved to: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Error fetching the image: {e}")

if __name__ == "__main__":
    main()