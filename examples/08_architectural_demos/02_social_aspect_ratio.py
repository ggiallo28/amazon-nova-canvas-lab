import base64
from PIL import Image
from io import BytesIO

from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import encode_image, save_base64_image

client = NovaCanvasClient()

OUTPUT = "result.png"

def convert_square_to_story(image_path: str, theme_prompt: str):
    # Step 1 — load the base image
    with Image.open(image_path) as img:
        original_b64 = encode_image(image_path)

        # Build an empty mask for outpainting (top and bottom)
        new_h = int(img.height * 1.78)   # approx 9:16 from square
        mask = Image.new("L", (img.width, new_h), 255)
        mask.paste(0, (0, (new_h - img.height) // 2))  # cut out original area

        buffer = BytesIO()
        mask.save(buffer, format="PNG")
        mask_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")

    # Step 2 — call OUTPAINTING
    print("📱 Generating social aspect ratio (9:16)...")
    payload = {
        "taskType": "OUTPAINTING",
        "outPaintingParams": {
            "image": original_b64,
            "maskImage": mask_b64,
            "text": theme_prompt
        },
        "imageGenerationConfig": {
            "numberOfImages": 1,
            "quality": "premium",
            "height": new_h,
            "width": img.width
        }
    }

    result = client.invoke(payload)
    final_img = result["images"][0]
    save_base64_image(final_img, OUTPUT)

    print(f"✅ 9:16 image saved to {OUTPUT}")


if __name__ == "__main__":
    convert_square_to_story(
        image_path="input_square.png",
        theme_prompt="Extend the landscape in a cinematic style, photorealistic mountains"
    )
