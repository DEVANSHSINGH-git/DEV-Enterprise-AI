# 🚀 Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Local Development](#local-development)
3. [Docker Deployment](#docker-deployment)
4. [Cloud Platform Deployment](#cloud-platform-deployment)
5. [Environment Configuration](#environment-configuration)
6. [Health Checks & Monitoring](#health-checks--monitoring)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisites

- Python 3.13 or higher
- Git for version control
- At least one LLM provider API key
- (Optional) Docker for containerized deployment
- (Optional) Cloud account (AWS/GCP/Azure)

---

## Local Development

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/DEVANSHSINGH-git/DEV-Enterprise-AI.git
cd DEV-Enterprise-AI

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
cd dev-agent
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your API keys

# 5. Run the application
streamlit run app.py
```

Application starts at: `http://localhost:8501`

### Development Customization

```bash
# Install development dependencies
pip install pytest pytest-cov black flake8 mypy

# Run tests
pytest tests/ -v

# Format code
black dev-agent/ --line-length 100

# Type checking
mypy dev-agent/
```

---

## Docker Deployment

### Build Docker Image

```dockerfile
# Dockerfile
FROM python:3.13-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY dev-agent/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY dev-agent/ .

# Create non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8501/health')"

# Run
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.headless=true"]
```

### Build and Run

```bash
# Build image
docker build -t dev-enterprise-ai:latest .

# Run container
docker run -d \
  --name dev-agent \
  -p 8501:8501 \
  --env-file .env \
  -e ENVIRONMENT=production \
  dev-enterprise-ai:latest

# View logs
docker logs -f dev-agent

# Stop container
docker stop dev-agent
```

### Docker Compose (Production)

```yaml
version: '3.8'

services:
  app:
    build: .
    container_name: dev-enterprise-ai
    ports:
      - "8501:8501"
    environment:
      - ENVIRONMENT=production
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_HEADLESS=true
    env_file:
      - .env
    depends_on:
      - db
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  db:
    image: postgres:15-alpine
    container_name: dev-db
    environment:
      POSTGRES_DB: dev_agents
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./setup_database.sql:/docker-entrypoint-initdb.d/init.sql
    restart: unless-stopped

volumes:
  postgres_data:
```

---

## Cloud Platform Deployment

### Streamlit Cloud (Easiest)

```bash
# 1. Push code to GitHub
git add .
git commit -m "Ready for Streamlit Cloud"
git push origin main

# 2. Go to https://share.streamlit.io
# 3. Sign in with GitHub
# 4. Select repository and branch
# 5. Configure secrets in app dashboard

# Streamlit Secrets (.streamlit/secrets.toml)
GROQ_API_KEY = "gsk_..."
GEMINI_API_KEY = "..."
SUPABASE_URL = "https://..."
SUPABASE_KEY = "..."
```

### AWS ECS + RDS

```bash
# 1. Build and push to ECR
aws ecr create-repository --repository-name dev-enterprise-ai

docker build -t dev-enterprise-ai:latest .
docker tag dev-enterprise-ai:latest <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/dev-enterprise-ai:latest
docker push <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/dev-enterprise-ai:latest

# 2. Create RDS PostgreSQL instance
aws rds create-db-instance \
  --db-instance-identifier dev-agents-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username postgres \
  --master-user-password <PASSWORD> \
  --allocated-storage 20

# 3. Create ECS cluster
aws ecs create-cluster --cluster-name dev-agents

# 4. Create and run ECS task definition
aws ecs run-task \
  --cluster dev-agents \
  --task-definition dev-enterprise-ai:1
```

### Google Cloud Run

```bash
# 1. Build and push to Artifact Registry
gcloud artifacts repositories create dev-repo \
  --repository-format=docker \
  --location=us-central1

gcloud builds submit \
  --region=us-central1 \
  --tag=us-central1-docker.pkg.dev/[PROJECT]/dev-repo/dev-enterprise-ai

# 2. Deploy to Cloud Run
gcloud run deploy dev-enterprise-ai \
  --image us-central1-docker.pkg.dev/[PROJECT]/dev-repo/dev-enterprise-ai \
  --region us-central1 \
  --set-env-vars ENVIRONMENT=production \
  --memory 2Gi \
  --cpu 2 \
  --timeout 3600 \
  --update-env-vars-file .env.gcloud
```

### Azure Container Instances

```bash
# 1. Push to Azure Container Registry
az login
az account set --subscription <subscription-id>

az acr build \
  --registry <container-registry-name> \
  --image dev-enterprise-ai:latest .

# 2. Deploy container instance
az container create \
  --resource-group <resource-group> \
  --name dev-enterprise-ai \
  --image <registry>.azurecr.io/dev-enterprise-ai:latest \
  --cpu 2 \
  --memory 2 \
  --port 8501 \
  --environment-variables ENVIRONMENT=production \
  --registry-login-server <registry>.azurecr.io \
  --registry-username <username> \
  --registry-password <password>
```

---

## Environment Configuration

### Production .env Template

```env
# Application
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=WARNING

# Security
SESSION_TIMEOUT_MINUTES=30
MAX_LOGIN_ATTEMPTS=5
LOCKOUT_DURATION_MINUTES=15

# Streamlit
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_SERVER_PROTOCOL=https
STREAMLIT_LOGGER_LEVEL=warning

# Database
SUPABASE_URL=https://your-production-url.supabase.co
SUPABASE_KEY=your-production-key

# LLM Providers (At least one required)
GROQ_API_KEY=your-groq-key
GEMINI_API_KEY=your-gemini-key
OPENAI_API_KEY=your-openai-key

# Integrations
TAVILY_API_KEY=your-tavily-key
GOOGLE_CLIENT_ID=your-client-id
GOOGLE_CLIENT_SECRET=your-client-secret

# Monitoring (Optional)
SENTRY_DSN=your-sentry-dsn
```

---

## Health Checks & Monitoring

### Health Check Endpoint

```python
# utils/health_check.py
import requests

class HealthChecker:
    @staticmethod
    def check_database() -> bool:
        """Verify database connectivity."""
        try:
            from database.supabase_client import get_supabase_client
            client = get_supabase_client()
            client.table('users').select('*').limit(1).execute()
            return True
        except Exception as e:
            print(f"Database health check failed: {e}")
            return False
    
    @staticmethod
    def check_llm_providers() -> dict:
        """Check LLM provider availability."""
        import litellm
        providers = {
            'groq': False,
            'gemini': False,
            'openai': False
        }
        
        try:
            litellm.completion(
                model="groq/llama-3.1-8b-instant",
                messages=[{"role": "user", "content": "ping"}],
                timeout=5
            )
            providers['groq'] = True
        except:
            pass
        
        # ... repeat for other providers
        
        return providers
    
    @staticmethod
    def check_all() -> dict:
        """Comprehensive health check."""
        return {
            'database': HealthChecker.check_database(),
            'llm_providers': HealthChecker.check_llm_providers(),
            'timestamp': datetime.now().isoformat()
        }
```

### Monitoring with Sentry

```python
# In app.py
import sentry_sdk

if os.environ.get('ENVIRONMENT') == 'production':
    sentry_sdk.init(
        dsn=os.environ.get('SENTRY_DSN'),
        traces_sample_rate=0.1,
        environment=os.environ.get('ENVIRONMENT'),
        attach_stacktrace=True
    )
```

### Logging Configuration

```python
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('logs/app.log')
    ]
)

logger = logging.getLogger(__name__)
```

---

## Troubleshooting

### Common Issues

**Issue**: Port 8501 already in use
```bash
# Kill process using port
lsof -ti:8501 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :8501    # Windows
```

**Issue**: ImportError for dependencies
```bash
# Reinstall dependencies
pip install --upgrade --force-reinstall -r requirements.txt
```

**Issue**: LLM provider rate limiting
- Automatic fallback enabled
- Check provider status dashboard
- Adjust provider priority in `llm/router.py`
- Increase timeout thresholds

**Issue**: Database connection timeout
```bash
# Test database connectivity
python -c "from database.supabase_client import get_supabase_client; get_supabase_client()"

# Verify SUPABASE_URL and SUPABASE_KEY in .env
```

**Issue**: Memory pressure on deployment
- Reduce concurrent connections
- Implement request queuing
- Scale horizontally (add more instances)
- Optimize token budgets

### Debug Mode

```bash
# Run with verbose logging
export DEBUG=true
export LOG_LEVEL=DEBUG
streamlit run app.py --logger.level=debug
```

---

## Performance Tuning

### Database Optimization
```sql
-- Add indexes for frequent queries
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_conversations_created_at ON conversations(created_at);
CREATE INDEX idx_audit_logs_user_id ON audit_logs(user_id);
```

### Caching Strategy
- LLM responses cached by prompt hash
- Avatar system prompts in memory
- Session data persisted in Streamlit state

### Resource Allocation
- Reduce token budgets for constrained environments
- Implement request queuing during peak load
- Use CDN for static assets
- Compress responses when appropriate

---

## Security Checklist

- [ ] HTTPS/TLS enabled
- [ ] Environment variables configured
- [ ] API keys rotated regularly
- [ ] Audit logging enabled
- [ ] Rate limiting configured
- [ ] PII masking enabled
- [ ] Database backups automated
- [ ] Health checks configured
- [ ] Error messages sanitized
- [ ] CORS properly configured
- [ ] SQL injection prevention verified
- [ ] XSS protection enabled

---

For additional help, see:
- Main README: [README.md](../README.md)
- Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)
- Contributing: [CONTRIBUTING.md](../CONTRIBUTING.md)
