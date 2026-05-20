import pandas as pd
import pickle

from models import RandomForest

# ----------------------------
# Train / Save / Load model
# ----------------------------
def train_and_save_model(csv_path, model_path, n_trees=100):

    print("Loading dataset from:", csv_path)

    df = pd.read_csv(csv_path)

    cols = [
    'brightness_avg', 'brightness_std', 'hist_entropy', 'edge_density',
    'optical_flow_mag', 'frame_diff', 'texture_normalized', 'saturation_avg'
]


    X = df[cols].values.astype(float)
    y = df['label'].values

    model = RandomForest(n_trees=n_trees)
    model.fit(X, y)

    with open(model_path, "wb") as f:
        pickle.dump(model, f)

    print(f"Model trained and saved to: {model_path}")

    return model


def load_model(model_path):

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    print(f"Model loaded from: {model_path}")

    return model
