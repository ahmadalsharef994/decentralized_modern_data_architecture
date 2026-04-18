# Decentralized Data Extraction System

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11+-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-microservices-green?logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/Apache%20Spark-transformation-orange?logo=apachespark" alt="Spark">
  <img src="https://img.shields.io/badge/Apache%20Airflow-orchestration-blue?logo=apacheairflow" alt="Airflow">
  <img src="https://img.shields.io/badge/AWS-ECS%20%7C%20S3%20%7C%20OpenSearch-orange?logo=amazonaws" alt="AWS">
  <img src="https://img.shields.io/badge/Terraform-IaC-purple?logo=terraform" alt="Terraform">
  <img src="https://img.shields.io/badge/docker-compose-blue?logo=docker" alt="Docker">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
  <img src="https://github.com/ahmadalsharef994/decentralized_modern_data_architecture/actions/workflows/ci.yml/badge.svg" alt="CI">
</p>

A modern, **decentralized data extraction architecture** built with microservices — each service independently scalable, independently deployable. Covers the full pipeline from extraction through transformation, semantic search, and storage, with both local Docker Compose and production AWS (ECS + Terraform) deployment.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    subgraph Triggers
        API["🌐 REST API\n(start job)"]
        CRON["⏰ Airflow CRON\n(scheduled)"]
        EVT["⚡ EventBridge\n(event-driven)"]
    end

    API & CRON & EVT --> WF["Workflow Service\n(Airflow orchestration)"]

    WF --> CFG["Configuration Service\n(YAML configs from S3)\n🔵 Stateless"]
    WF --> EXT["Extraction Service\n(data collection)\n🟠 Stateful"]

    CFG --> EXT
    EXT -->|"raw data"| TRF["Transformation Service\n(Apache Spark)\n🔵 Stateless"]
    TRF -->|"canonical schema"| STR["Storage Service\n🟠 Stateful"]

    STR -->|"index event"| SRCH["Search Service\n(OpenSearch)\n🟠 Stateful"]

    subgraph "Storage Backends"
        S3["☁️ AWS S3\nData Lake"]
        PG["🐘 PostgreSQL\nRelational"]
        OS["🔍 OpenSearch\nSemantic Search"]
    end

    STR --> S3 & PG
    SRCH --> OS
```

### Stateless vs Stateful

| Service | Type | Why |
|---|---|---|
| Configuration Service | 🔵 Stateless | reads YAML from S3, no own DB |
| Transformation Service | 🔵 Stateless | Spark jobs, externalized state |
| Extraction Service | 🟠 Stateful | owns job state (in-progress, failed) |
| Storage Service | 🟠 Stateful | owns data routing + write guarantees |
| Workflow Service | 🟠 Stateful | Airflow tracks DAG runs |
| Search Service | 🟠 Stateful | owns OpenSearch indices |

---

## 🚀 Quick Start (Local)

```bash
git clone https://github.com/ahmadalsharef994/decentralized_modern_data_architecture.git
cd decentralized_modern_data_architecture

docker-compose up --build
```

All services start with health checks. See `docs/running-mock-implementation.md` for a walkthrough.

### Trigger a workflow via API

```bash
# Start an extraction + transform + store workflow
curl -X POST http://localhost:8000/workflows \
  -H "Content-Type: application/json" \
  -d '{"source": "my-data-source", "pipeline": ["extract", "transform", "store"]}'
```

---

## ☁️ AWS Production Deployment

```bash
cd infrastructure
terraform init
terraform apply
```

Provisions: VPC, ECS on EC2, RDS PostgreSQL, Amazon OpenSearch, S3, EventBridge, IAM roles.

---

## 📁 Project Structure

```
├── services/
│   ├── extraction-service/      # Data collection (stateful)
│   ├── transformation-service/  # Spark processing (stateless)
│   ├── storage-service/         # Data persistence routing (stateful)
│   ├── workflow-service/        # Airflow DAG orchestration (stateful)
│   ├── configuration-service/   # YAML config management (stateless)
│   └── search-service/          # Semantic search via OpenSearch (stateful)
├── infrastructure/              # Terraform IaC
├── shared/                      # Shared libraries + schemas
└── docs/
    ├── service-interactions.md
    └── running-mock-implementation.md
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| API | FastAPI (REST) |
| Processing | Apache Spark |
| Orchestration | Apache Airflow |
| Search | Amazon OpenSearch |
| Relational | PostgreSQL (AWS RDS) |
| Object Storage | AWS S3 |
| Events | AWS EventBridge |
| Containers | AWS ECS on EC2 |
| IaC | Terraform |
| Local Dev | Docker Compose |

---

## 📋 Service Responsibilities

| Service | Port | Responsibility |
|---|---|---|
| configuration-service | 8001 | Central config store — reads YAML configs from S3/local and serves them to other services |
| extraction-service | 8002 | Pull raw data from external sources; tracks job state (in-progress, failed, done) |
| transformation-service | 8003 | Clean + normalize + transform raw data using Spark-style processing |
| storage-service | 8004 | Persist canonical data to PostgreSQL and S3; guarantees write correctness |
| search-service | 8005 | Index transformed records into OpenSearch; serves semantic query interface |
| workflow-service | 8006 | Orchestrate the full pipeline — triggers each service in order and monitors progress |

---

## 🤝 Contributing

Each service can be developed independently. See the README in each service directory for setup.

## 📄 License

MIT
