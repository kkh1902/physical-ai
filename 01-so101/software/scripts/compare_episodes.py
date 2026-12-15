"""시범 여러 개를 한 그래프에 겹쳐 그려 움직임이 얼마나 비슷한지 본다.

실행: python 01-so101/software/scripts/compare_episodes.py
결과: outputs/compare_episodes.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from huggingface_hub import hf_hub_download

# ── 바꿔 볼 값 ──────────────────────────────
EPISODES = [0, 10, 20, 30]  # 비교할 시범 번호 (0~49)
# ────────────────────────────────────────────

REPO = "lerobot/svla_so101_pickplace"
JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper"]

path = hf_hub_download(REPO, "data/chunk-000/file-000.parquet", repo_type="dataset")
df = pd.read_parquet(path)

fig, axes = plt.subplots(6, 1, figsize=(9, 12), sharex=True)
for number in EPISODES:
    ep = df[df["episode_index"] == number]
    time = ep["timestamp"].to_numpy()
    state = np.stack(ep["observation.state"])
    print(f"에피소드 {number:2d}: {time[-1]:4.1f}초, 집게 최대 {state[:, 5].max():.1f}, "
          f"shoulder_pan {state[:, 0].min():.1f} ~ {state[:, 0].max():.1f}")
    for i, ax in enumerate(axes):
        ax.plot(time, state[:, i], label=f"episode {number}")

for i, ax in enumerate(axes):
    ax.set_title(f"{i + 1}. {JOINTS[i]}", loc="left", fontsize=10)
    ax.grid(alpha=0.3)
axes[0].legend(ncol=4, fontsize=8)
axes[-1].set_xlabel("time (s)")
fig.tight_layout()

out = Path("outputs/compare_episodes.png")
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=110)
print(f"저장: {out}")
