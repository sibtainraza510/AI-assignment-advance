# src/models/multimodal_model.py
import torch
import torch.nn as nn
from transformers import LayoutLMv3Processor, LayoutLMv3ForTokenClassification


class MultimodalModel(nn.Module):
def __init__(self, model_name='microsoft/layoutlmv3-base'):
super().__init__()
self.model = LayoutLMv3ForTokenClassification.from_pretrained(model_name, num_labels=10)


def forward(self, images, input_ids, attention_mask, bbox, labels=None):
outputs = self.model(images=images, input_ids=input_ids, attention_mask=attention_mask, bbox=bbox, labels=labels)
return outputs