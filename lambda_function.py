import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    instances = ec2.describe_instances()

    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:

            instance_id = instance['InstanceId']
            state = instance['State']['Name']

            print(
                "Instance:",
                instance_id,
                "Status:",
                state
            )

            if state == "running":

                print(
                "Stopping instance:",
                instance_id
                )

                ec2.stop_instances(
                    InstanceIds=[instance_id]
                )

    return {
        "statusCode":200,
        "body":"Cost optimization completed"
    }