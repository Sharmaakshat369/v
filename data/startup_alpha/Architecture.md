# DataSync AI — Technical Architecture Document
## Version 2.1 | Prepared by: Sneha Verma (CTO)

## 1. System Overview
DataSync AI is a multi-tier SaaS platform with a microservices backend. The system ingests,
processes, and routes enterprise data between source and destination systems using AI-generated
ETL pipeline logic.

## 2. Core Technology Stack

### Backend
- **Primary Language:** Python 3.11 (FastAPI for REST services)
- **Pipeline Engine:** Go 1.21 (for high-throughput data movement)
- **AI/LLM Layer:** Fine-tuned Llama 3.1 8B + GPT-4o for natural language pipeline generation
- **Orchestration:** n8n (self-hosted) for workflow triggers + Apache Airflow for scheduled jobs

### Frontend
- **Framework:** TypeScript + React 18 + TanStack Query
- **Dashboard:** Tremor UI components

### Data & Storage
- **Primary DB:** PostgreSQL 16 (RDS AWS Mumbai)
- **Cache:** Redis Cluster (AWS ElastiCache)
- **Vector Store:** Pinecone (for AI-assisted schema matching)
- **Data Warehouse (internal):** Snowflake (customer data never enters this)

## 3. Infrastructure & Hosting
- **Primary Region:** AWS ap-south-1 (Mumbai)
- **Disaster Recovery:** GCP asia-southeast1 (Singapore)
- **CDN:** Cloudflare
- **Monthly Infra Cost:** ~$13,000 (approximately 14% of MRR — within compliance)

## 4. Security Architecture
- **Certifications:** ISO 27001 (Certificate No. DS-27001-2025-0441)
- **SOC2 Type II:** Audit in progress, expected completion Q2 2026
- **Data Encryption:** AES-256 at rest, TLS 1.3 in transit
- **Access Control:** RBAC with MFA enforced for all admin actions
- **Penetration Testing:** Annual — last completed October 2025 (zero critical findings)

## 5. AI Pipeline Architecture
The core AI capability involves 3 agents:
1. **Schema Agent:** Reads source and destination API specs, infers column mappings.
2. **Pipeline Builder Agent:** Generates Python/Go code for the ETL transformation.
3. **Validator Agent:** Runs the generated pipeline against a sample dataset and flags anomalies.

All agent outputs are logged and human-reviewable. No pipeline is deployed without a dry-run validation pass.

## 6. Patent
- **Title:** "Adaptive Schema Inference for Dynamic ETL Generation using Constrained LLM Outputs"
- **Filing Number:** IN-2025-MH-99102
- **Status:** Under examination at the Indian Patent Office
