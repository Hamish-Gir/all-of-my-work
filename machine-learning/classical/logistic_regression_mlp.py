import math
import random
import json
from pathlib import Path

random.seed(42)

X = [[0],[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]]
Y = [0,0,0,0,0,1,1,1,1,1,1]


lr = 0.1
epochs = 100000
hidden_size = 20
input_size = len(X[0])

w_hidden = [[random.uniform(-1, 1) for _ in range(input_size)] for _ in range(hidden_size)]
b_hidden = [0.0 for _ in range(hidden_size)]

w_output = [random.uniform(-1, 1) for _ in range(hidden_size)]
b_output = 0.0

# --- TRAINING LOOP ---
for epoch in range(epochs):
    for idx, x_val in enumerate(X):
        y_val = Y[idx]
        
        hidden_outputs = []
        for i in range(hidden_size):
            dot_product = 0
            for j in range(input_size):
                dot_product += w_hidden[i][j] * x_val[j]
            logit = dot_product + b_hidden[i]
            activation = 1 / (1 + math.e ** -logit)
            hidden_outputs.append(activation)
        
        output_logit = b_output
        for i in range(hidden_size):
            output_logit += w_output[i] * hidden_outputs[i]
        final_guess = 1 / (1 + math.e ** -output_logit)
        
        error = final_guess - y_val
        d_output = error * (final_guess * (1 - final_guess))
        
        d_hidden = []
        for i in range(hidden_size):
            d_h = d_output * w_output[i] * (hidden_outputs[i] * (1 - hidden_outputs[i]))
            d_hidden.append(d_h)
        
        for i in range(hidden_size):
            w_output[i] -= lr * d_output * hidden_outputs[i]
        b_output -= lr * d_output
        
        for i in range(hidden_size):
            for j in range(input_size):
                w_hidden[i][j] -= lr * d_hidden[i] * x_val[j]
            b_hidden[i] -= lr * d_hidden[i]


for idx, x_val in enumerate(X):
    hidden_outputs = []
    for i in range(hidden_size):
        dot_product = sum(w_hidden[i][j] * x_val[j] for j in range(input_size))
        hidden_outputs.append(1 / (1 + math.exp(-(dot_product + b_hidden[i]))))
    
    output_logit = b_output + sum(w_output[i] * hidden_outputs[i] for i in range(hidden_size))
    final_guess = 1 / (1 + math.exp(-output_logit))
    
    print(f"Input: {x_val} -> Target: {Y[idx]} -> Prediction: {final_guess:.4f} (Class: {1 if final_guess >= 0.5 else 0})")

weights_data = {
    "w_hidden": w_hidden,
    "b_hidden": b_hidden,
    "w_output": w_output,
    "b_output": b_output,
}

with open(Path(__file__).resolve().parent / "model_weights.json", "w") as f:
    json.dump(weights_data, f)
print("Weights saved to model_weights.json")

user_raw = input("Enter input: ").strip()
custom_x = [float(x.strip()) for x in user_raw.split(",")]

hidden_outputs = []
for i in range(hidden_size):
  dot_product = sum(w_hidden[i][j] * custom_x[j] for j in range(input_size))
  hidden_outputs.append(1 / (1 + math.exp(-(dot_product + b_hidden[i]))))

output_logit = b_output + sum(
    w_output[i] * hidden_outputs[i] for i in range(hidden_size)
)
final_guess = 1 / (1 + math.exp(-output_logit))
predicted_class = 1 if final_guess >= 0.5 else 0
print(
    f"Prediction probability: {final_guess:.4f} -> Predicted Class:"
    f" {predicted_class}"
)