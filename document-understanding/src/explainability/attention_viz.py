# src/explainability/attention_viz.py (sketch)
import matplotlib.pyplot as plt
import numpy as np


def draw_heatmap_on_image(image, heatmap, out_path):
plt.imshow(image)
plt.imshow(heatmap, alpha=0.5)
plt.axis('off')
plt.savefig(out_path, bbox_inches='tight')