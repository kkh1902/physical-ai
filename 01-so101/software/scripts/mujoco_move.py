"""MuJoCo 화면 속 SO-101을 코드로 움직인다.

실행: ~/mujoco-env/bin/python 01-so101/software/scripts/mujoco_move.py
"""
import time
from pathlib import Path

import mujoco
import mujoco.viewer

SCENE = Path.home() / "SO-ARM100/Simulation/SO101/scene.xml"

model = mujoco.MjModel.from_xml_path(str(SCENE))  # 로봇 설계도 읽기
data = mujoco.MjData(model)                       # 지금 자세가 담기는 곳


def move(viewer, joint, target, seconds=2):
    """관절 하나를 목표 각도(라디안)로 보낸다. 1.57이 약 90도."""
    data.actuator(joint).ctrl = target  # 손으로 막대를 끄는 것과 같은 일
    frame = 1 / 30
    for _ in range(int(seconds / frame)):
        start = time.time()
        for _ in range(int(frame / model.opt.timestep)):
            mujoco.mj_step(model, data)  # 시간을 조금 흐르게 하기
        viewer.sync()                    # 화면 새로 그리기
        time.sleep(max(0, frame - (time.time() - start)))
    print(f"{joint}: 목표 {target}, 실제 {data.joint(joint).qpos[0]:.2f}", flush=True)


with mujoco.viewer.launch_passive(model, data) as viewer:
    viewer.sync()
    time.sleep(2)  # 창이 준비되기 전에 보낸 명령은 무시될 수 있어 기다린다

    # ── 여기 순서와 숫자를 바꿔 보기 ──
    move(viewer, "shoulder_pan", 1.0)   # 옆으로 돌기
    move(viewer, "gripper", 1.5)        # 집게 벌리기
    move(viewer, "gripper", 0.0)        # 집게 닫기
    move(viewer, "shoulder_pan", 0.0)   # 제자리로

    print("끝. 창을 닫으면 종료됩니다.", flush=True)
    while viewer.is_running():
        time.sleep(0.1)
