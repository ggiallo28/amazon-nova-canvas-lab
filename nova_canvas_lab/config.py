from botocore.config import Config
import boto3


def get_bedrock_client(region_name="us-east-1"):
    """
    Creates a Bedrock Runtime client with long timeouts and retry logic.
    Nova Canvas can take several seconds for high-resolution tasks.
    """
    runtime_config = Config(
        read_timeout=300,
        connect_timeout=10,
        retries={"max_attempts": 3, "mode": "standard"},
    )

    return boto3.client(
        service_name="bedrock-runtime",
        region_name=region_name,
        config=runtime_config,
    )
