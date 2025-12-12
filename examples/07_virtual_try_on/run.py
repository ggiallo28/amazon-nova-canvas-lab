import json
from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image

def main():
    client = NovaCanvasClient()

    payload = {
        "taskType": "VIRTUAL_TRY_ON",
        "virtualTryOnParams": {
            "sourceImage": encode_image("model.png"),
            "referenceImage": encode_image("garment.png"),
            "maskType": "GARMENT",
            "garmentBasedMask": {
                "garmentClass": "UPPER_BODY"
            }
        },
        "imageGenerationConfig": {
            "quality": "premium",
            "height": 1024,
            "width": 1024
        }
    }

    print("Invoking VIRTUAL_TRY_ON…")
    result = client.invoke(payload)

    client.save_image(result["images"][0], "output.png")
    print("Saved output.png")

if __name__ == "__main__":
    main()
