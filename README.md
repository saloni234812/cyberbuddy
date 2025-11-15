# Cybersecurity Buddy

A comprehensive cybersecurity platform with AI-powered threat detection, vulnerability management, and automated response capabilities.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Running

#### Option 1: Using the Startup Scripts (Recommended)

**For Windows:**
```bash
start_app.bat
```

**For Unix/Linux/Mac:**
```bash
./start_app.sh
```

**For Python:**
```bash
python start_app.py
```

#### Option 2: Manual Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Backend Server:**
   ```bash
   python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
   ```

3. **Access the Application:**
   - Frontend: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - WebSocket: ws://localhost:8000/ws

## 🧪 Testing

Run the API test suite to verify all endpoints are working:

```bash
python test_apis.py
```

## 🏗️ Architecture

### Backend (FastAPI)
- **Main Application**: `backend/main.py`
- **Authentication**: `backend/auth.py`
- **Security Services**: Various modules in `backend/` directory
- **WebSocket Support**: Real-time updates and notifications

### Frontend (HTML/CSS/JavaScript)
- **Main Interface**: `frontend/index.html`
- **Styling**: `frontend/styles.css`
- **Interactive Logic**: `frontend/script.js`
- **WebSocket Integration**: Real-time data updates

## 🔧 Features

### Core Security Features
- **Threat Detection**: AI-powered threat analysis and detection
- **Vulnerability Management**: Automated scanning and prioritization
- **Network Security**: Firewall management and IDS monitoring
- **Cloud Security**: CSPM and identity management
- **Compliance**: Framework compliance tracking (DPDP, etc.)

### AI & Automation
- **Machine Learning**: Anomaly detection and behavioral analysis
- **Automated Patching**: Intelligent patch management
- **Self-Healing**: Automated system recovery
- **Cost Optimization**: Resource and budget management

### Real-time Monitoring
- **WebSocket Connections**: Live updates for security events
- **Dashboard**: Comprehensive security overview
- **Notifications**: Real-time alerts and status updates
- **Analytics**: Advanced reporting and insights

## 🔐 Authentication

The application supports:
- User registration and login
- Multi-factor authentication (MFA)
- Role-based access control (RBAC)
- Tenant-based multi-tenancy

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user info
- `POST /api/auth/mfa/setup` - Setup MFA
- `POST /api/auth/mfa/enable` - Enable MFA

### Security
- `POST /api/threats/analyze` - Analyze threats
- `GET /api/vulnerabilities/scan` - Start vulnerability scan
- `POST /api/advanced/zero-day/detect` - Zero-day detection
- `POST /api/vulnerabilities/prioritize` - Prioritize vulnerabilities

### Machine Learning
- `POST /api/ml/anomaly/detect` - Anomaly detection
- `GET /api/ml/models/status` - ML models status
- `GET /api/ml/insights` - ML insights

### Automation
- `GET /api/automation/summary` - Automation summary
- `POST /api/automation/add-rule` - Add automation rule
- `GET /api/cost-optimization/budget-status` - Budget status

### Cloud Security
- `GET /api/cloud/assets` - Cloud assets
- `POST /api/cloud/posture/scan` - Cloud posture scan
- `GET /api/cloud/app/waf/rules` - WAF rules

### WebSocket Endpoints
- `ws://localhost:8000/ws` - Main WebSocket connection
- `ws://localhost:8000/ws/security` - Security updates
- `ws://localhost:8000/ws/notifications` - Notifications

## 🛠️ Development

### Project Structure
```
cybersecurity/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main application
│   ├── auth.py             # Authentication
│   ├── models.py           # Data models
│   ├── security.py         # Security utilities
│   └── [other modules]     # Various services
├── frontend/               # Frontend files
│   ├── index.html          # Main HTML
│   ├── styles.css          # CSS styling
│   └── script.js           # JavaScript logic
├── requirements.txt        # Python dependencies
├── start_app.py           # Python startup script
├── start_app.bat          # Windows startup script
├── start_app.sh           # Unix startup script
├── test_apis.py           # API testing script
└── README.md              # This file
```

### Adding New Features

1. **Backend API**: Add new endpoints in `backend/main.py`
2. **Frontend UI**: Update `frontend/index.html` and `frontend/script.js`
3. **WebSocket**: Add real-time updates in WebSocket handlers
4. **Testing**: Add tests in `test_apis.py`

## 🔍 Troubleshooting

### Common Issues

1. **Port Already in Use**:
   ```bash
   # Kill process using port 8000
   lsof -ti:8000 | xargs kill -9  # Unix/Linux/Mac
   netstat -ano | findstr :8000   # Windows
   ```

2. **Dependencies Issues**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

3. **WebSocket Connection Issues**:
   - Check firewall settings
   - Verify WebSocket support in browser
   - Check browser console for errors

### Logs and Debugging

- Backend logs are displayed in the terminal
- Frontend errors are shown in browser console
- API responses can be viewed in browser network tab

## 📄 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support and questions:
- Check the troubleshooting section
- Run the test suite: `python test_apis.py`
- Review API documentation at http://localhost:8000/docs

### Features (MVP)
- AI-inspired threat score endpoint: `/api/threats/analyze`
- Training modules listing: `/api/training/modules`
- Phishing simulation estimator: `/api/training/phish/simulate`
- DPDP checklist items: `/api/compliance/dpdp/checklist`
- Patch status summary: `/api/patches/status`
- Cloud assets risk snapshot: `/api/cloud/assets`
- Simple role header `X-Role` for RBAC scaffolding

### Roles and Responsibilities
- SME Users: consume dashboard, receive alerts, complete trainings
- Cybersecurity Experts: triage high/critical, tune playbooks and policies
- AI Engineers: maintain data pipelines, model training/inference, drift monitoring
- Admin: tenant provisioning, integrations, compliance exports

### Architecture Overview
- FastAPI backend serving API + static files
- Frontend is static HTML/CSS/JS calling REST endpoints
- Containerized via Docker for low-cost cloud deploy (e.g., a single small VM)

### Roadmap
1. Prototype (this repo)
   - Mock AI scoring, DPDP checklist, phishing simulator
   - RBAC hooks with `X-Role`
2. Alpha
   - Real data ingestion (email, EDR, IAM, cloud CSPM)
   - Basic alerting (email/webhook/Slack/Teams)
   - Persistent DB (SQLite -> Postgres)
3. Beta
   - Managed phishing campaigns, templating, tracking
   - Patch orchestration integrations (WSUS, Intune, RMM)
   - Regional compliance packs (DPDP, GDPR, SOC2 Lite)
4. GA
   - Multi-tenant, org onboarding, SSO
   - Adaptive ML detection with continuous learning
   - Threat intel feeds and federation

### Compliance: India DPDP Act (starter checklist)
- Data Principal rights workflows
- Notice and consent logging
- Security safeguards and audits
- Breach notification process

### Development Notes
- Use `X-Role` header to emulate roles: `sme_user`, `analyst`, `ai_engineer`, `admin`
- Extend models in `backend/models.py`
- Add auth/storage/integrations as needed



