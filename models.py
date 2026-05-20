import numpy as np
from collections import Counter

# ----------------------------
# Utility
# ----------------------------
def entropy(y):
    counts = np.array(list(Counter(y).values()))
    probs = counts / len(y)
    return -np.sum(probs * np.log2(probs + 1e-15))


class Node:
    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value

    def is_leaf(self):
        return self.value is not None


class DecisionTree:
    def __init__(self, max_depth=15, n_feats=6):
        self.max_depth = max_depth
        self.n_feats = n_feats
        self.root = None

    def fit(self, X, y):
        self.root = self._build(X, y, depth=0)

    def _build(self, X, y, depth):
        if depth >= self.max_depth or len(np.unique(y)) == 1 or len(y) < 4:
            return Node(value=Counter(y).most_common(1)[0][0])

        best_gain = 0
        best_feat = best_thresh = None
        n_features = X.shape[1]
        feats = np.random.choice(n_features, min(self.n_feats, n_features), replace=False)

        for f in feats:
            vals = np.unique(X[:, f])[:30]
            for thresh in vals:
                left = X[:, f] <= thresh
                right = ~left

                if len(y[left]) < 2 or len(y[right]) < 2:
                    continue

                gain = entropy(y) \
                    - (len(y[left]) / len(y)) * entropy(y[left]) \
                    - (len(y[right]) / len(y)) * entropy(y[right])

                if gain > best_gain:
                    best_gain = gain
                    best_feat = f
                    best_thresh = thresh

        if best_gain == 0:
            return Node(value=Counter(y).most_common(1)[0][0])

        left_mask = X[:, best_feat] <= best_thresh

        return Node(
            best_feat,
            best_thresh,
            self._build(X[left_mask], y[left_mask], depth + 1),
            self._build(X[~left_mask], y[~left_mask], depth + 1),
        )

    def predict(self, X):
        return np.array([self._predict_one(x) for x in X])

    def _predict_one(self, x):
        node = self.root
        while not node.is_leaf():
            node = node.left if x[node.feature] <= node.threshold else node.right
        return node.value


class RandomForest:
    def __init__(self, n_trees=100):
        self.n_trees = n_trees
        self.trees = []

    def fit(self, X, y):
        print("Building Random Forest from scratch...")
        for i in range(self.n_trees):
            idx = np.random.choice(len(X), len(X), replace=True)
            tree = DecisionTree(max_depth=15, n_feats=6)
            tree.fit(X[idx], y[idx])
            self.trees.append(tree)

            if (i + 1) % 10 == 0 or i == self.n_trees - 1:
                print(f"   → Tree {i+1}/{self.n_trees} ready")

    # ORIGINAL behavior (unchanged)
    def predict(self, X):
        all_preds = np.array([tree.predict(X) for tree in self.trees])
        return np.array([Counter(col).most_common(1)[0][0] for col in all_preds.T])

    # NEW: detailed voting (used only for --exreport)
    def predict_with_votes(self, X):
        all_preds = np.array([tree.predict(X) for tree in self.trees])
        results = []

        for col in all_preds.T:
            counts = Counter(col)
            ordered = counts.most_common()

            top_label, top_votes = ordered[0]
            confidence = (top_votes / self.n_trees) * 100

            second_label = ordered[1][0] if len(ordered) > 1 else None

            results.append({
                "label": top_label,
                "confidence": round(confidence, 2),
                "second_label": second_label,
                "votes": dict(counts)
            })

        return results
