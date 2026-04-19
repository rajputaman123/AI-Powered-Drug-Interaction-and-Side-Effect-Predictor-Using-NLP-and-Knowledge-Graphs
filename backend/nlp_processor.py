import re
from drug_database import DRUG_DATABASE

class NLPProcessor:
    def __init__(self):
        self.drug_names = set()
        self.drug_aliases = {}  # alias -> canonical name

        for drug_name, info in DRUG_DATABASE.items():
            self.drug_names.add(drug_name.lower())
            self.drug_aliases[drug_name.lower()] = drug_name
            for alias in info.get('aliases', []):
                self.drug_aliases[alias.lower()] = drug_name
            for brand in info.get('brand_names', []):
                self.drug_aliases[brand.lower()] = drug_name

    def extract_drugs_from_text(self, text):
        """Extract drug names from free text (e.g., prescriptions, notes)"""
        text_lower = text.lower()
        found_drugs = []
        found_canonical = set()

        # Sort by length (longer matches first to avoid partial matches)
        sorted_aliases = sorted(self.drug_aliases.keys(), key=len, reverse=True)

        for alias in sorted_aliases:
            # Check for whole word match
            pattern = r'\b' + re.escape(alias) + r'\b'
            if re.search(pattern, text_lower):
                canonical = self.drug_aliases[alias]
                if canonical not in found_canonical:
                    found_canonical.add(canonical)
                    found_drugs.append({
                        'matched_text': alias,
                        'canonical_name': canonical,
                        'confidence': 1.0 if alias == canonical.lower() else 0.85
                    })

        # Pattern-based extraction for dosage context
        dosage_pattern = r'(\w+(?:\s+\w+)?)\s+\d+(?:\.\d+)?\s*(?:mg|mcg|g|ml|units)'
        dosage_matches = re.finditer(dosage_pattern, text_lower)
        for match in dosage_matches:
            drug_text = match.group(1).strip()
            if drug_text in self.drug_aliases:
                canonical = self.drug_aliases[drug_text]
                if canonical not in found_canonical:
                    found_canonical.add(canonical)
                    found_drugs.append({
                        'matched_text': drug_text,
                        'canonical_name': canonical,
                        'confidence': 0.90,
                        'context': 'dosage_mention'
                    })

        return {
            'extracted_drugs': found_drugs,
            'drug_names': [d['canonical_name'] for d in found_drugs],
            'input_text': text,
            'total_found': len(found_drugs)
        }

    def parse_prescription(self, text):
        """Parse a prescription and extract structured data"""
        extracted = self.extract_drugs_from_text(text)

        # Try to extract dosages
        dosages = {}
        dosage_pattern = r'(\w+(?:\s+\w+)?)\s+(\d+(?:\.\d+)?)\s*(mg|mcg|g|ml|units|tablets?|caps?)'
        for match in re.finditer(dosage_pattern, text.lower()):
            drug_text, amount, unit = match.groups()
            if drug_text in self.drug_aliases:
                canonical = self.drug_aliases[drug_text]
                dosages[canonical] = f"{amount} {unit}"

        # Extract frequency
        frequency_map = {
            'once daily': 'QD', 'twice daily': 'BID', 'twice a day': 'BID',
            'three times': 'TID', 'four times': 'QID', 'every 8 hours': 'Q8H',
            'every 12 hours': 'Q12H', 'at bedtime': 'QHS', 'prn': 'PRN',
            'as needed': 'PRN', 'od': 'QD', 'bd': 'BID', 'tds': 'TID'
        }
        frequencies = {}
        for key, value in frequency_map.items():
            if key in text.lower():
                frequencies['detected'] = f"{key} ({value})"
                break

        return {
            **extracted,
            'dosages': dosages,
            'frequencies': frequencies
        }
