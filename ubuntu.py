import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    # Prompt the user for the image URL
    url = input("https://unsplash.com/photos/white-and-blue-cloudy-sky-f5_lfi2S-d4: ").strip()
    
    # Directory to save images
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)  # Create directory if it doesn't exist

    try:
        # Validate and extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename:  # In case the URL doesn’t have a filename
            filename = "downloaded_image.jpg"
        
        save_path = save_dir / filename

        # Download the image
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise error for HTTP issues

        # Save the image
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {save_path}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please include 'http://' or 'https://'.")
    except requests.exceptions.Timeout:
        print("⚠️ Connection timed out. Try again later.")
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Failed to fetch image: {e}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
