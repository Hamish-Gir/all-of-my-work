import torch
import torch.nn as nn
from pathlib import Path

torch.manual_seed(42)

X = torch.tensor([[0.0],[1.0],[2.0],[3.0],[4.0],[5.0],[6.0],[7.0],[8.0],[9.0],[10.0]])
Y = torch.tensor([[0.0],[0.0],[0.0],[0.0],[0.0],[1.0],[1.0],[1.0],[1.0],[1.0],[1.0]])

# 1. Model, Loss, Optimizer (exact match to your MSE + Sigmoid math)
model = nn.Sequential(nn.Linear(1, 20), nn.Sigmoid(), nn.Linear(20, 1), nn.Sigmoid()).to('mps')
criterion = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)

# 2. Training Loop (sample-by-sample SGD)
for epoch in range(20000):
    for x_val, y_val in zip(X, Y):
        optimizer.zero_grad()
        loss = criterion(model(x_val), y_val)
        loss.backward()
        optimizer.step()

# 3. Evaluation & Saving
with torch.no_grad():
    for x_val, y_val in zip(X, Y):
        pred = model(x_val).item()
        print(f"Input: {x_val.tolist()} -> Target: {int(y_val.item())} -> Prediction: {pred:.4f} (Class: {int(pred >= 0.5)})")

torch.save(model.state_dict(), Path(__file__).resolve().parent / "model_weights.pth")

# 4. Interactive Inference
custom_x = torch.tensor([float(x.strip()) for x in input("Enter input: ").split(",")])
with torch.no_grad():
    pred = model(custom_x).item()
    print(f"Prediction probability: {pred:.4f} -> Predicted Class: {int(pred >= 0.5)}")