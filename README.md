# RootHealthScanner 🌱

AI-Powered Soil Probe Diagnostic System that captures subsurface root imagery and detects root disease and nutrient deficiencies in real time using a fine-tuned vision model.

## Architecture

```
RootHealthScanner/
├── frontend/          # React + TypeScript dashboard
├── backend/           # FastAPI inference server
├── ml/                # Model training & inference pipeline
├── hardware/          # Soil probe camera interface
└── docker-compose.yml
```

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose (optional)

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### With Docker
```bash
docker-compose up --build
```

## Features
- Real-time root imagery capture from soil probe camera
- Multi-class disease and nutrient deficiency classification
- Live diagnostic dashboard with confidence scores
- Historical scan logging and trend analysis
- Alert system for critical detections
- REST API for integration with external systems

## ML Model
The vision model is fine-tuned on a dataset of labeled root imagery covering:
- Healthy roots
- Root rot (Pythium, Phytophthora, Fusarium)
- Nitrogen deficiency
- Phosphorus deficiency
- Potassium deficiency
- Iron deficiency
- Root nematode damage

## Hardware
Compatible with USB and CSI camera modules mounted on soil probe rigs.
