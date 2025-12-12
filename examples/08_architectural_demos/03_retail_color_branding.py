from nova_canvas_lab.client import NovaCanvasClient
from nova_canvas_lab.utils import save_base64_image

client = NovaCanvasClient()
OUTPUT = "result.png"

def generate_brand_compliant_scene(prompt: str, hex_palette: list[str]):
    print("🎨 Generating brand-aligned visuals with COLOR_GUIDED_GENERATION...")

    payload = {
        "taskType": "COLOR_GUIDED_GENERATION",
        "colorGuidedGenerationParams": {
            "text": prompt,
            "colors": hex_palette
        },
        "imageGenerationConfig": {
            "numberOfImages": 1,
            "quality": "premium",
            "height": 1024,
            "width": 1024
        }
    }

    result = client.invoke(payload)
    img_b64 = result["images"][0]
    save_base64_image(img_b64, OUTPUT)

    print(f"✅ Brand-compliant image saved to {OUTPUT}")


if __name__ == "__main__":
    generate_brand_compliant_scene(
        prompt="Product lifestyle scene, minimal, clean, modern advertising photography",
        hex_palette=["#FF5733", "#C70039", "#900C3F"]
    )
