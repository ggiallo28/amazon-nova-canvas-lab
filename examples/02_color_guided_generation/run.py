import json
from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image

def main():
    client = NovaCanvasClient()

    payload = {
        "taskType": "COLOR_GUIDED_GENERATION",
        "colorGuidedGenerationParams": {
            "text": "Abstract geometric wallpaper for a corporate lobby",
            "colors": ["#FF5733", "#C70039", "#900C3F"],
            # "referenceImage": encode_image("reference.png")
        },
        "imageGenerationConfig": {
            "quality": "premium",
            "height": 1024,
            "width": 1024
        }
    }

    print("Invoking COLOR_GUIDED_GENERATION…")
    result = client.invoke(payload)

    client.save_image(result["images"][0], "output.png")
    print("Saved output.png")

if __name__ == "__main__":
    main()
