import boto3

def get_aws_identity():
    sts = boto3.client('sts')
    identity = sts.get_caller_identity()
    return f"Account ID: {identity['Account']}, User: {identity['Arn']}"

def list_s3_buckets():
    s3 = boto3.client('s3')
    response = s3.list_buckets()
    buckets = response.get('Buckets', [])
    if not buckets:
        return "You have no S3 buckets"
    names = [b['Name'] for b in buckets]
    return f"You have {len(buckets)} S3 bucket(s): {', '.join(names)}"

def list_ec2_instances():
    ec2 = boto3.client('ec2')
    response = ec2.describe_instances()
    instances = []
    for r in response['Reservations']:
        for i in r['Instances']:
            instances.append(f"{i['InstanceId']} - {i['State']['Name']}")
    if not instances:
        return "No EC2 instances found"
    return f"EC2 instances: {', '.join(instances)}"

def list_iam_users():
    iam = boto3.client('iam')
    response = iam.list_users()
    users = [u['UserName'] for u in response['Users']]
    if not users:
        return "No IAM users found"
    return f"IAM users: {', '.join(users)}"

def get_region():
    session = boto3.session.Session()
    return f"Your current AWS region is: {session.region_name}"

# Quick test
if __name__ == "__main__":
    print(get_aws_identity())
    print(get_region())
    print(list_s3_buckets())
    print(list_ec2_instances())