import json
from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image

def main():
    client = NovaCanvasClient()

    payload = {
        "taskType": "INPAINTING",
        "inPaintingParams": {
            "image": encode_image("input.png"),
            "maskPrompt": "the sunglasses",
            "text": "replace with vintage aviator sunglasses, gold frame",
            "negativeText": "plastic, distorted"
        },
        "imageGenerationConfig": {
            "quality": "premium",
            "height": 1024,
            "width": 1024
        }
    }

    print("Invoking INPAINTING…")
    result = client.invoke(payload)

    client.save_image(result["images"][0], "output.png")
    print("Saved output.png")

if __name__ == "__main__":
    main()
