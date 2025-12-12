import base64


def encode_image(path: str) -> str:
    """
    Load a local image file and convert it into a Base64-encoded string.
    Useful for Nova Canvas tasks that require input images.
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def decode_to_file(base64_string: str, output_path: str) -> None:
    """
    Convert a Base64 string into a PNG/JPG file.
    """
    with open(output_path, "wb") as f:
        f.write(base64.b64decode(base64_string))
