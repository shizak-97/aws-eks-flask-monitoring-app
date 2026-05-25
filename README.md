# Cloud-Native Flask Application Deployment on AWS EKS

A cloud-native project demonstrating how to programmatically deploy and scale a Flask microservice application on an Amazon EKS (Elastic Kubernetes Service) cluster using Python, boto3, and the Kubernetes API client.

## Features

* Automated Cluster Management: Programmatic interaction with AWS EKS using Python.
* Kubernetes Orchestration: Deployments and Services managed directly via API calls instead of static YAML files.
* Production-Ready Scaling: Dynamically expanded cluster nodes to handle resource constraints.

## Tech Stack & Infrastructure

* Cloud Provider: Amazon Web Services (AWS EKS, EC2, IAM)
* Orchestration: Kubernetes (kubectl, eksctl)
* Backend Framework: Flask (Python)
* SDKs Used: boto3 (AWS SDK for Python), kubernetes (Official Python Client)

## Architecture & Deployment Proof

### 1. Live Application View
Using a secure port-forwarding tunnel (kubectl port-forward), the application interface was successfully served and validated locally while communicating live with the cloud control plane.

![Application Interface](./screenshots/app-running.png)

### 2. Kubernetes Cluster Architecture
Running kubectl get all shows the final running state of the microservice architecture, including active Pod tracking, active Deployment management, and Replica Sets running seamlessly inside the AWS infrastructure.

![Kubernetes Status](./screenshots/kubernetes-status.png)

## Real-World Challenges & What I Learned

### Challenge 1: RBAC Identity Authentication (system:anonymous)
* **Problem:** The Python Kubernetes client kept returning `User "system:anonymous" cannot create resource`. Even though the local CLI was authenticated, the Python script wasn't attaching the identity headers to its API calls.
* **Solution:** Replaced passive configuration loading with a programmatic token generator (`aws eks get-token`). This fetched a live AWS token using boto3 and explicitly injected it into the API Authorization headers.

### Challenge 2: AWS IP Addressing Limits (Too many pods)
* **Problem:** On an AWS free-tier t3.micro instance, the AWS VPC CNI networking plugin restricts instances to a maximum of 4 concurrent pods. CoreDNS and system utilities exhausted this limit, causing the Flask application to get stuck in a Pending state.
* **Solution:** Diagnosed the block using `kubectl describe pod`. Fixed the constraint by dynamically expanding the EKS cluster's underlying Auto Scaling Group using `eksctl scale nodegroup` to safely bridge an additional worker node into the group.
