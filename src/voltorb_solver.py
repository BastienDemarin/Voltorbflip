# voltorbflip_pytorch_gpu_optim.py
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import random
from tqdm import tqdm
from level import generate_board, generate_ints

# ====================================================
# === Configuration du périphérique ===
# ====================================================
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"✅ Utilisation du périphérique : {device}")

# ====================================================
# === Génération des données ===
# ====================================================
sample = 500_000
boards = []
ints = []

for _ in tqdm(range(sample), desc="Génération des données"):
    board, coins = generate_board(random.choice([1,2,3,4,5,6]))
    row_values, col_values, voltorb_row_count, voltorb_col_count = generate_ints(board)
    features = np.concatenate([row_values, voltorb_row_count, col_values, voltorb_col_count])
    ints.append(features)
    boards.append(board.flatten())

print("✅ Fin génération des données.")

# Conversion en tenseurs PyTorch et transfert GPU immédiat
X = torch.tensor(np.vstack(ints), dtype=torch.float32, device=device)
y = torch.tensor(np.vstack(boards), dtype=torch.float32, device=device)

# ====================================================
# === Paramètres ===
# ====================================================
input_size = 20
output_size = 25
epochs = 100
batch_size = 1024  # plus grand batch possible sur GPU
lr = 1e-3

# ====================================================
# === Modèle PyTorch ===
# ====================================================
class VoltorbNet(nn.Module):
    def __init__(self, input_size=20, output_size=25):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_size, 64),
            nn.ReLU(),
            nn.Linear(64, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, output_size)
        )

    def forward(self, x):
        return self.net(x)

model = VoltorbNet(input_size, output_size).to(device)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=lr)

# ====================================================
# === DataLoader optimisé ===
# ====================================================
dataset = torch.utils.data.TensorDataset(X, y)
loader = torch.utils.data.DataLoader(
    dataset, batch_size=batch_size, shuffle=True, pin_memory=True, num_workers=4
)

# ====================================================
# === Entraînement avec Mixed Precision et barre tqdm ===
# ====================================================
scaler = torch.cuda.amp.GradScaler()  # Mixed Precision

for epoch in range(1, epochs + 1):
    model.train()
    total_loss = 0.0
    progress_bar = tqdm(loader, desc=f"Epoch {epoch}/{epochs}", leave=False)
    for xb, yb in progress_bar:
        optimizer.zero_grad()
        with torch.cuda.amp.autocast():
            outputs = model(xb)
            loss = criterion(outputs, yb)
        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()
        total_loss += loss.item() * xb.size(0)
        progress_bar.set_postfix(loss=loss.item())
    avg_loss = total_loss / len(loader.dataset)
    print(f"Epoch {epoch}/{epochs} - Loss: {avg_loss:.6f}")

# ====================================================
# === Exemple de test ===
# ====================================================
board = np.array([
    [1, 2, 2, 1, 2],
    [0, 1, 1, 0, 1],
    [0, 1, 1, 0, 1],
    [1, 1, 0, 1, 2],
    [1, 1, 2, 0, 1]
])

row_values        = np.array([8, 3, 3, 5, 5])
voltorb_row_count = np.array([0, 2, 2, 1, 1])
col_values        = np.array([3, 6, 6, 2, 7])
voltorb_col_count = np.array([2, 0, 1, 3, 0])

X_test = np.concatenate([
    row_values,
    voltorb_row_count,
    col_values,
    voltorb_col_count
]).reshape(1, -1)

X_test_t = torch.tensor(X_test, dtype=torch.float32, device=device)

model.eval()
with torch.no_grad():
    y_pred = model(X_test_t).cpu().numpy()

pred_board = y_pred.reshape(5, 5)

print("\n=== Grille prédite ===")
print(np.round(pred_board).astype(int))
print("=== Grille réelle ===")
print(board)
