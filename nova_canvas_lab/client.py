import json
import base64
import boto3
from botocore.exceptions import ClientError
from .config import get_bedrock_client


class NovaCanvasClient:
    """
    A reusable wrapper around Amazon Nova Canvas via Amazon Bedrock.
    Handles model invocation, error inspection, and response parsing.
    """

    def __init__(self, region_name="us-east-1"):
        self.client = get_bedrock_client(region_name)
        self.model_id = "amazon.nova-canvas-v1:0"

    def invoke(self, payload: dict) -> dict:
        """Invoke the Nova Canvas model with a structured JSON payload."""
        try:
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(payload),
                contentType="application/json",
                accept="application/json",
            )
            body = json.loads(response["body"].read())

            if "error" in body and body["error"]:
                raise RuntimeError(f"Model returned an error: {body['error']}")

            return body

        except ClientError as exc:
            raise RuntimeError(f"AWS Bedrock ClientError: {exc}") from exc

    @staticmethod
    def save_image(base64_image: str, output_path: str) -> None:
        """Write a Base64 image string to a file."""
        with open(output_path, "wb") as f:
            f.write(base64.b64decode(base64_image))
