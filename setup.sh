#!/bin/bash

# Amdox Task Optimizer - Automated Setup Script
# This script automates the installation and setup process

echo "=================================="
echo "Amdox Task Optimizer Setup"
echo "=================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
required_version="3.8"

if [[ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]]; then
    echo -e "${RED}Error: Python 3.8+ is required. You have Python $python_version${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python $python_version detected${NC}"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo -e "${YELLOW}Virtual environment already exists. Skipping...${NC}"
else
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo -e "${GREEN}✓ pip upgraded${NC}"
echo ""

# Install dependencies
echo "Installing dependencies (this may take a few minutes)..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ All dependencies installed successfully${NC}"
else
    echo -e "${RED}Error: Failed to install dependencies${NC}"
    exit 1
fi
echo ""

# Create necessary directories
echo "Creating directory structure..."
mkdir -p data
mkdir -p assets
mkdir -p models
mkdir -p utils
mkdir -p tests
mkdir -p notebooks
echo -e "${GREEN}✓ Directory structure created${NC}"
echo ""

# Set permissions
echo "Setting file permissions..."
chmod +x setup.sh
chmod 755 models/
chmod 755 utils/
chmod 700 data/
echo -e "${GREEN}✓ Permissions set${NC}"
echo ""

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "Creating .gitignore..."
    cat > .gitignore << EOL
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# Data
data/*.db
data/*.json
data/.encryption_key
*.log

# IDE
.vscode/
.idea/
*.swp
*.swo

# Environment
.env
.env.local

# OS
.DS_Store
Thumbs.db

# Streamlit
.streamlit/secrets.toml
EOL
    echo -e "${GREEN}✓ .gitignore created${NC}"
fi
echo ""

# Initialize database
echo "Initializing database..."
python3 << EOF
from utils.database import DatabaseManager
db = DatabaseManager()
print("Database initialized successfully!")
EOF

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Database initialized${NC}"
else
    echo -e "${YELLOW}⚠ Database initialization skipped (will be created on first run)${NC}"
fi
echo ""

# Download ML models (optional, they'll download on first use)
echo "Preparing ML models..."
echo -e "${YELLOW}Note: Large models will be downloaded on first use${NC}"
python3 << EOF
print("Testing model imports...")
try:
    from transformers import pipeline
    print("✓ Transformers library ready")
except Exception as e:
    print(f"⚠ Transformers: {e}")

try:
    from fer import FER
    print("✓ FER library ready")
except Exception as e:
    print(f"⚠ FER: {e}")
EOF
echo ""

# Create sample .env file
if [ ! -f ".env" ]; then
    echo "Creating sample .env file..."
    cat > .env << EOL
# Amdox Task Optimizer Environment Variables
DATABASE_PATH=data/emotion_history.db
ALERT_EMAIL=hr@company.com
STRESS_THRESHOLD=70
DATA_RETENTION_DAYS=90
ENABLE_ANONYMIZATION=true
EOL
    echo -e "${GREEN}✓ Sample .env file created${NC}"
    echo -e "${YELLOW}⚠ Please update .env with your configuration${NC}"
fi
echo ""

# Run quick test
echo "Running quick system test..."
python3 << EOF
import sys
import streamlit as st
print("✓ Streamlit import successful")

from models import TextEmotionDetector, TaskRecommender
print("✓ Custom modules import successful")

from utils import DatabaseManager, PrivacyManager, AlertManager
print("✓ Utility modules import successful")

print("\nAll systems operational!")
EOF
echo ""

# Final instructions
echo "=================================="
echo -e "${GREEN}Setup Complete!${NC}"
echo "=================================="
echo ""
echo "To run the application:"
echo -e "  1. Make sure virtual environment is activated: ${YELLOW}source venv/bin/activate${NC}"
echo -e "  2. Run the app: ${YELLOW}streamlit run app.py${NC}"
echo ""
echo "The application will open in your browser at: http://localhost:8501"
echo ""
echo "For deployment instructions, see: DEPLOYMENT_GUIDE.md"
echo ""
echo -e "${GREEN}Happy optimizing!${NC}"
echo ""

# Offer to run the app immediately
read -p "Would you like to start the application now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Starting Amdox Task Optimizer..."
    streamlit run app.py
fi
