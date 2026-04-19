from flask import Flask, request, jsonify
from flask_cors import CORS
from drug_knowledge_graph import DrugKnowledgeGraph
from nlp_processor import NLPProcessor
from interaction_predictor import InteractionPredictor
import json

app = Flask(__name__)
CORS(app)

# Initialize components
kg = DrugKnowledgeGraph()
nlp = NLPProcessor()
predictor = InteractionPredictor(kg)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "message": "Drug Interaction Predictor API running"})

@app.route('/api/drugs/search', methods=['GET'])
def search_drugs():
    query = request.args.get('q', '').lower()
    if not query or len(query) < 2:
        return jsonify([])
    results = kg.search_drugs(query)
    return jsonify(results)

@app.route('/api/drugs/all', methods=['GET'])
def get_all_drugs():
    drugs = kg.get_all_drugs()
    return jsonify(drugs)

@app.route('/api/interactions/check', methods=['POST'])
def check_interactions():
    data = request.get_json()
    drugs = data.get('drugs', [])
    if len(drugs) < 2:
        return jsonify({"error": "At least 2 drugs required"}), 400

    result = predictor.check_interactions(drugs)
    return jsonify(result)

@app.route('/api/drug/info', methods=['GET'])
def drug_info():
    drug_name = request.args.get('name', '')
    if not drug_name:
        return jsonify({"error": "Drug name required"}), 400
    info = kg.get_drug_info(drug_name)
    if not info:
        return jsonify({"error": "Drug not found"}), 404
    return jsonify(info)

@app.route('/api/nlp/parse', methods=['POST'])
def parse_prescription():
    data = request.get_json()
    text = data.get('text', '')
    if not text:
        return jsonify({"error": "Text required"}), 400
    extracted = nlp.extract_drugs_from_text(text)
    return jsonify(extracted)

@app.route('/api/graph/data', methods=['POST'])
def get_graph_data():
    data = request.get_json()
    drugs = data.get('drugs', [])
    graph_data = kg.get_graph_visualization_data(drugs)
    return jsonify(graph_data)

@app.route('/api/side-effects', methods=['POST'])
def get_side_effects():
    data = request.get_json()
    drugs = data.get('drugs', [])
    result = predictor.get_combined_side_effects(drugs)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
