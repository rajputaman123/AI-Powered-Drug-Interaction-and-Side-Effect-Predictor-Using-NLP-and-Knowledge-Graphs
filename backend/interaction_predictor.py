from itertools import combinations

class InteractionPredictor:
    def __init__(self, knowledge_graph):
        self.kg = knowledge_graph

    def check_interactions(self, drugs):
        """Check all pairwise interactions between a list of drugs"""
        drugs = [d.title() for d in drugs]
        interactions = []
        no_interaction_pairs = []
        unknown_drugs = []

        # Validate drugs exist
        for drug in drugs:
            if not self.kg.get_drug_info(drug):
                unknown_drugs.append(drug)

        # Check all pairs
        for drug1, drug2 in combinations(drugs, 2):
            interaction = self.kg.get_interactions_between(drug1, drug2)
            if interaction:
                interactions.append({
                    'drug1': drug1,
                    'drug2': drug2,
                    'severity': interaction.get('severity', 'unknown'),
                    'mechanism': interaction.get('mechanism', ''),
                    'description': interaction.get('description', ''),
                    'recommendation': interaction.get('recommendation', ''),
                    'clinical_significance': interaction.get('clinical_significance', '')
                })
            else:
                no_interaction_pairs.append({
                    'drug1': drug1,
                    'drug2': drug2,
                    'severity': 'none',
                    'description': 'No known significant interaction in database'
                })

        # Overall risk assessment
        risk_level = self._calculate_overall_risk(interactions)

        return {
            'drugs_checked': drugs,
            'interactions_found': interactions,
            'no_interaction_pairs': no_interaction_pairs,
            'unknown_drugs': unknown_drugs,
            'total_interactions': len(interactions),
            'overall_risk': risk_level,
            'summary': self._generate_summary(interactions, risk_level),
            'recommendations': self._generate_recommendations(interactions, drugs)
        }

    def _calculate_overall_risk(self, interactions):
        if not interactions:
            return 'low'
        severity_scores = {'contraindicated': 4, 'major': 3, 'moderate': 2, 'minor': 1, 'none': 0}
        max_severity = max(
            severity_scores.get(i['severity'], 0) for i in interactions
        )
        if max_severity >= 3:
            return 'high'
        elif max_severity == 2:
            return 'medium'
        elif max_severity == 1:
            return 'low'
        return 'none'

    def _generate_summary(self, interactions, risk_level):
        if not interactions:
            return "No significant drug interactions found between the selected medications."

        major = [i for i in interactions if i['severity'] in ('major', 'contraindicated')]
        moderate = [i for i in interactions if i['severity'] == 'moderate']
        minor = [i for i in interactions if i['severity'] == 'minor']

        parts = []
        if major:
            parts.append(f"⚠️ {len(major)} major/contraindicated interaction(s) requiring immediate attention")
        if moderate:
            parts.append(f"🟡 {len(moderate)} moderate interaction(s) requiring monitoring")
        if minor:
            parts.append(f"🟢 {len(minor)} minor interaction(s)")

        return ". ".join(parts) + "."

    def _generate_recommendations(self, interactions, drugs):
        recommendations = []

        major_interactions = [i for i in interactions if i['severity'] in ('major', 'contraindicated')]
        if major_interactions:
            recommendations.append({
                'priority': 'urgent',
                'text': 'Consult prescribing physician immediately about major drug interactions before administering medications.'
            })

        # Check for common dangerous combos
        drug_set = set(d.lower() for d in drugs)
        if 'sertraline' in drug_set and 'tramadol' in drug_set:
            recommendations.append({
                'priority': 'urgent',
                'text': 'Serotonin syndrome risk: Monitor for agitation, tremor, hyperthermia, and rapid heart rate.'
            })

        if any(d in drug_set for d in ['diazepam', 'tramadol']) and len(drug_set) >= 2:
            recommendations.append({
                'priority': 'high',
                'text': 'CNS depressant combination: Avoid alcohol and other sedatives. Do not drive or operate machinery.'
            })

        if 'warfarin' in drug_set:
            recommendations.append({
                'priority': 'high',
                'text': 'Patient on warfarin: Monitor INR regularly. Report unusual bruising or bleeding immediately.'
            })

        recommendations.append({
            'priority': 'general',
            'text': 'Always inform all healthcare providers about all medications, supplements, and herbal products being taken.'
        })

        recommendations.append({
            'priority': 'general',
            'text': 'This tool is for informational purposes only. Always consult a licensed pharmacist or physician for clinical decisions.'
        })

        return recommendations

    def get_combined_side_effects(self, drugs):
        """Aggregate side effects from all drugs"""
        drugs = [d.title() for d in drugs]
        all_side_effects = []
        drug_side_effects = {}

        for drug in drugs:
            info = self.kg.get_drug_info(drug)
            if info:
                effects = info.get('side_effects', [])
                drug_side_effects[drug] = effects
                for effect in effects:
                    all_side_effects.append({
                        **effect,
                        'drug': drug
                    })

        # Group by severity
        by_severity = {}
        for effect in all_side_effects:
            sev = effect.get('severity', 'unknown')
            if sev not in by_severity:
                by_severity[sev] = []
            by_severity[sev].append(effect)

        return {
            'by_drug': drug_side_effects,
            'by_severity': by_severity,
            'total_effects': len(all_side_effects)
        }
