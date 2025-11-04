# src/inference/predict.py
import torch
from models.multimodal_model import MultimodalModel
from models.reasoning import validate_invoice


model = MultimodalModel()
model.load_state_dict(torch.load('models/multimodal_final.pt'))
model.eval()




def predict_single(image_path: str, raw_text_blocks: list):
# 1. Preprocess image + OCR outputs -> processor inputs
# 2. Run model -> get entities + classification
# 3. Run reasoning on extracted fields
fields = {'subtotal': 1000.0, 'tax': 50.0, 'total': 1050.0} # placeholder
reasoning = validate_invoice(fields)
out = {
'document_type': 'invoice',
'fields_extracted': fields,
'decision': reasoning['decision'],
'confidence_score': reasoning['confidence'],
'explainability_map': 'explain/heatmap_1.png'
}
return out