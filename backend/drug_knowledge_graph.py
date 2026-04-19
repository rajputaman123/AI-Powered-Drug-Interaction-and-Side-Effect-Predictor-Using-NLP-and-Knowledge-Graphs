import networkx as nx
import json
from drug_database import DRUG_DATABASE, INTERACTION_DATABASE

class DrugKnowledgeGraph:
    def __init__(self):
        self.graph = nx.Graph()
        self.drug_data = DRUG_DATABASE
        self.interactions = INTERACTION_DATABASE
        self._build_graph()

    def _build_graph(self):
        # Add drug nodes
        for drug_name, drug_info in self.drug_data.items():
            self.graph.add_node(
                drug_name,
                node_type='drug',
                **drug_info
            )
            # Add class nodes
            drug_class = drug_info.get('class', 'Unknown')
            if not self.graph.has_node(drug_class):
                self.graph.add_node(drug_class, node_type='class')
            self.graph.add_edge(drug_name, drug_class, relationship='belongs_to')

            # Add mechanism nodes
            mechanism = drug_info.get('mechanism', '')
            if mechanism:
                mech_node = f"MOA:{mechanism[:30]}"
                if not self.graph.has_node(mech_node):
                    self.graph.add_node(mech_node, node_type='mechanism')
                self.graph.add_edge(drug_name, mech_node, relationship='acts_via')

        # Add interaction edges
        for interaction in self.interactions:
            d1, d2 = interaction['drug1'], interaction['drug2']
            if self.graph.has_node(d1) and self.graph.has_node(d2):
                self.graph.add_edge(
                    d1, d2,
                    relationship='interacts_with',
                    severity=interaction['severity'],
                    mechanism=interaction.get('mechanism', ''),
                    description=interaction.get('description', ''),
                    recommendation=interaction.get('recommendation', '')
                )

    def search_drugs(self, query):
        results = []
        query = query.lower()
        for drug_name, info in self.drug_data.items():
            if (query in drug_name.lower() or
                query in info.get('generic_name', '').lower() or
                any(query in alias.lower() for alias in info.get('aliases', []))):
                results.append({
                    'name': drug_name,
                    'generic_name': info.get('generic_name', drug_name),
                    'class': info.get('class', ''),
                    'description': info.get('description', '')
                })
        return results[:10]

    def get_all_drugs(self):
        return [
            {
                'name': name,
                'generic_name': info.get('generic_name', name),
                'class': info.get('class', ''),
            }
            for name, info in self.drug_data.items()
        ]

    def get_drug_info(self, drug_name):
        drug_name = drug_name.title()
        info = self.drug_data.get(drug_name)
        if not info:
            # Try case-insensitive
            for k, v in self.drug_data.items():
                if k.lower() == drug_name.lower():
                    info = v
                    drug_name = k
                    break
        if not info:
            return None
        return {'name': drug_name, **info}

    def get_interactions_between(self, drug1, drug2):
        drug1 = drug1.title()
        drug2 = drug2.title()
        if self.graph.has_edge(drug1, drug2):
            edge_data = self.graph.get_edge_data(drug1, drug2)
            if edge_data.get('relationship') == 'interacts_with':
                return edge_data
        return None

    def get_all_interactions_for_drug(self, drug_name):
        drug_name = drug_name.title()
        interactions = []
        if not self.graph.has_node(drug_name):
            return interactions
        for neighbor in self.graph.neighbors(drug_name):
            edge = self.graph.get_edge_data(drug_name, neighbor)
            if edge and edge.get('relationship') == 'interacts_with':
                interactions.append({
                    'drug': neighbor,
                    **edge
                })
        return interactions

    def get_graph_visualization_data(self, drugs):
        drugs = [d.title() for d in drugs]
        nodes = []
        edges = []
        seen_nodes = set()

        for drug in drugs:
            if drug not in seen_nodes and drug in self.drug_data:
                nodes.append({
                    'id': drug,
                    'label': drug,
                    'type': 'drug',
                    'class': self.drug_data[drug].get('class', ''),
                    'color': self._get_color_for_class(self.drug_data[drug].get('class', ''))
                })
                seen_nodes.add(drug)

        # Add interaction edges between selected drugs
        for i in range(len(drugs)):
            for j in range(i+1, len(drugs)):
                interaction = self.get_interactions_between(drugs[i], drugs[j])
                if interaction:
                    edges.append({
                        'source': drugs[i],
                        'target': drugs[j],
                        'severity': interaction.get('severity', 'unknown'),
                        'description': interaction.get('description', ''),
                        'color': self._get_severity_color(interaction.get('severity', ''))
                    })
                else:
                    edges.append({
                        'source': drugs[i],
                        'target': drugs[j],
                        'severity': 'none',
                        'description': 'No known interaction',
                        'color': '#22c55e'
                    })

        return {'nodes': nodes, 'edges': edges}

    def _get_color_for_class(self, drug_class):
        colors = {
            'Anticoagulant': '#f59e0b',
            'NSAID': '#ef4444',
            'Antibiotic': '#3b82f6',
            'Antidepressant': '#8b5cf6',
            'Antihypertensive': '#06b6d4',
            'Antidiabetic': '#10b981',
            'Statin': '#f97316',
            'Opioid': '#dc2626',
            'Benzodiazepine': '#7c3aed',
            'Antihistamine': '#0ea5e9',
        }
        return colors.get(drug_class, '#6b7280')

    def _get_severity_color(self, severity):
        return {
            'major': '#dc2626',
            'moderate': '#f59e0b',
            'minor': '#22c55e',
            'contraindicated': '#7f1d1d',
        }.get(severity, '#6b7280')
