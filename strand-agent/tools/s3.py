import boto3
from strands import tool

@tool
def list_s3_objects(bucket_name: str) -> str:
    """
    Lists the objects in a specified S3 bucket.

    Args:
        bucket_name (str): The name of the S3 bucket.

    Returns:
        str: A formatted string listing the object keys, or an error message.
    """
    try:
        # Ensure your AWS credentials are configured (e.g., via `aws configure`).
        s3_client = boto3.client('s3')
        response = s3_client.list_objects_v2(Bucket=bucket_name)
        
        if 'Contents' not in response:
            return f"Bucket '{bucket_name}' is empty or does not exist."
        
        object_keys = [obj['Key'] for obj in response['Contents']]
        return f"Objects in bucket '{bucket_name}':\n" + "\n".join(object_keys)

    except Exception as e:
        return f"An error occurred while listing S3 objects: {e}"
