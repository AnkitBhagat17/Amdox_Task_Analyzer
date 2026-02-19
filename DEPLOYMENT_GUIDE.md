# Deployment Guide for Amdox Task Optimizer

## 📋 Pre-Deployment Checklist

- [ ] Python 3.8+ installed
- [ ] Git installed (for version control)
- [ ] All dependencies tested locally
- [ ] Database backup strategy planned
- [ ] SSL certificate (for HTTPS)
- [ ] Domain name configured (optional)
- [ ] Monitoring tools selected

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended for Demos)

**Pros:**
- Free tier available
- Zero DevOps required
- Auto-scaling
- Built-in SSL
- GitHub integration

**Steps:**

1. **Prepare Repository**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/amdox-task-optimizer.git
git push -u origin main
```

2. **Deploy on Streamlit Cloud**
- Go to https://streamlit.io/cloud
- Sign in with GitHub
- Click "New app"
- Select your repository
- Set main file: `app.py`
- Click "Deploy"

3. **Configure Secrets** (if needed)
- Go to App settings
- Add secrets in TOML format:
```toml
[general]
database_path = "/mount/data/emotion_history.db"
```

**Estimated Time:** 10-15 minutes

---

### Option 2: Heroku (Great for Small Teams)

**Pros:**
- Easy deployment
- Free tier with limitations
- Add-ons available
- Good for small-medium apps

**Steps:**

1. **Install Heroku CLI**
```bash
# macOS
brew tap heroku/brew && brew install heroku

# Windows
# Download from: https://devcenter.heroku.com/articles/heroku-cli
```

2. **Create Heroku App**
```bash
heroku login
heroku create amdox-task-optimizer
```

3. **Create Required Files**

Create `Procfile`:
```
web: sh setup.sh && streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

4. **Deploy**
```bash
git add .
git commit -m "Heroku deployment"
git push heroku main
```

5. **Open App**
```bash
heroku open
```

**Estimated Time:** 20-30 minutes

---

### Option 3: AWS EC2 (Production-Grade)

**Pros:**
- Full control
- Scalable
- Professional deployment
- Custom configurations

**Steps:**

1. **Launch EC2 Instance**
- Log in to AWS Console
- Launch EC2 instance (t2.medium recommended)
- Choose Ubuntu 20.04 LTS
- Configure security group (open port 8501)

2. **Connect to Instance**
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

3. **Install Dependencies**
```bash
# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install Python and pip
sudo apt-get install python3-pip python3-venv -y

# Install required system packages
sudo apt-get install libgl1-mesa-glx libglib2.0-0 -y
```

4. **Setup Application**
```bash
# Clone repository
git clone https://github.com/yourusername/amdox-task-optimizer.git
cd amdox-task-optimizer

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

5. **Configure Systemd Service**

Create `/etc/systemd/system/amdox.service`:
```ini
[Unit]
Description=Amdox Task Optimizer
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/amdox-task-optimizer
ExecStart=/home/ubuntu/amdox-task-optimizer/venv/bin/streamlit run app.py --server.port=8501 --server.address=0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

6. **Start Service**
```bash
sudo systemctl daemon-reload
sudo systemctl enable amdox
sudo systemctl start amdox
sudo systemctl status amdox
```

7. **Configure Nginx (Optional, for SSL)**
```bash
sudo apt-get install nginx -y

# Create Nginx config
sudo nano /etc/nginx/sites-available/amdox
```

Nginx configuration:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/amdox /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

**Estimated Time:** 45-60 minutes

---

### Option 4: Docker Container (Most Portable)

**Pros:**
- Consistent environment
- Easy to replicate
- Platform independent
- Scalable

**Steps:**

1. **Create Dockerfile**

File: `Dockerfile`
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create data directory
RUN mkdir -p data

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run application
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

2. **Create docker-compose.yml**
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
    environment:
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
    restart: unless-stopped
```

3. **Build and Run**
```bash
# Build image
docker build -t amdox-task-optimizer .

# Run container
docker run -p 8501:8501 -v $(pwd)/data:/app/data amdox-task-optimizer

# Or use docker-compose
docker-compose up -d
```

4. **Deploy to Docker Hub**
```bash
docker tag amdox-task-optimizer yourusername/amdox-task-optimizer:latest
docker push yourusername/amdox-task-optimizer:latest
```

**Estimated Time:** 30-45 minutes

---

### Option 5: Google Cloud Run (Serverless)

**Pros:**
- Serverless (pay per use)
- Auto-scaling
- No infrastructure management
- Good for variable traffic

**Steps:**

1. **Install Google Cloud SDK**
```bash
# Follow instructions at: https://cloud.google.com/sdk/docs/install
```

2. **Configure Project**
```bash
gcloud init
gcloud auth login
```

3. **Create Dockerfile** (use Docker setup above)

4. **Deploy to Cloud Run**
```bash
# Build and deploy
gcloud builds submit --tag gcr.io/your-project-id/amdox-task-optimizer
gcloud run deploy amdox-task-optimizer \
  --image gcr.io/your-project-id/amdox-task-optimizer \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

**Estimated Time:** 30 minutes

---

## 🔐 Post-Deployment Security

### 1. Environment Variables

Create `.env` file (DO NOT commit to git):
```env
DATABASE_PATH=/secure/path/emotion_history.db
ENCRYPTION_KEY=your-secure-key-here
ALERT_EMAIL=hr@company.com
SECRET_KEY=your-secret-key
```

Load in `config.py`:
```python
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_PATH = os.getenv('DATABASE_PATH', 'data/emotion_history.db')
```

### 2. SSL Certificate (HTTPS)

**Using Let's Encrypt (Free):**
```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### 3. Firewall Configuration

```bash
# Allow only necessary ports
sudo ufw allow 22/tcp   # SSH
sudo ufw allow 80/tcp   # HTTP
sudo ufw allow 443/tcp  # HTTPS
sudo ufw enable
```

### 4. Database Security

```bash
# Set proper permissions
chmod 600 data/emotion_history.db
chmod 700 data/

# Regular backups
crontab -e
# Add: 0 2 * * * cp /path/to/data/emotion_history.db /path/to/backups/emotion_history_$(date +\%Y\%m\%d).db
```

---

## 📊 Monitoring & Maintenance

### 1. Application Monitoring

**Streamlit Cloud:**
- Built-in metrics dashboard
- View logs in Streamlit Cloud console

**Self-Hosted:**
```bash
# Check application status
sudo systemctl status amdox

# View logs
sudo journalctl -u amdox -f

# Check resource usage
htop
```

### 2. Database Maintenance

```python
# Add to scheduled task (cron job)
# backup_db.py
import shutil
from datetime import datetime
import config

def backup_database():
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = f'backups/emotion_history_{timestamp}.db'
    shutil.copy(config.DATABASE_PATH, backup_path)
    print(f'Backup created: {backup_path}')

if __name__ == '__main__':
    backup_database()
```

### 3. Performance Monitoring

Install monitoring tools:
```bash
pip install streamlit-analytics
```

Add to `app.py`:
```python
import streamlit_analytics

with streamlit_analytics.track():
    # Your app code here
    pass
```

---

## 🔄 Continuous Deployment (CI/CD)

### GitHub Actions Workflow

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        pytest tests/
    
    - name: Deploy to Heroku
      env:
        HEROKU_API_KEY: ${{ secrets.HEROKU_API_KEY }}
      run: |
        git push https://heroku:$HEROKU_API_KEY@git.heroku.com/amdox-task-optimizer.git main
```

---

## 🆘 Troubleshooting

### Common Issues

1. **Port Already in Use**
```bash
# Find process using port
sudo lsof -i :8501
# Kill process
sudo kill -9 <PID>
```

2. **Permission Denied**
```bash
# Fix permissions
sudo chown -R $USER:$USER /path/to/app
chmod -R 755 /path/to/app
```

3. **Out of Memory**
```bash
# Check memory
free -h
# Increase swap space
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

## 📞 Support

For deployment assistance:
- Email: devops@amdox.com
- Documentation: https://docs.amdox.com
- Slack: #deployment-support

---

**Last Updated:** February 2026
**Version:** 1.0.0
