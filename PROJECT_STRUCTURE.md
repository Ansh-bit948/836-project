# Project Structure

Complete overview of the Auditory Cognitive Assessment System.

## Directory Tree

```
auditory-assessment/
├── lib/                                    # Flutter application source
│   ├── main.dart                          # App entry point
│   ├── models/                            # Data models
│   │   ├── participant_data.dart          # Participant & trial data models
│   │   └── risk_assessment.dart           # Risk assessment models
│   ├── providers/                         # State management
│   │   └── assessment_provider.dart       # Main app state provider
│   ├── screens/                           # UI screens
│   │   ├── home_screen.dart              # Landing page
│   │   ├── participant_info_screen.dart  # Demographics input
│   │   ├── test_selection_screen.dart    # Test navigation hub
│   │   ├── results_screen.dart           # Results & visualization
│   │   └── tests/                        # Individual test screens
│   │       ├── tone_pair_test_screen.dart
│   │       ├── oddball_test_screen.dart
│   │       └── melody_memory_test_screen.dart
│   ├── services/                          # External services
│   │   └── api_service.dart              # Backend API client
│   └── widgets/                           # Reusable widgets
│       ├── risk_gauge.dart               # Circular risk gauge
│       └── feature_contribution_chart.dart # Bar chart widget
│
├── assets/                                # Static assets
│   └── sounds/                           # Audio files for tests
│       └── README.md                     # Audio asset guide
│
├── android/                               # Android-specific files
├── ios/                                   # iOS-specific files
├── web/                                   # Web-specific files
│
├── backend_api.py                         # Flask API server
├── test_api.py                           # API testing script
├── requirements.txt                       # Python dependencies
├── pubspec.yaml                          # Flutter dependencies
│
├── README.md                             # Main project documentation
├── README_FLUTTER.md                     # Flutter-specific docs
├── SETUP_GUIDE.md                        # Detailed setup instructions
├── PROJECT_STRUCTURE.md                  # This file
│
├── quick_start.sh                        # Setup script (Unix/Mac)
├── quick_start.bat                       # Setup script (Windows)
│
├── .gitignore                            # Git ignore rules
└── analysis_options.yaml                 # Dart analysis config
```

## File Descriptions

### Flutter Application (`lib/`)

#### Core Files
- **`main.dart`**: Application entry point, theme configuration, and provider setup

#### Models (`lib/models/`)
- **`participant_data.dart`**: 
  - `ParticipantData`: Complete participant assessment data
  - `Demographics`: Age, sex, education
  - `Features`: Calculated test metrics
  - `RawTrial`: Individual test trial data
  
- **`risk_assessment.dart`**:
  - `RiskAssessment`: Risk score and probability
  - `AssessmentDetails`: Feature contributions and recommendations

#### Providers (`lib/providers/`)
- **`assessment_provider.dart`**: 
  - Manages app state
  - Stores participant data and test results
  - Calculates features from trials
  - Communicates with backend API

#### Screens (`lib/screens/`)
- **`home_screen.dart`**: Welcome screen with assessment overview
- **`participant_info_screen.dart`**: Form for demographic data collection
- **`test_selection_screen.dart`**: Hub for navigating between tests
- **`results_screen.dart`**: Displays risk assessment and visualizations

#### Test Screens (`lib/screens/tests/`)
- **`tone_pair_test_screen.dart`**: 
  - Frequency discrimination test
  - 6 trials comparing tone pairs
  - Records accuracy and reaction time

- **`oddball_test_screen.dart`**:
  - Pattern detection test
  - 5 trials with 5-tone sequences
  - Identifies different tone in sequence

- **`melody_memory_test_screen.dart`**:
  - Working memory test
  - 4 trials with varying sequence lengths
  - Recall and reproduce melodies

#### Services (`lib/services/`)
- **`api_service.dart`**:
  - HTTP client for backend communication
  - POST /api/assess - Submit assessment
  - POST /api/save - Save results
  - Includes mock data fallback

#### Widgets (`lib/widgets/`)
- **`risk_gauge.dart`**:
  - Custom painted circular gauge
  - Color-coded risk levels (0-10)
  - Gradient arc visualization

- **`feature_contribution_chart.dart`**:
  - Bar chart using fl_chart
  - Shows positive/negative contributions
  - Sorted by impact magnitude

### Backend (`backend_api.py`)

#### Endpoints
- **`GET /`**: API information
- **`GET /api/health`**: Health check
- **`POST /api/assess`**: Risk assessment calculation
- **`POST /api/save`**: Save assessment results

#### Model
- **`CognitiveAssessmentModel`**:
  - Heuristic-based risk calculation
  - Feature weighting system
  - Recommendation generation
  - Ready for ML model integration

### Configuration Files

- **`pubspec.yaml`**: Flutter dependencies and assets
- **`requirements.txt`**: Python packages
- **`analysis_options.yaml`**: Dart linting rules
- **`.gitignore`**: Version control exclusions

### Documentation

- **`README.md`**: Main project overview
- **`README_FLUTTER.md`**: Flutter-specific documentation
- **`SETUP_GUIDE.md`**: Step-by-step setup instructions
- **`PROJECT_STRUCTURE.md`**: This file

### Scripts

- **`test_api.py`**: Automated API testing
- **`quick_start.sh`**: Unix/Mac setup automation
- **`quick_start.bat`**: Windows setup automation

## Data Flow

```
User Input (Demographics)
    ↓
Test Screens (Collect Trial Data)
    ↓
Assessment Provider (Calculate Features)
    ↓
API Service (Send to Backend)
    ↓
Backend API (Calculate Risk Score)
    ↓
Results Screen (Display Visualization)
```

## State Management Flow

```
AssessmentProvider
    ├── Participant ID
    ├── Demographics
    ├── Raw Trials []
    ├── Calculated Features
    └── Risk Assessment
        ├── Risk Score
        ├── Probability
        └── Details
            ├── Feature Contributions
            ├── Heuristic Basis
            └── Recommendations
```

## API Request/Response Flow

### Request (Flutter → Backend)
```json
{
  "participantId": "P123456",
  "timestamp": "ISO-8601",
  "demographics": {...},
  "features": {...},
  "rawTrials": [...]
}
```

### Response (Backend → Flutter)
```json
{
  "risk_score_0_10": 6.4,
  "probability": 0.64,
  "details": {
    "feature_contributions": {...},
    "heuristic_basis": {...},
    "recommended_followup": "..."
  }
}
```

## Key Dependencies

### Flutter
- **provider** (^6.1.1): State management
- **http** (^1.1.0): API communication
- **fl_chart** (^0.65.0): Data visualization
- **intl** (^0.18.1): Internationalization
- **shared_preferences** (^2.2.2): Local storage
- **audioplayers** (^5.2.1): Audio playback

### Python
- **flask** (3.0.0): Web framework
- **flask-cors** (4.0.0): CORS support
- **numpy** (1.24.4): Numerical operations

## Responsive Design Breakpoints

- **Mobile**: < 600px width
- **Tablet**: 600px - 800px width
- **Desktop**: > 800px width

Layouts adapt using `LayoutBuilder` and `MediaQuery`.

## Color Scheme

### Risk Levels
- **Low (0-3)**: Green (#4CAF50)
- **Moderate (3-6)**: Orange (#FF9800)
- **High (6-8)**: Deep Orange (#FF5722)
- **Very High (8-10)**: Red (#F44336)

### Theme
- **Primary**: Blue (Material Design)
- **Secondary**: Teal
- **Tertiary**: Purple
- **Surface**: White/Light Gray
- **Background**: White

## Testing Strategy

### Unit Tests
- Model serialization/deserialization
- Feature calculation logic
- Risk score calculation

### Widget Tests
- Individual widget rendering
- User interaction handling
- State updates

### Integration Tests
- Complete user flows
- API communication
- Data persistence

### API Tests
- Endpoint functionality
- Request/response validation
- Error handling

## Performance Considerations

- Lazy loading for heavy widgets
- Efficient state updates with Provider
- Optimized chart rendering
- Minimal API calls
- Local caching where appropriate

## Security Measures

- Input validation on both frontend and backend
- CORS configuration
- Rate limiting (to be implemented)
- HTTPS in production
- Secure data transmission
- Privacy-compliant data handling

## Future Enhancements

1. **Audio Integration**: Real audio playback
2. **Offline Mode**: Local data storage
3. **Multi-language**: i18n support
4. **Advanced ML**: Deep learning models
5. **Analytics**: Usage tracking
6. **Export**: PDF report generation
7. **History**: Track assessments over time
8. **Normative Data**: Age-matched comparisons

## Development Workflow

1. **Feature Branch**: Create from main
2. **Development**: Implement feature
3. **Testing**: Unit + integration tests
4. **Code Review**: Pull request
5. **Merge**: To main branch
6. **Deploy**: Staging → Production

## Deployment Targets

### Mobile
- Android (API 21+)
- iOS (iOS 11+)

### Web
- Chrome, Firefox, Safari, Edge
- Responsive design for all screen sizes

### Backend
- Any platform supporting Python 3.8+
- Docker containerization ready
- Cloud deployment compatible

---

**Last Updated**: November 1, 2025
**Version**: 1.0.0
