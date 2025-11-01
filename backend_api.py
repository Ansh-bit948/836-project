"""
Simple Flask API for Auditory Cognitive Assessment
This backend receives participant data and returns risk assessment scores.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for Flutter web app

class CognitiveAssessmentModel:
    """
    Simple heuristic model for cognitive risk assessment.
    In production, replace with trained ML model.
    """
    
    def __init__(self):
        # Feature weights (positive = increases risk, negative = decreases risk)
        self.weights = {
            'TonePair_accuracy': -2.5,
            'Oddball_accuracy': -2.0,
            'MelodyMemory_accuracy': -3.0,
            'TonePair_mean_rt_ms': 0.002,
            'Oddball_mean_rt_ms': 0.0015,
            'MelodyMemory_mean_rt_ms': 0.001,
            'age': 0.08,
            'educationYears': -0.15
        }
        
        self.baseline = 5.0  # Baseline risk score
    
    def calculate_risk_score(self, features):
        """Calculate risk score from features"""
        score = self.baseline
        contributions = {}
        
        for feature, value in features.items():
            if feature in self.weights:
                contribution = self.weights[feature] * value
                contributions[feature] = contribution
                score += contribution
        
        # Normalize to 0-10 range
        score = max(0, min(10, score))
        probability = score / 10.0
        
        return score, probability, contributions
    
    def generate_recommendations(self, risk_score, features):
        """Generate recommendations based on risk score and features"""
        recommendations = []
        
        if risk_score >= 7:
            recommendations.append("Schedule full neuropsychological evaluation immediately")
            recommendations.append("Consider referral to memory clinic")
        elif risk_score >= 5:
            recommendations.append("Schedule full neuropsychological evaluation")
            recommendations.append("Monitor cognitive function regularly")
        else:
            recommendations.append("Continue regular cognitive monitoring")
            recommendations.append("Maintain healthy lifestyle habits")
        
        # Feature-specific recommendations
        if features.get('TonePair_accuracy', 1.0) < 0.7:
            recommendations.append("Consider auditory processing evaluation")
        
        if features.get('MelodyMemory_accuracy', 1.0) < 0.6:
            recommendations.append("Consider auditory attention training tasks")
        
        if features.get('Oddball_accuracy', 1.0) < 0.7:
            recommendations.append("Evaluate attention and executive function")
        
        return "; ".join(recommendations) + "."

# Initialize model
model = CognitiveAssessmentModel()

@app.route('/api/assess', methods=['POST'])
def assess_risk():
    """
    Endpoint to assess cognitive risk from participant data
    """
    try:
        data = request.json
        
        # Extract features
        features = data.get('features', {})
        
        # Calculate risk score
        risk_score, probability, contributions = model.calculate_risk_score(features)
        
        # Generate recommendations
        recommendations = model.generate_recommendations(risk_score, features)
        
        # Prepare response
        response = {
            'risk_score_0_10': round(risk_score, 2),
            'probability': round(probability, 2),
            'details': {
                'feature_contributions': {
                    k: round(v, 3) for k, v in contributions.items()
                },
                'heuristic_basis': features,
                'recommended_followup': recommendations
            },
            'timestamp': datetime.now().isoformat(),
            'participant_id': data.get('participantId', 'unknown')
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Failed to process assessment'
        }), 400

@app.route('/api/save', methods=['POST'])
def save_assessment():
    """
    Endpoint to save assessment results
    In production, save to database
    """
    try:
        data = request.json
        
        # In production, save to database
        # For now, just acknowledge receipt
        print(f"Received assessment data for participant: {data.get('participant', {}).get('participantId')}")
        
        return jsonify({
            'success': True,
            'message': 'Assessment saved successfully'
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Failed to save assessment'
        }), 400

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/', methods=['GET'])
def index():
    """Root endpoint"""
    return jsonify({
        'name': 'Auditory Cognitive Assessment API',
        'version': '1.0.0',
        'endpoints': {
            'POST /api/assess': 'Assess cognitive risk from participant data',
            'POST /api/save': 'Save assessment results',
            'GET /api/health': 'Health check'
        }
    }), 200

if __name__ == '__main__':
    print("Starting Auditory Cognitive Assessment API...")
    print("API will be available at: http://localhost:8000")
    print("\nEndpoints:")
    print("  POST http://localhost:8000/api/assess - Assess cognitive risk")
    print("  POST http://localhost:8000/api/save - Save assessment")
    print("  GET  http://localhost:8000/api/health - Health check")
    
    app.run(host='0.0.0.0', port=8000, debug=True)
