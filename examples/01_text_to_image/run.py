import json
from nova_canvas_lab.client import NovaCanvasClient

def main():
    client = NovaCanvasClient()

    payload = {
        "taskType": "TEXT_IMAGE",
        "textToImageParams": {
            "text": "Futuristic glass house in a dense forest, hyperrealistic, 8k",
            "negativeText": "distorted faces, artifacts, low detail"
        },
        "imageGenerationConfig": {
            "numberOfImages": 1,
            "quality": "premium",
            "height": 1024,
            "width": 1024,
            "cfgScale": 8.0,
            "seed": 42
        }
    }

    print("Invoking TEXT_IMAGE…")
    result = client.invoke(payload)

    client.save_image(result["images"][0], "output.png")
    print("Saved output.png")

if __name__ == "__main__":
    main()
