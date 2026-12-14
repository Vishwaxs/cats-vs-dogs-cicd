# Cats vs Dogs CI and deployment

The vote UI and service are adapted from Docker Samples' example-voting-app,
commit 63e9150ca17af4ed05880d4245e486481f73fcb4. The upstream license ships with
this repository. The local additions are release display, a health endpoint,
container tests, and the workflow.

Every push builds an image and runs the voting, health, and Redis-write tests.
On `main`, the workflow publishes the exact tested image to Docker Hub and
deploys it to the isolated `vote-ci` Deployment in the `cats-dogs-ci` namespace.
That deployment uses its own Redis service and does not modify the separate
`cats-dogs/vote` resources. The Windows self-hosted runner uses Docker Desktop
Kubernetes and verifies the deployed image and release health endpoint.
