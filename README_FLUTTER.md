# Auditory Cognitive Assessment App

A Flutter application for auditory cognitive assessment and early detection of Alzheimer's disease and cognitive decline.

## Features

### Assessment Tests
1. **Tone Pair Discrimination** - Distinguish between similar sound frequencies
2. **Oddball Detection** - Identify different sounds in a sequence
3. **Melody Memory** - Remember and recall musical sequences

### Risk Assessment
- AI-powered risk scoring (0-10 scale)
- Feature contribution analysis
- Detailed performance metrics
- Professional recommendations

### Responsive Design
- Optimized for mobile, tablet, and desktop
- Material Design 3
- Adaptive layouts

## Project Structure

```
lib/
├── main.dart                          # App entry point
├── models/
│   ├── participant_data.dart          # Data models for participant info
│   └── risk_assessment.dart           # Risk assessment models
├── providers/
│   └── assessment_provider.dart       # State management
├── screens/
│   ├── home_screen.dart               # Landing page
│   ├── participant_info_screen.dart   # Demographic input
│   ├── test_selection_screen.dart     # Test navigation
│   ├── results_screen.dart            # Results display
│   └── tests/
│       ├── tone_pair_test_screen.dart
│       ├── oddball_test_screen.dart
│       └── melody_memory_test_screen.dart
├── services/
│   └── api_service.dart               # Backend API integration
└── widgets/
    ├── risk_gauge.dart                # Risk score visualization
    └── feature_contribution_chart.dart # Feature analysis chart
```

## Setup Instructions

### Prerequisites
- Flutter SDK (3.0.0 or higher)
- Dart SDK
- Android Studio / Xcode (for mobile development)
- VS Code or Android Studio (recommended IDEs)

### Installation

1. **Install Flutter dependencies:**
   ```bash
   flutter pub get
   ```

2. **Run the app:**
   ```bash
   # For development
   flutter run
   
   # For web
   flutter run -d chrome
   
   # For specific device
   flutter devices  # List available devices
   flutter run -d <device-id>
   ```

3. **Build for production:**
   ```bash
   # Android
   flutter build apk --release
   
   # iOS
   flutter build ios --release
   
   # Web
   flutter build web --release
   ```

## Backend Integration

The app expects a backend API at `http://localhost:8000/api` with the following endpoints:

### POST /api/assess
Accepts participant data and returns risk assessment.

**Request Body:**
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
    "feature_contributions": {...},
    "heuristic_basis": {...},
    "recommended_followup": "..."
  }
}
```

### Configuring Backend URL

Edit `lib/services/api_service.dart` and update the `baseUrl`:

```dart
static const String baseUrl = 'https://your-api-domain.com/api';
```

## Mock Data

The app includes mock data for testing without a backend. If the API call fails, it will automatically use mock data to demonstrate functionality.

## Dependencies

- **provider**: State management
- **http**: API communication
- **fl_chart**: Data visualization
- **intl**: Internationalization
- **shared_preferences**: Local storage
- **audioplayers**: Audio playback (for future enhancement)

## Customization

### Colors and Theme
Edit `lib/main.dart` to customize the app theme:

```dart
theme: ThemeData(
  colorScheme: ColorScheme.fromSeed(
    seedColor: Colors.blue, // Change primary color
    brightness: Brightness.light,
  ),
  useMaterial3: true,
),
```

### Risk Score Thresholds
Edit `lib/models/risk_assessment.dart` to adjust risk levels:

```dart
String getRiskLevel() {
  if (riskScore <= 3) return 'Low Risk';
  if (riskScore <= 6) return 'Moderate Risk';
  if (riskScore <= 8) return 'High Risk';
  return 'Very High Risk';
}
```

### Test Parameters
Modify test trials in each test screen:
- `lib/screens/tests/tone_pair_test_screen.dart`
- `lib/screens/tests/oddball_test_screen.dart`
- `lib/screens/tests/melody_memory_test_screen.dart`

## Testing

Run tests with:
```bash
flutter test
```

## Performance Optimization

- Images and assets are optimized for web and mobile
- Lazy loading for heavy widgets
- Efficient state management with Provider
- Responsive layouts using LayoutBuilder

## Accessibility

- Semantic labels for screen readers
- High contrast colors for visibility
- Large touch targets (minimum 48x48)
- Keyboard navigation support

## Future Enhancements

- [ ] Actual audio playback for tests
- [ ] Export results as PDF
- [ ] Multi-language support
- [ ] Offline mode with local storage
- [ ] Historical data tracking
- [ ] Comparison with normative data
- [ ] Integration with health platforms

## License

This project is for educational and research purposes.

## Support

For issues or questions, please contact the development team.
