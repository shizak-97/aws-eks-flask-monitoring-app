import boto3

# Initialize the low-level ECR client
ecr_client = boto3.client('ecr')

# Define your repository name
repository_name = "my-cloud-native-repo"

# Send the request to AWS to create the repository
response = ecr_client.create_repository(repositoryName=repository_name)

# Extract the unique Repository URI from the AWS response metadata
repository_uri = response['repository']['repositoryUri']

# Print the URI to the terminal so you can use it for docker tagging/pushing
print(repository_uri)