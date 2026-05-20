import cv2
import numpy as np

# ----------------------------
# Feature Extraction
# ----------------------------
def extract_features_frame(frame_bgr, prev_gray=None):

    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    total_pixels = h * w

    brightness_avg = float(np.mean(gray))
    brightness_std = float(np.std(gray))

    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    hist_norm = hist / (hist.sum() + 1e-15)
    hist_entropy = float(-np.sum([p * np.log2(p + 1e-15) for p in hist_norm if p != 0]))

    edges = cv2.Canny(gray, 100, 200)
    edge_count = int(np.sum(edges > 0))
    edge_density = edge_count / total_pixels

    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    texture_score = float(laplacian.var())
    texture_normalized = texture_score / (edge_count + 1e-6)

    hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
    saturation_avg = float(np.mean(hsv[:, :, 1]))

    frame_diff = 0.0
    optical_flow_mag = 0.0

    if prev_gray is not None:
        frame_diff = float(np.mean(cv2.absdiff(gray, prev_gray)))
        try:
            flow = cv2.calcOpticalFlowFarneback(
                prev_gray, gray,
                None, 0.5, 3, 15, 3, 5, 1.2, 0
            )
            optical_flow_mag = float(
                np.mean(np.sqrt(flow[..., 0]**2 + flow[..., 1]**2))
            )
        except Exception:
            optical_flow_mag = 0.0

    return [
        brightness_avg,
        brightness_std,
        hist_entropy,
        edge_density,
        optical_flow_mag,
        frame_diff,
        texture_normalized,
        saturation_avg,
    ]

