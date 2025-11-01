# System Architecture

## Overview

The Auditory Cognitive Assessment System follows a client-server architecture with a Flutter frontend and Python Flask backend.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
│                      (Flutter App)                           │
├─────────────────────────────────────────────────────────────┤
│  Home Screen  │  Info Screen  │  Tests  │  Results Screen   │
└────────┬────────────────┬────────────┬──────────────────────┘
         │                │            │
         ▼                ▼            ▼
┌─────────────────────────────────────────────────────────────┐
│                   State Management Layer                     │
│                   (Provider Pattern)                         │
├─────────────────────────────────────────────────────────────┤
│              AssessmentProvider                              │
│  - Participant Data  - Test Results  - Risk Assessment      │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Service Layer                             │
│                    (API Service)                             │
├─────────────────────────────────────────────────────────────┤
│  HTTP Client  │  JSON Serialization  │  Error Handling      │
└────────┬────────────────────────────────────────────────────┘
         │
         │ HTTP/JSON
         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend API Layer                         │
│                    (Flask REST API)                          │
├─────────────────────────────────────────────────────────────┤
│  /api/assess  │  /api/save  │  /api/health                  │
└────────┬────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────┐
│                   Business Logic Layer                       │
│              (Risk Assessment Model)                         │
├─────────────────────────────────────────────────────────────┤
│  Feature Weighting  │  Score Calculation  │  Recommendations │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### Frontend (Flutter)

#### Presentation Layer
- **Screens**: UI components for user interaction
- **Widgets**: Reusable UI elements
- **Responsive Design**: Adapts to screen sizes

#### Business Logic Layer
- **Providers**: State management
- **Models**: Data structures
- **Services**: External communication

### Backend (Python Flask)

#### API Layer
- **Routes**: Endpoint definitions
- **Request Handling**: Input validation
- **Response Formatting**: JSON serialization

#### Model Layer
- **Risk Calculation**: Scoring algorithm
- **Feature Processing**: Data transformation
- **Recommendation Engine**: Clinical guidance

## Data Flow Diagram

```
User Action
    │
    ▼
┌─────────────┐
│   Screen    │ ◄─── User Input
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Provider   │ ◄─── State Update
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ API Service │ ◄─── HTTP Request
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Flask API   │ ◄─── Process Request
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    Model    │ ◄─── Calculate Risk
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Response   │ ◄─── Return JSON
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Results   │ ◄─── Display to User
└─────────────┘
```

## Technology Stack

### Frontend
- **Framework**: Flutter 3.0+
- **Language**: Dart
- **State**: Provider
- **HTTP**: http package
- **Charts**: fl_chart

### Backend
- **Framework**: Flask 3.0
- **Language**: Python 3.8+
- **CORS**: flask-cors
- **Math**: NumPy

## Design Patterns

### Frontend Patterns
1. **Provider Pattern**: State management
2. **Repository Pattern**: Data access
3. **Factory Pattern**: Model creation
4. **Observer Pattern**: State updates

### Backend Patterns
1. **MVC Pattern**: Model-View-Controller
2. **Strategy Pattern**: Risk calculation
3. **Factory Pattern**: Response creation

## Security Architecture

```
┌─────────────────────────────────────────┐
│          Security Layers                │
├─────────────────────────────────────────┤
│  1. Input Validation                    │
│  2. CORS Configuration                  │
│  3. HTTPS/TLS (Production)              │
│  4. Authentication (To be added)        │
│  5. Rate Limiting (To be added)         │
│  6. Data Encryption (To be added)       │
└─────────────────────────────────────────┘
```

## Deployment Architecture

### Development
```
Developer Machine
├── Flutter App (localhost:port)
└── Flask API (localhost:8000)
```

### Production
```
┌──────────────────────────────────────────┐
│           Load Balancer                  │
└────────┬─────────────────────────────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌────────┐
│ Web    │ │ API    │
│ Server │ │ Server │
└────────┘ └────────┘
```

## Scalability Considerations

### Horizontal Scaling
- Multiple API server instances
- Load balancing
- Stateless design

### Vertical Scaling
- Increased server resources
- Database optimization
- Caching strategies

## Performance Optimization

### Frontend
- Lazy loading
- Widget caching
- Efficient rebuilds
- Image optimization

### Backend
- Response caching
- Database indexing
- Query optimization
- Connection pooling

---

**Version**: 1.0.0  
**Last Updated**: November 1, 2025
