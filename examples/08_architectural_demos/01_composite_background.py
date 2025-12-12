import os
import json
import base64
from PIL import Image
from io import BytesIO

from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image, save_base64_image

client = NovaCanvasClient()

OUTPUT = "result.png"

def composite_product_with_generated_scene(
    product_path: str,
    prompt: str
):
    # Step 1 — remove background from real product
    print("🔧 Removing background...")
    rm_payload = {
        "taskType": "BACKGROUND_REMOVAL",
        "backgroundRemovalParams": {
            "image": encode_image(product_path)
        }
    }
    rm_result = client.invoke(rm_payload)
    product_b64 = rm_result["images"][0]

    # Step 2 — generate a new photorealistic background
    print("🎨 Generating new scene...")
    gen_payload = {
        "taskType": "TEXT_IMAGE",
        "textToImageParams": {
            "text": prompt
        },
        "imageGenerationConfig": {
            "numberOfImages": 1,
            "quality": "premium",
            "height": 1024,
            "width": 1024
        }
    }
    gen_result = client.invoke(gen_payload)
    background_b64 = gen_result["images"][0]

    # Step 3 — composite with Pillow
    print("🖼️ Compositing...")
    product_img = Image.open(BytesIO(base64.b64decode(product_b64)))
    background_img = Image.open(BytesIO(base64.b64decode(background_b64)))

    background_img.paste(product_img, (200, 200), product_img)  # center-ish
    background_img.save(OUTPUT)

    print(f"✅ Composite saved to {OUTPUT}")


if __name__ == "__main__":
    composite_product_with_generated_scene(
        product_path="input_product.png",
        prompt="Modern living room interior, soft light, Scandinavian design"
    )
