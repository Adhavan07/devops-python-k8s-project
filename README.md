C4Container
title DevOps FastAPI Kubernetes Architecture

Person(dev, "Developer", "Pushes code to GitHub")

System_Boundary(github, "GitHub Platform") {
    Container(repo, "Source Repository", "Git", "FastAPI source code & Helm charts")
    Container(ci, "GitHub Actions", "CI Pipeline", "Builds & pushes Docker images")
}

System_Boundary(registry, "Container Registry") {
    Container(dockerhub, "DockerHub", "Docker Registry", "Stores versioned container images")
}

System_Boundary(k8s, "Kubernetes Cluster") {
    Container(helm, "Helm", "Package Manager", "Manages Kubernetes releases")

    Container(deploy, "FastAPI Deployment", "Kubernetes Deployment", "Manages pod replicas")

    Container(pods, "FastAPI Pods", "Docker Containers", "Runs FastAPI application")

    Container(service, "FastAPI Service", "ClusterIP", "Internal service abstraction")
}

Rel(dev, repo, "git push")
Rel(repo, ci, "Triggers CI pipeline")
Rel(ci, dockerhub, "Build & push Docker image")
Rel(dockerhub, pods, "Image pull")
Rel(helm, deploy, "Install / upgrade")
Rel(deploy, pods, "Creates replicas")
Rel(pods, service, "Exposed via")
