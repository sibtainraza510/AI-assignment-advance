# src/models/train.py (abridged)
import torch
from torch.utils.data import DataLoader
from multimodal_model import MultimodalModel


def train_loop(train_dataset, val_dataset, epochs=3, lr=5e-5):
model = MultimodalModel()
model.train()
optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)


for epoch in range(epochs):
for batch in train_loader:
optimizer.zero_grad()
outputs = model(**batch)
loss = outputs.loss
loss.backward()
optimizer.step()
print(f"Epoch {epoch} done")
torch.save(model.state_dict(), 'models/multimodal_final.pt')