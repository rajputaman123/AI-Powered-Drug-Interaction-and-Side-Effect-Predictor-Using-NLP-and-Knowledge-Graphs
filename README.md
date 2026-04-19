# 🧬 RxGuard AI — Drug Interaction & Side Effect Predictor

> AI-Powered Drug Interaction Checker using NLP and Knowledge Graph

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![React](https://img.shields.io/badge/React-18-61dafb)
![Flask](https://img.shields.io/badge/Flask-3.0-black)
![NetworkX](https://img.shields.io/badge/Knowledge_Graph-NetworkX-orange)

---

## 🚀 Features

- **Drug Interaction Checker** — Select 2+ drugs to detect all pairwise interactions with severity ratings (Major / Moderate / Minor / Contraindicated)
- **NLP Prescription Parser** — Paste any prescription or clinical notes; AI extracts drug names, dosages, and frequencies automatically
- **Knowledge Graph Visualization** — Interactive canvas graph showing drug-drug interaction networks
- **Comprehensive Drug Database** — 15+ drugs with mechanisms, side effects, pharmacokinetics, contraindications
- **Side Effects Aggregator** — View combined side effects by drug or by severity
- **Clinical Recommendations** — AI-generated prioritized recommendations based on interaction severity

---

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + TypeScript |
| Backend | Python Flask REST API |
| Knowledge Graph | NetworkX |
| NLP | Custom regex + entity recognition |
| Visualization | HTML5 Canvas |

---

## ⚡ Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

---

### 1. Clone / Unzip Project

```bash
unzip drug-interaction-predictor.zip
cd drug-interaction-predictor
```

---

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend will start at: `http://localhost:5000`

---

### 3. Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend will open at: `http://localhost:3000`

---

### 4. One-command start (Linux/Mac)

```bash
chmod +x start.sh
./start.sh
```

---

## 📁 Project Structure

```
drug-interaction-predictor/
├── backend/
│   ├── app.py                   # Flask API server
│   ├── drug_knowledge_graph.py  # NetworkX knowledge graph engine
│   ├── drug_database.py         # Drug & interaction database
│   ├── nlp_processor.py         # NLP drug extraction engine
│   ├── interaction_predictor.py # Interaction analysis & scoring
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── DrugChecker.tsx     # Main interaction checker UI
│   │   │   ├── InteractionResults.tsx
│   │   │   ├── SideEffectsPanel.tsx
│   │   │   ├── KnowledgeGraph.tsx  # Canvas-based graph visualizer
│   │   │   ├── NLPParser.tsx       # Prescription NLP parser
│   │   │   ├── DrugInfo.tsx        # Drug detail browser
│   │   │   └── Header.tsx
│   │   ├── utils/api.ts            # Axios API client
│   │   └── styles/App.css
│   └── package.json
│
├── start.sh          # One-click startup script
└── README.md
```

---

## 🧪 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/drugs/search?q=war` | Search drugs |
| GET | `/api/drugs/all` | Get all drugs |
| POST | `/api/interactions/check` | Check drug interactions |
| GET | `/api/drug/info?name=Warfarin` | Get drug info |
| POST | `/api/nlp/parse` | NLP parse prescription text |
| POST | `/api/graph/data` | Get knowledge graph data |
| POST | `/api/side-effects` | Get combined side effects |

---

## 💡 Sample API Usage

```bash
# Check interactions
curl -X POST http://localhost:5000/api/interactions/check \
  -H "Content-Type: application/json" \
  -d '{"drugs": ["Warfarin", "Aspirin", "Metformin"]}'

# Parse prescription text
curl -X POST http://localhost:5000/api/nlp/parse \
  -H "Content-Type: application/json" \
  -d '{"text": "Patient on Warfarin 5mg daily and Aspirin 81mg once daily"}'
```

---

## ⚕️ Disclaimer

This tool is for **educational and informational purposes only**. It is not a substitute for professional medical advice. Always consult a licensed pharmacist or physician for clinical decisions.

---

## 🔮 Future Enhancements

- [ ] Integration with RxNorm / DrugBank APIs for 10,000+ drugs
- [ ] Hugging Face biomedical NLP model (BioBERT / PubMedBERT)
- [ ] Patient-specific risk scoring based on age, weight, renal function
- [ ] PDF prescription upload and OCR
- [ ] Export interaction report as PDF
- [ ] User accounts and medication history
