# Auditory Cognitive Assessment System

A comprehensive Flutter mobile/web application with Python backend for early detection of cognitive decline and Alzheimer's disease through auditory discrimination tests.

## 🎯 Project Overview

This system assesses cognitive function through three auditory tests:

1. **Tone Pair Discrimination** - Measures auditory processing and frequency detection
2. **Oddball Detection** - Evaluates attention and pattern recognition
3. **Melody Memory** - Tests working memory and sequential processing

The system provides a risk score (0-10) indicating the likelihood of cognitive decline, with detailed feature analysis and professional recommendations.

## 📁 Project Structure

```
.
├── lib/                          # Flutter application
│   ├── main.dart
│   ├── models/                   # Data models
│   ├── providers/                # State management
│   ├── screens/                  # UI screens
│   ├── services/                 # API services
│   └── widgets/                  # Reusable widgets
├── assets/                       # Audio and image assets
├── backend_api.py                # Python Flask API
├── requirements.txt              # Python dependencies
├── pubspec.yaml                  # Flutter dependencies
└── README.md                     # This file
```

## 🚀 Quick Start

### Prerequisites

- **Flutter SDK** 3.0.0+
- **Python** 3.8+
- **pip** for Python packages

### 1. Setup Backend API

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the Flask API
python backend_api.py
```

The API will start at `http://localhost:8000`

### 2. Setup Flutter App

```bash
# Install Flutter dependencies
flutter pub get

# Run the app
flutter run

# Or for web
flutter run -d chrome
```

## 📱 Flutter App Features

### Responsive Design
- ✅ Mobile-first design
- ✅ Tablet optimization
- ✅ Desktop support
- ✅ Adaptive layouts using LayoutBuilder

### User Flow
1. **Home Screen** - Introduction and overview
2. **Participant Info** - Demographic data collection
3. **Test Selection** - Navigate between three tests
4. **Test Screens** - Interactive auditory assessments
5. **Results Screen** - Risk score visualization and analysis

### Data Visualization
- **Risk Gauge** - Custom painted circular gauge (0-10 scale)
- **Feature Contribution Chart** - Bar chart showing factor impacts
- **Performance Metrics** - Accuracy and response time displays

## 🔧 Backend API

### Endpoints

#### POST /api/assess
Analyzes participant data and returns risk assessment.

**Request:**
```json
{
  "participantId": "P123456",
  "timestamp": "2025-10-30T12:34:56.000Z",
  "demographics": {
    "age": 67,
    "sex": "female",
    "educationYears": 14
  },
  "features": {
    "TonePair_accuracy": 0.83,
    "TonePair_mean_rt_ms": 540.2,
    "TonePair_trials": 6,
    "Oddball_accuracy": 0.78,
    "Oddball_mean_rt_ms": 610.7,
    "Oddball_trials": 3,
    "MelodyMemory_accuracy": 0.65,
    "MelodyMemory_mean_rt_ms": 800.4,
    "MelodyMemory_trials": 3,
    "age": 67,
    "educationYears": 14
  },
  "rawTrials": [...]
}
```

**Response:**
```json
{
  "risk_score_0_10": 6.4,
  "probability": 0.64,
  "details": {
    "feature_contributions": {
      "TonePair_accuracy": -0.18,
      "Oddball_accuracy": 0.22,
      "MelodyMemory_accuracy": 0.31,
      "age": 0.27,
      "educationYears": -0.05
    },
    "heuristic_basis": {...},
    "recommended_followup": "Schedule full neuropsychological evaluation..."
  }
}
```

#### POST /api/save
Saves assessment results (implement database storage in production).

#### GET /api/health
Health check endpoint.

## 🎨 Customization

### Changing Colors
Edit `lib/main.dart`:
```dart
colorScheme: ColorScheme.fromSeed(
  seedColor: Colors.blue, // Change this
  brightness: Brightness.light,
),
```

### Adjusting Risk Thresholds
Edit `lib/models/risk_assessment.dart`:
```dart
String getRiskLevel() {
  if (riskScore <= 3) return 'Low Risk';
  if (riskScore <= 6) return 'Moderate Risk';
  if (riskScore <= 8) return 'High Risk';
  return 'Very High Risk';
}
```

### Backend Model
Replace the heuristic model in `backend_api.py` with your trained ML model:
```python
class CognitiveAssessmentModel:
    def __init__(self):
        # Load your trained model
        self.model = load_model('your_model.pkl')
```

## 📊 Risk Score Interpretation

| Score | Risk Level | Description |
|-------|-----------|-------------|
| 0-3 | Low Risk | Normal cognitive function |
| 3-6 | Moderate Risk | Some concerns, follow-up recommended |
| 6-8 | High Risk | Significant concerns, evaluation needed |
| 8-10 | Very High Risk | Immediate professional evaluation required |

## 🧪 Testing

### Flutter Tests
```bash
flutter test
```

### Backend Tests
```bash
python -m pytest tests/
```

## 🔒 Security & Privacy

- All data transmission should use HTTPS in production
- Implement proper authentication and authorization
- Comply with HIPAA/GDPR regulations for health data
- Encrypt sensitive data at rest and in transit

## 📦 Building for Production

### Android
```bash
flutter build apk --release
# or
flutter build appbundle --release
```

### iOS
```bash
flutter build ios --release
```

### Web
```bash
flutter build web --release
```

## 🛠️ Technology Stack

### Frontend
- **Flutter** - Cross-platform UI framework
- **Provider** - State management
- **fl_chart** - Data visualization
- **Material Design 3** - UI components

### Backend
- **Flask** - Python web framework
- **NumPy** - Numerical computations
- **Flask-CORS** - Cross-origin resource sharing

## 📈 Future Enhancements

- [ ] Real audio playback integration
- [ ] PDF report generation
- [ ] Multi-language support
- [ ] Offline mode with local storage
- [ ] Historical data tracking and trends
- [ ] Integration with EHR systems
- [ ] Advanced ML models (deep learning)
- [ ] Normative data comparison
- [ ] Clinician dashboard

## 📄 License

This project is for educational and research purposes. Consult with legal and medical professionals before clinical use.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Contact the development team
- Review documentation in `/docs`

## ⚠️ Disclaimer

This application is for screening purposes only and does not replace professional medical diagnosis. Always consult qualified healthcare professionals for medical advice.

## 🙏 Acknowledgments

- Flutter team for the amazing framework
- Medical professionals who provided domain expertise
- Research community for cognitive assessment methodologies