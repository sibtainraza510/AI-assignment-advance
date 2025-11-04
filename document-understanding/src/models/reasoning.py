# src/models/reasoning.py
# Simple rule-based reasoning engine for invoices/resumes


def validate_invoice(fields: dict) -> dict:
# fields: {'subtotal': float, 'tax': float, 'total': float}
expected = round(fields.get('subtotal', 0) + fields.get('tax', 0), 2)
actual = round(fields.get('total', 0), 2)
decision = 'Valid' if abs(expected - actual) < 1.0 else 'Invalid'
confidence = 0.95 if decision == 'Valid' else 0.5
return {'decision': decision, 'confidence': confidence, 'expected_total': expected}




def rank_resume(scores: dict) -> list:
# scores: {'resume_id': score}
return sorted(scores.items(), key=lambda x: x[1], reverse=True)