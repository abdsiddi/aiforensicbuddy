import pickle
from collections import Counter, defaultdict
from datetime import datetime

# ==================================================
# CONFIG
# ==================================================
MODEL_PATH = "rf_cctv_model.pkl"
REPORT_PATH = "rf_explanation_report.txt"

FEATURE_NAMES = [
    "brightness_avg",
    "brightness_std",
    "hist_entropy",
    "edge_density",
    "optical_flow_mag",
    "frame_diff",
    "texture_normalized",
    "saturation_avg"
]

MAX_TREE_DEPTH_PRINT = 4
MAX_TREES_PRINT = 5
MAX_RULES_PER_LABEL = 5

# Example NORMALIZED feature vector
# (order MUST match FEATURE_NAMES)
SAMPLE = [
    120.5,     # brightness_avg
    32.1,      # brightness_std
    4.0,       # hist_entropy
    0.015,     # edge_density (0–1)
    0.82,      # optical_flow_mag
    11.5,      # frame_diff
    0.0042,    # texture_normalized
    108.0      # saturation_avg
]

# ==================================================
# LOAD MODEL
# ==================================================
with open(MODEL_PATH, "rb") as f:
    rf = pickle.load(f)

# ==================================================
# HELPERS
# ==================================================
def write(line=""):
    report.write(line + "\n")

def print_tree(node, depth=0):
    if depth > MAX_TREE_DEPTH_PRINT:
        write("  " * depth + "... (depth limit)")
        return

    if node.is_leaf():
        write("  " * depth + f"LEAF → predict = {node.value}")
        return

    fname = FEATURE_NAMES[node.feature]
    thresh = node.threshold

    write("  " * depth + f"IF {fname} <= {thresh:.6f}:")
    print_tree(node.left, depth + 1)

    write("  " * depth + f"ELSE ({fname} > {thresh:.6f}):")
    print_tree(node.right, depth + 1)

def explain_sample(tree, x):
    node = tree.root
    path = []

    while not node.is_leaf():
        fname = FEATURE_NAMES[node.feature]
        thresh = node.threshold
        val = x[node.feature]

        if val <= thresh:
            path.append(f"{fname} ({val:.5f}) <= {thresh:.5f}")
            node = node.left
        else:
            path.append(f"{fname} ({val:.5f}) > {thresh:.5f}")
            node = node.right

    return path, node.value

# ==================================================
# FEATURE USAGE ANALYSIS
# ==================================================
feature_usage = defaultdict(int)

def collect_features(node):
    if node.is_leaf():
        return
    feature_usage[FEATURE_NAMES[node.feature]] += 1
    collect_features(node.left)
    collect_features(node.right)

for tree in rf.trees:
    collect_features(tree.root)

# ==================================================
# LABEL RULE MINING
# ==================================================
label_rules = defaultdict(list)

def collect_rules(node, path):
    if node.is_leaf():
        label_rules[node.value].append(path)
        return

    fname = FEATURE_NAMES[node.feature]
    thresh = node.threshold

    collect_rules(node.left, path + [f"{fname} <= {thresh:.5f}"])
    collect_rules(node.right, path + [f"{fname} > {thresh:.5f}"])

for tree in rf.trees:
    collect_rules(tree.root, [])

# ==================================================
# REPORT GENERATION
# ==================================================
with open(REPORT_PATH, "w", encoding="utf-8") as report:

    write("RANDOM FOREST DIAGNOSTIC EXPLANATION REPORT")
    write("=" * 60)
    write(f"Generated: {datetime.now()}")
    write("")

    write("MODEL OVERVIEW")
    write("-" * 60)
    write(f"Number of trees: {rf.n_trees}")
    write("Tree type: Custom entropy-based Decision Trees")
    write("Decision method: Majority voting")
    write("")

    write("FEATURE LIST (NORMALIZED)")
    write("-" * 60)
    for i, f in enumerate(FEATURE_NAMES):
        write(f"{i}: {f}")
    write("")

    write("FEATURE USAGE ACROSS FOREST (IMPORTANCE PROXY)")
    write("-" * 60)
    total = sum(feature_usage.values())
    for feat, count in sorted(feature_usage.items(), key=lambda x: x[1], reverse=True):
        write(f"{feat:22s} → {count:5d} uses ({count / total:.2%})")
    write("")

    write("TREE STRUCTURE SAMPLES")
    write("-" * 60)
    for i, tree in enumerate(rf.trees[:MAX_TREES_PRINT]):
        write(f"\nTREE {i+1}")
        print_tree(tree.root)

    write("\nLABEL DECISION PATTERNS (WHY LABELS OCCUR)")
    write("-" * 60)
    for label, rules in label_rules.items():
        write(f"\nLabel: {label}")
        for rule in rules[:MAX_RULES_PER_LABEL]:
            write("  Rule: " + " AND ".join(rule))

    write("\nSAMPLE PREDICTION EXPLANATION")
    write("-" * 60)
    write("Input feature vector:")
    for f, v in zip(FEATURE_NAMES, SAMPLE):
        write(f"  {f}: {v}")

    votes = []
    for tree in rf.trees:
        _, pred = explain_sample(tree, SAMPLE)
        votes.append(pred)

    vote_summary = Counter(votes)
    final_label = vote_summary.most_common(1)[0][0]

    write("\nVOTING RESULTS")
    for label, count in vote_summary.items():
        write(f"  {label}: {count} trees")

    write(f"\nFINAL DECISION: {final_label}")

    write("\nDIAGNOSTIC INTERPRETATION")
    write("-" * 60)
    write(
        "This Random Forest operates on normalized visual features, "
        "reducing camera-resolution bias. Repeated feature usage indicates "
        "strong statistical correlation rather than semantic understanding. "
        "Label decisions emerge from aggregated threshold rules learned "
        "across multiple randomized trees."
    )

print("[+] Diagnostic report generated:", REPORT_PATH)
