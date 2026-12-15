"""공개 SO-101 데이터에서 에피소드 하나를 골라 관절 6개의 움직임을 그린다.

실행: python 01-so101/software/scripts/plot_joints.py
결과: outputs/joints_ep0.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # 창을 띄우지 않고 파일로 저장
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from huggingface_hub import hf_hub_download

# ── 바꿔 볼 값 ──────────────────────────────
EPISODE = 0  # 몇 번째 시범을 볼지 (0~49)
# ────────────────────────────────────────────

REPO = "lerobot/svla_so101_pickplace"
JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper"]

# 1. 관절 숫자가 든 표만 내려받는다 (0.4MB, 영상은 받지 않음)
path = hf_hub_download(REPO, "data/chunk-000/file-000.parquet", repo_type="dataset")
df = pd.read_parquet(path)

# 2. 고른 에피소드만 남긴다
ep = df[df["episode_index"] == EPISODE]
if ep.empty:
    raise SystemExit(f"에피소드 {EPISODE}이(가) 없습니다. 0~{df['episode_index'].max()} 중에서 고르세요.")

time = ep["timestamp"].to_numpy()
state = np.stack(ep["observation.state"])  # 팔의 실제 위치 (한 줄 = 한 순간, 한 칸 = 한 관절)

# 3. 관절마다 최소·최대·움직인 폭을 출력한다
print(f"에피소드 {EPISODE}: {time[-1]:.1f}초, {len(ep)}줄")
for i, name in enumerate(JOINTS):
    low, high = state[:, i].min(), state[:, i].max()
    print(f"{i + 1} {name:14s} 최소 {low:7.1f}  최대 {high:7.1f}  폭 {high - low:6.1f}")

# 4. 관절마다 한 칸씩 그래프를 그린다
fig, axes = plt.subplots(6, 1, figsize=(9, 11), sharex=True)
for i, ax in enumerate(axes):
    ax.plot(time, state[:, i])
    ax.set_title(f"{i + 1}. {JOINTS[i]}", loc="left", fontsize=10)
    ax.grid(alpha=0.3)
axes[-1].set_xlabel("time (s)")
fig.suptitle(f"Episode {EPISODE}")
fig.tight_layout()

out = Path("outputs") / f"joints_ep{EPISODE}.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=120)
print(f"저장: {out}")
