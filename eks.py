from kubernetes import client, config
import subprocess
import json

# Load base config
config.load_kube_config()

# Get a fresh token manually
token_output = subprocess.check_output(
    ["aws", "eks", "get-token", "--cluster-name", "cloud-native-cluster-v2", "--region", "eu-central-1", "--output", "json"],
    shell=True
)
token_data = json.loads(token_output)
bearer_token = token_data["status"]["token"]

# Create configuration and add token as default header
configuration = client.Configuration.get_default_copy()
configuration.api_key = {}
configuration.api_key_prefix = {}

# Create API client
api_client = client.ApiClient(configuration)

# Add Authorization header directly to every request
api_client.set_default_header("Authorization", f"Bearer {bearer_token}")

print("Authorization will be sent as:", f"Bearer {bearer_token[:50]}...")

# Define the deployment
deployment = client.V1Deployment(
    metadata=client.V1ObjectMeta(name="my-flask-app"),
    spec=client.V1DeploymentSpec(
        replicas=1,
        selector=client.V1LabelSelector(
            match_labels={"app": "my-flask-app"}
        ),
        template=client.V1PodTemplateSpec(
            metadata=client.V1ObjectMeta(
                labels={"app": "my-flask-app"}
            ),
            spec=client.V1PodSpec(
                containers=[
                    client.V1Container(
                        name="my-flask-container",
                        image="814466573842.dkr.ecr.eu-central-1.amazonaws.com/my-cloud-native-repo",
                        ports=[client.V1ContainerPort(container_port=5000)]
                    )
                ]
            )
        )
    )
)

# Create the deployment
api_instance = client.AppsV1Api(api_client)
api_instance.create_namespaced_deployment(
    namespace="default",
    body=deployment
)

print("Deployment created successfully!")

# Define the service
service = client.V1Service(
    metadata=client.V1ObjectMeta(name="my-flask-service"),
    spec=client.V1ServiceSpec(
        selector={"app": "my-flask-app"},
        ports=[client.V1ServicePort(port=5000)]
    )
)

# Create the service
api_instance = client.CoreV1Api(api_client)
api_instance.create_namespaced_service(
    namespace="default",
    body=service
)

print("Service created successfully!")