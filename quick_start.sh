#!/bin/bash

# Quick Start Script for Auditory Cognitive Assessment System
# This script automates the setup process

set -e  # Exit on error

echo "=========================================="
echo "Auditory Cognitive Assessment System"
echo "Quick Start Setup"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check if Python is installed
echo "Checking prerequisites..."
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi
print_success "Python 3 is installed"

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    print_error "Flutter is not installed. Please install Flutter from https://flutter.dev"
    exit 1
fi
print_success "Flutter is installed"

echo ""
echo "=========================================="
echo "Setting up Backend API"
echo "=========================================="
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    print_info "Creating Python virtual environment..."
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_info "Virtual environment already exists"
fi

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate
print_success "Virtual environment activated"

# Install Python dependencies
print_info "Installing Python dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
print_success "Python dependencies installed"

echo ""
echo "=========================================="
echo "Setting up Flutter App"
echo "=========================================="
echo ""

# Install Flutter dependencies
print_info "Installing Flutter dependencies..."
flutter pub get > /dev/null 2>&1
print_success "Flutter dependencies installed"

# Run Flutter doctor
print_info "Running Flutter doctor..."
flutter doctor

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "To start the application:"
echo ""
echo "1. Start the Backend API:"
echo "   ${GREEN}python backend_api.py${NC}"
echo ""
echo "2. In a new terminal, start the Flutter app:"
echo "   ${GREEN}flutter run${NC}"
echo "   or for web:"
echo "   ${GREEN}flutter run -d chrome${NC}"
echo ""
echo "3. Test the API (optional):"
echo "   ${GREEN}python test_api.py${NC}"
echo ""
print_success "Setup completed successfully!"
echo ""
