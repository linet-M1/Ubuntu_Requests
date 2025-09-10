import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        # Generate a unique filename using hash of URL
        filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"
    return filename

def download_image(url, directory="Fetched_Images"):
    """Download an image from a URL and save it in the specified directory"""
    try:
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)

        # Fetch the image
        headers = {"User-Agent": "Ubuntu-Image-Fetcher/1.0"}  # Respectful HTTP header
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check if the response is actually an image
        if 'image' not in response.headers.get('Content-Type', ''):
            print(f"✗ The URL does not point to an image: {url}")
            return

        # Extract filename and prepare file path
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"✓ Image already exists: {filename}")
            return

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls_input = input("Please enter image URL(s), separated by commas: ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    for url in urls:
        download_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
