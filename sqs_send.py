import boto3
def lambda_handler(event, context):
    sqs = boto3.client("sqs")
    sqs.send_message(QueueUrl="https://sqs.us-east-1.amazonaws.com/123/my-queue", MessageBody="Hello")
    return {"status": "sent"}
