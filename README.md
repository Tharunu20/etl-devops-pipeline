# etl-devops-pipeline
Automated ETL pipeline with CI/CD, docker, terraform and monitoring
# ETL DevOps Pipeline

An automated ETL pipeline that extracts weather data from a public API,
transforms it with Python, and loads it into PostgreSQL. The project covers
the full DevOps lifecycle: containerization, CI/CD, infrastructure as code,
orchestration and monitoring.

## Status
Work in progress.

## Tech Stack
Python, PostgreSQL, Docker, GitHub Actions, Terraform, AWS, Kubernetes,
Prometheus, Grafana

## Roadmap
- [ ] ETL script with unit tests
## How to Run Locally
    docker compose up --build
- [ ] CI/CD with GitHub Actions
- [ ] Infrastructure with Terraform (EC2, S3)
- [ ] Kubernetes CronJob on Minikube
- [ ] Monitoring with Prometheus and Grafana