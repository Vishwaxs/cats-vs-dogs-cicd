# Cats vs Dogs CI and deployment

The vote UI and service are adapted from Docker Samples' example-voting-app,
commit 63e9150ca17af4ed05880d4245e486481f73fcb4. The upstream license ships with
this repository. The local additions are release display, a health endpoint,
container tests, and the workflow.

The workflow builds and tests each push. A push to main publishes the tested
image to Docker Hub and deploys its version to the existing vote Deployment in
the cats-dogs namespace. The Windows runner uses Docker Desktop Kubernetes.
The deployment checks the exact release through the application's health
endpoint.
