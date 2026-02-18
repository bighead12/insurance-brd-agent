# Insurance BRD Agent

An AI-powered Business Requirements Document (BRD) generator for the insurance industry, built with the Strands Agents framework.

## Overview

Insurance BRD Agent helps Business Analysts (BAs) automate the requirement solicitation process and generate comprehensive BRDs for insurance domain projects. It leverages AI to gather requirements from various sources and produces structured, professional BRD documents.

## Features

- **Multi-source Input**: Gather requirements from documents, Confluence, and interactive Q&A sessions
- **Insurance Domain Knowledge**: Specialized understanding of P&C, Life, Health, and Commercial insurance
- **Automated Compliance**: Built-in compliance analysis for HIPAA, NAIC, PCI-DSS, and state regulations
- **Interactive Q&A**: Chat-based requirement gathering with persistent session history
- **Multiple BRD Templates**:
  - Claims Processing
  - Underwriting
  - Billing & Collections
  - Policy Administration
  - Agent Portal

## Tech Stack

| Component | Technology |
|-----------|------------|
| Frontend | React + TypeScript + Vite |
| Backend | Python FastAPI + Strands Agents SDK |
| Database | PostgreSQL |
| File Storage | AWS S3 |
| AI | Azure OpenAI (flexible to switch) |
| Authentication | JWT + Microsoft SSO + Google SSO |

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Azure OpenAI API credentials
- AWS S3 bucket (optional)
- Confluence Server access (optional)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/bighead12/insurance-brd-agent.git
cd insurance-brd-agent
```

2. Copy the environment file:
```bash
cp .env.example .env
```

3. Configure your `.env` file with required credentials:
```env
# Database
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=brd_agent

# Azure OpenAI
AZURE_OPENAI_KEY=your-key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o

# AWS S3
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
S3_BUCKET_NAME=insurance-brd-documents
```

4. Start the application:
```bash
docker-compose up
```

5. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

## Usage

### 1. Create a Project
- Log in to the dashboard
- Click "New Project" and select insurance type

### 2. Add Requirements
- Upload documents (PDF, Word, Excel, Text)
- Connect to Confluence (optional)
- Start an interactive Q&A session

### 3. Generate BRD
- Select a template (Claims, Underwriting, etc.)
- Click "Generate BRD"
- Download the Markdown document

## Project Structure

```
insurance-brd-agent/
├── backend/
│   ├── app/
│   │   ├── api/routes/       # API endpoints
│   │   ├── core/             # Config, security
│   │   ├── models/           # Database models
│   │   ├── strands/          # Strands agent & tools
│   │   └── integrations/     # S3, Confluence
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/            # React pages
│   │   ├── components/       # UI components
│   │   ├── services/         # API client
│   │   └── hooks/            # Custom hooks
│   └── package.json
├── docker-compose.yml
└── .env.example
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login` | Login |
| POST | `/api/auth/register` | Register |
| GET | `/api/projects` | List projects |
| POST | `/api/projects` | Create project |
| POST | `/api/projects/{id}/upload` | Upload document |
| POST | `/api/projects/{id}/generate-brd` | Generate BRD |
| POST | `/api/projects/{id}/qa-session/messages` | Send Q&A message |

## License

MIT
