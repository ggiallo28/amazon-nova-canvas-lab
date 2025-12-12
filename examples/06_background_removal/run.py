import json
from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image

def main():
    client = NovaCanvasClient()

    payload = {
        "taskType": "BACKGROUND_REMOVAL",
        "backgroundRemovalParams": {
            "image": encode_image("input.png")
        }
    }

    print("Invoking BACKGROUND_REMOVAL…")
    result = client.invoke(payload)

    client.save_image(result["image"], "output.png")
    print("Saved output.png (transparent background)")

if __name__ == "__main__":
    main()
