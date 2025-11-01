# Complete Setup Guide

This guide will walk you through setting up the Auditory Cognitive Assessment System from scratch.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Backend Setup](#backend-setup)
3. [Flutter App Setup](#flutter-app-setup)
4. [Testing](#testing)
5. [Deployment](#deployment)
6. [Troubleshooting](#troubleshooting)

## Prerequisites

### Required Software

1. **Flutter SDK** (3.0.0 or higher)
   - Download from: https://flutter.dev/docs/get-started/install
   - Add Flutter to your PATH
   - Verify installation: `flutter doctor`

2. **Python** (3.8 or higher)
   - Download from: https://www.python.org/downloads/
   - Verify installation: `python --version`

3. **Git**
   - Download from: https://git-scm.com/downloads
   - Verify installation: `git --version`

4. **Code Editor** (Choose one)
   - VS Code (Recommended): https://code.visualstudio.com/
   - Android Studio: https://developer.android.com/studio
   - IntelliJ IDEA: https://www.jetbrains.com/idea/

### Optional (for mobile development)

5. **Android Studio** (for Android development)
   - Download from: https://developer.android.com/studio
   - Install Android SDK and emulator

6. **Xcode** (for iOS development, macOS only)
   - Download from Mac App Store
   - Install iOS simulator

## Backend Setup

### Step 1: Clone or Download Project

```bash
# If using git
git clone <repository-url>
cd auditory-assessment

# Or download and extract ZIP file
```

### Step 2: Create Python Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Test Backend API

```bash
# Start the Flask API
python backend_api.py
```

You should see:
```
Starting Auditory Cognitive Assessment API...
API will be available at: http://localhost:8000
```

### Step 5: Verify API is Working

Open a new terminal and run:
```bash
python test_api.py
```

Or test manually:
```bash
curl http://localhost:8000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "2025-11-01T..."
}
```

## Flutter App Setup

### Step 1: Install Flutter Dependencies

```bash
flutter pub get
```

### Step 2: Verify Flutter Installation

```bash
flutter doctor
```

Fix any issues reported by `flutter doctor`.

### Step 3: Configure Backend URL (if needed)

If your backend is not at `localhost:8000`, edit `lib/services/api_service.dart`:

```dart
static const String baseUrl = 'http://your-backend-url:8000/api';
```

### Step 4: Run the App

#### For Web:
```bash
flutter run -d chrome
```

#### For Android Emulator:
```bash
# List available devices
flutter devices

# Run on Android emulator
flutter run -d <device-id>
```

#### For iOS Simulator (macOS only):
```bash
flutter run -d <ios-simulator-id>
```

#### For Physical Device:
```bash
# Enable USB debugging on your device
# Connect device via USB
flutter run
```

## Testing

### Backend Testing

1. **Unit Tests** (if implemented):
   ```bash
   python -m pytest tests/
   ```

2. **API Tests**:
   ```bash
   python test_api.py
   ```

3. **Manual Testing**:
   - Use Postman or curl to test endpoints
   - Import `postman_collection.json` (if available)

### Flutter Testing

1. **Run Tests**:
   ```bash
   flutter test
   ```

2. **Integration Tests**:
   ```bash
   flutter test integration_test/
   ```

3. **Manual Testing**:
   - Test on multiple screen sizes
   - Test all user flows
   - Verify responsive design

## Deployment

### Backend Deployment

#### Option 1: Heroku
```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main
```

#### Option 2: AWS EC2
1. Launch EC2 instance
2. Install Python and dependencies
3. Configure security groups (port 8000)
4. Run Flask app with gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:8000 backend_api:app
   ```

#### Option 3: Google Cloud Run
1. Create Dockerfile
2. Build and push container
3. Deploy to Cloud Run

### Flutter App Deployment

#### Android (Google Play Store)

1. **Build Release APK**:
   ```bash
   flutter build apk --release
   ```
   Output: `build/app/outputs/flutter-apk/app-release.apk`

2. **Build App Bundle** (recommended):
   ```bash
   flutter build appbundle --release
   ```
   Output: `build/app/outputs/bundle/release/app-release.aab`

3. **Upload to Google Play Console**:
   - Create app in Play Console
   - Upload AAB file
   - Complete store listing
   - Submit for review

#### iOS (App Store)

1. **Configure Xcode**:
   - Open `ios/Runner.xcworkspace` in Xcode
   - Configure signing & capabilities
   - Set bundle identifier

2. **Build Release**:
   ```bash
   flutter build ios --release
   ```

3. **Archive and Upload**:
   - Open Xcode
   - Product > Archive
   - Upload to App Store Connect
   - Submit for review

#### Web

1. **Build for Web**:
   ```bash
   flutter build web --release
   ```
   Output: `build/web/`

2. **Deploy to Hosting**:

   **Firebase Hosting**:
   ```bash
   firebase init hosting
   firebase deploy
   ```

   **Netlify**:
   - Drag and drop `build/web` folder
   - Or connect GitHub repo

   **GitHub Pages**:
   ```bash
   # Copy build/web contents to gh-pages branch
   ```

## Troubleshooting

### Common Issues

#### 1. Flutter Doctor Issues

**Problem**: Android licenses not accepted
```bash
flutter doctor --android-licenses
```

**Problem**: Xcode not configured
```bash
sudo xcode-select --switch /Applications/Xcode.app/Contents/Developer
sudo xcodebuild -runFirstLaunch
```

#### 2. Backend Issues

**Problem**: Port 8000 already in use
```bash
# Find process using port 8000
# On Windows:
netstat -ano | findstr :8000
# On macOS/Linux:
lsof -i :8000

# Kill the process or use different port
```

**Problem**: CORS errors
- Ensure `flask-cors` is installed
- Check CORS configuration in `backend_api.py`

#### 3. Flutter Build Issues

**Problem**: Gradle build fails (Android)
```bash
cd android
./gradlew clean
cd ..
flutter clean
flutter pub get
```

**Problem**: CocoaPods issues (iOS)
```bash
cd ios
pod deintegrate
pod install
cd ..
```

#### 4. API Connection Issues

**Problem**: Flutter app can't connect to backend

- **For Android Emulator**: Use `http://10.0.2.2:8000` instead of `localhost:8000`
- **For iOS Simulator**: Use `http://localhost:8000`
- **For Physical Device**: Use your computer's IP address (e.g., `http://192.168.1.100:8000`)

Update `lib/services/api_service.dart`:
```dart
static const String baseUrl = 'http://10.0.2.2:8000/api'; // Android emulator
// or
static const String baseUrl = 'http://192.168.1.100:8000/api'; // Physical device
```

### Getting Help

1. **Check Documentation**:
   - Flutter: https://flutter.dev/docs
   - Flask: https://flask.palletsprojects.com/

2. **Search Issues**:
   - GitHub Issues
   - Stack Overflow

3. **Community Support**:
   - Flutter Discord
   - Reddit r/FlutterDev

## Next Steps

After successful setup:

1. **Customize the App**:
   - Update colors and branding
   - Add your logo
   - Modify test parameters

2. **Integrate Real Audio**:
   - Generate or obtain audio files
   - Place in `assets/sounds/`
   - Update test screens to play audio

3. **Enhance Backend**:
   - Replace heuristic model with ML model
   - Add database integration
   - Implement authentication

4. **Add Features**:
   - User accounts
   - Historical data tracking
   - PDF report generation
   - Multi-language support

## Security Checklist

Before deploying to production:

- [ ] Enable HTTPS
- [ ] Implement authentication
- [ ] Add rate limiting
- [ ] Sanitize user inputs
- [ ] Encrypt sensitive data
- [ ] Set up monitoring and logging
- [ ] Configure CORS properly
- [ ] Review privacy policy
- [ ] Ensure HIPAA/GDPR compliance
- [ ] Set up backup systems

## Performance Optimization

- [ ] Enable code minification
- [ ] Optimize images and assets
- [ ] Implement caching
- [ ] Use CDN for static assets
- [ ] Monitor API response times
- [ ] Optimize database queries
- [ ] Enable gzip compression

## Maintenance

Regular tasks:

- Update dependencies: `flutter pub upgrade`, `pip install --upgrade -r requirements.txt`
- Monitor error logs
- Review user feedback
- Update documentation
- Backup data regularly
- Test on new OS versions

---

**Need Help?** Open an issue on GitHub or contact the development team.
