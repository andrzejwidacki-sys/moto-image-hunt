#!/usr/bin/env python3
"""Kolorowanie czarno-białych zdjęć modelem DDColor (Apache-2.0).
Użycie: run.py IN_DIR OUT_DIR WEIGHTS REPO_DIR [model_size]
Luminancja (L) zostaje z oryginału w pełnej rozdzielczości; model dopowiada tylko kanały ab."""
import sys, json, glob, os
import numpy as np, cv2, torch, torch.nn.functional as F
inp, out, weights, repo = sys.argv[1:5]
size = int(sys.argv[5]) if len(sys.argv) > 5 else 512
WP = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0   # 1 = wygaszaj barwę na bardzo jasnych (białych) obszarach
sys.path.insert(0, repo)
from basicsr.archs.ddcolor_arch import DDColor
dev = torch.device("cpu")
model = DDColor(encoder_name="convnext-l", decoder_name="MultiScaleColorDecoder", input_size=[size, size],
                num_output_channels=2, last_norm="Spectral", do_normalize=False, num_queries=100,
                num_scales=3, dec_layers=9).to(dev)
sd = torch.load(weights, map_location="cpu")
sd = sd.get("params", sd)
print("load_state_dict:", model.load_state_dict(sd, strict=False))
model.eval()
os.makedirs(out, exist_ok=True)
rep = {}
for p in sorted(glob.glob(os.path.join(inp, "*.jpg"))):
    k = os.path.splitext(os.path.basename(p))[0]
    bgr = cv2.imread(p, cv2.IMREAD_COLOR)
    h, w = bgr.shape[:2]
    f = bgr.astype(np.float32) / 255.0
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    sat = float(hsv[..., 1].mean()) / 255
    orig_l = cv2.cvtColor(f, cv2.COLOR_BGR2Lab)[:, :, :1]
    s = cv2.resize(f, (size, size))
    l = cv2.cvtColor(s, cv2.COLOR_BGR2Lab)[:, :, :1]
    gray_lab = np.concatenate((l, np.zeros_like(l), np.zeros_like(l)), axis=-1)
    gray_rgb = cv2.cvtColor(gray_lab, cv2.COLOR_LAB2RGB)
    t = torch.from_numpy(gray_rgb.transpose(2, 0, 1)).float().unsqueeze(0).to(dev)
    with torch.no_grad():
        ab = model(t).cpu()
    ab = F.interpolate(ab, size=(h, w))[0].float().numpy().transpose(1, 2, 0)
    if WP:   # biała ściana/tło zostaje białe (usuwa zielone/żółte plamy na jasnych obszarach)
        wk = np.clip((92.0 - orig_l) / 12.0, 0, 1)
        ab = ab * (1 - WP + WP * wk)
    lab = np.concatenate((orig_l, ab), axis=-1)
    res = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR), 0, 1)
    cv2.imwrite(os.path.join(out, k + ".jpg"), (res * 255).round().astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
    r = cv2.resize(res, (min(w, 700), int(h * min(w, 700) / w)))
    o = cv2.resize(f, (r.shape[1], r.shape[0]))
    cv2.imwrite(os.path.join(out, k + "_cmp.jpg"), (np.concatenate((o, r), axis=1) * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 85])
    rep[k] = {"w": w, "h": h, "orig_saturation": round(sat, 3), "colour_in_source": sat > 0.12}
    print(k, rep[k], flush=True)
json.dump(rep, open(os.path.join(out, "report.json"), "w"), indent=1)
