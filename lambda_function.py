import json

def lambda_handler(event, context):
    print("From GITHUB CICD: ", event)
    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }