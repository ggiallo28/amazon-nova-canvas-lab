# 🚀 Nova Canvas Lab

*A complete hands-on laboratory for testing Amazon Nova Canvas with Amazon Bedrock.*

Nova Canvas Lab is a curated collection of runnable examples, utilities, and architectural demos showcasing the full capabilities of **Amazon Nova Canvas**, including:

* Text-to-image generation
* Color-guided generation
* Image variation
* Inpainting & outpainting
* Background removal
* Virtual Try-On (VTO)
* Composite workflows
* Retail/branding automation
* Aspect ratio transformation for social content

The repository is designed as a **technical companion** to the article:
**“Architecting Visual Reality: A Technical Deep Dive into Amazon Nova Canvas”**,
providing real, executable code to validate every concept.

---

# 📦 Installation

The repo uses **uv** as package manager and execution environment.

```bash
uv sync
```

This installs:

* boto3 + botocore
* pillow
* pydantic
* rich (for logging/output)
* python-dotenv (optional API key management)

Set your AWS credentials normally (env vars, shared config, SSO, etc.) and ensure that:

* You have access to **amazon.nova-canvas-v1:0** inside the Bedrock console.

---

# ▶️ Running Examples

Each example is isolated in its own folder:

```bash
uv run examples/01_text_to_image/run.py
```

Images will be saved as:

```
examples/<example-name>/output.png
```

or:

```
output.png
```

---

# 📁 Repository Structure

```
nova-canvas-lab/
│
├── nova_canvas_lab/
│   ├── client.py               # Shared Nova Canvas Python client
│   ├── config.py               # Retry settings, region, timeouts
│   └── utils.py                # Encoding/decoding helpers
│
├── examples/
│   ├── 01_text_to_image/
│   ├── 02_color_guided_generation/
│   ├── 03_image_variation/
│   ├── 04_inpainting/
│   ├── 05_outpainting/
│   ├── 06_background_removal/
│   ├── 07_virtual_try_on/
│   └── 08_architectural_demos/
│       ├── 01_composite_background.py
│       ├── 02_social_aspect_ratio.py
│       └── 03_retail_color_branding.py
│
├── scripts/
│   ├── benchmark_costs.py      # Cost estimation tool
│   ├── encode_image.py         # Convert local image → Base64
│   └── decode_image.py         # Convert Base64 → PNG
│
├── pyproject.toml
└── README.md
```

---

# 🌌 Architecture Overview (ASCII)

```
                    +----------------------+
                    |  nova_canvas_lab/    |
                    |----------------------|
                    |  client.py           | <-- Handles Bedrock invoke logic
                    |  config.py           |
                    |  utils.py            |
                    +----------+-----------+
                               |
                               v
                     +-------------------+
                     |      Examples     |
                     |-------------------|
                     | 01: text-image    |
                     | 02: color-guided  |
                     | 03: variation     |
                     | 04: inpainting    |
                     | 05: outpainting   |
                     | 06: bkg removal   |
                     | 07: VTO           |
                     +---------+---------+
                               |
                               v
                     +-------------------+
                     | Architectural     |
                     |    Demos          |
                     |-------------------|
                     | composite scenes  |
                     | retail branding   |
                     | aspect ratio fix  |
                     +-------------------+
```

---

# 🧪 Examples Deep Dive

Each example focuses on exactly **one** Nova Canvas `taskType`.
All payloads follow the same structure:

```jsonc
{
  "taskType": "TEXT_IMAGE" | "IMAGE_VARIATION" | ...,
  "textToImageParams": { ... },
  "imageGenerationConfig": { ... }
}
```

Below is a detailed description of each example folder.

---

## **01 — Text-to-Image Generation**

*Task: `TEXT_IMAGE`*

Generates a brand-new image from a natural language description.

Highlights:

* Supports premium quality mode
* Uses `cfgScale` to control prompt adherence
* Optional structural guidance via `conditionImage`

Example run:

```bash
uv run examples/01_text_to_image/run.py
```

---

## **02 — Color-Guided Generation**

*Task: `COLOR_GUIDED_GENERATION`*

Biases the diffusion process toward specific **HEX colors**.

Perfect for:

* Brand-compliant assets
* UI mockups
* Marketing creatives

Example:

```bash
uv run examples/02_color_guided_generation/run.py
```

---

## **03 — Image Variation**

*Task: `IMAGE_VARIATION`*

Creates stylistic or structural variations from an input image.

You control how much the original is preserved using:

* `similarityStrength = 0.2 → radical change`
* `similarityStrength = 0.8 → subtle refinement`

Example:

```bash
uv run examples/03_image_variation/run.py
```

---

## **04 — Inpainting**

*Task: `INPAINTING`*

Edits *only specific regions* of an image.

Supports:

* Manual masks
* Automatic segmentation using `maskPrompt`

Example:

```bash
uv run examples/04_inpainting/run.py
```

---

## **05 — Outpainting**

*Task: `OUTPAINTING`*

Extends an image beyond its boundaries.

Used for:

* Converting 1:1 → 9:16
* Reframing product photos
* Extending scenery

Example:

```bash
uv run examples/05_outpainting/run.py
```

---

## **06 — Background Removal**

*Task: `BACKGROUND_REMOVAL`*

Extracts the foreground subject and returns a PNG with transparency.

Example:

```bash
uv run examples/06_background_removal/run.py
```

---

## **07 — Virtual Try-On (VTO)**

*Task: `VIRTUAL_TRY_ON`*

Places garments onto a model while respecting fabric physics.

Used in:

* Fashion retail
* E-commerce personalization
* Virtual changing rooms

Example:

```bash
uv run examples/07_virtual_try_on/run.py
```

---

# 🎨 Architectural Demo Scenarios

These scripts combine multiple Nova Canvas operations into real-world workflows.

---

## **08.01 — Composite Background Generation**

Demo pipeline:

1. Remove background from product photo
2. Generate a new themed background (TEXT_IMAGE)
3. Composite with Python Pillow

Run:

```bash
uv run examples/08_architectural_demos/01_composite_background.py
```

---

## **08.02 — Social Media Aspect Ratio Fix**

Converts any image into platform-specific aspect ratios:

* 1:1 → 4:5
* 3:2 → 9:16
* Uses Outpainting for natural extension

Run:

```bash
uv run examples/08_architectural_demos/02_social_aspect_ratio.py
```

---

## **08.03 — Retail Branding Color Compliance**

Pipeline:

1. Generate visual using TEXT_IMAGE
2. Regenerate using COLOR_GUIDED_GENERATION constrained by brand HEX palette

Run:

```bash
uv run examples/08_architectural_demos/03_retail_color_branding.py
```

---

# 🛠 Utilities

## Base64 Tools

Encode local images:

```bash
uv run scripts/encode_image.py ./input.png
```

Decode Base64 result:

```bash
uv run scripts/decode_image.py base64.txt
```

---

# 📊 Cost Benchmark

Estimate cost for batches of generation:

```bash
uv run scripts/benchmark_costs.py
```

---

# 🤝 Contributing

PRs are welcome!
Examples of helpful contributions:

* New architectural demos
* Notebooks comparing Titan vs Nova
* Performance benchmarks
* Color-guided brand workflows

---

# 📄 License

Apache 2.0
