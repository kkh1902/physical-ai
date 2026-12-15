# SO-101 시연 순서표 (원격조작)

- 목표: 리더 팔을 움직이면 팔로워 팔이 따라 한다.
- 근거: [SO-101 문서](https://huggingface.co/docs/lerobot/so101), [모방학습 튜토리얼](https://huggingface.co/docs/lerobot/il_robots) (2026-12-15 확인)
- 명령 옵션은 lerobot 0.7.1에서 인식되는 것까지 확인했다. **실물 동작은 아직 확인하지 않았다.**

## 전원부터 확인

| 팔 | 어댑터 |
|---|---|
| 리더 (사람이 잡는 팔) | 6V 3A |
| 팔로워 (따라 하는 팔) | 12V 5A |

**12V를 리더에 꽂으면 모터가 손상될 수 있다.** 어댑터에 이름표를 먼저 붙인다.

## 0. 매번 시작할 때

```bash
cd ~/dev/gihun/physical-ai
source ~/lerobot-env/bin/activate
```

팔로워를 **먼저** 꽂고 아래를 실행한 뒤, 리더를 꽂고 한 번 더 실행한다.

```bash
bash 01-so101/software/scripts/connect_usb.sh
```

나온 포트를 적는다. 꽂는 순서에 따라 바뀔 수 있으니 매번 확인한다.

```bash
FOLLOWER=/dev/ttyACM0
LEADER=/dev/ttyACM1
```

## 1. 모터 ID 설정 (처음 한 번, 조립 전)

```bash
lerobot-setup-motors --robot.type=so101_follower --robot.port=$FOLLOWER
lerobot-setup-motors --teleop.type=so101_leader --teleop.port=$LEADER
```

- 화면이 말하는 모터 **하나만** 보드에 연결하고 Enter. 그리퍼(6번)에서 시작해 1번에서 끝난다.
- Waveshare 보드는 점퍼 2개를 `B`에 둔다.
- 팔로워 모터는 모두 1/345. 리더는 아래처럼 다르다.

| 리더 모터 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 기어비 | 1/191 | 1/345 | 1/191 | 1/147 | 1/147 | 1/147 |

## 2. 조립

[공식 문서](https://huggingface.co/docs/lerobot/so101)의 Joint 1 ~ Gripper / Handle 순서대로 한다.

## 3. 캘리브레이션 (조립 후 한 번)

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=$FOLLOWER --robot.id=my_follower
lerobot-calibrate --teleop.type=so101_leader --teleop.port=$LEADER --teleop.id=my_leader
```

모든 관절을 움직일 수 있는 범위의 가운데에 두고 Enter, 그다음 관절마다 끝에서 끝까지 움직인다.

## 4. 원격조작 (시연)

시작 전에 팔로워 주변을 비우고, 두 팔을 비슷한 자세로 둔다.

```bash
lerobot-teleoperate \
    --robot.type=so101_follower --robot.port=$FOLLOWER --robot.id=my_follower \
    --teleop.type=so101_leader --teleop.port=$LEADER --teleop.id=my_leader
```

- 멈추기: `Ctrl+C`. 팔로워가 힘이 풀려 떨어질 수 있으니 손으로 받친다.
- 이상하게 움직이면 바로 팔로워 전원을 뺀다.
- `my_follower`, `my_leader` 이름은 3번과 똑같이 쓴다. 다르면 캘리브레이션을 다시 하라고 나온다.

## 화면으로 조작하기 (LeLab)

```bash
lelab --no-open
```

Windows 브라우저에서 http://127.0.0.1:8000 을 연다 (`localhost`로는 안 열렸다). 끌 때는 `Ctrl+C` 또는 `lelab --stop`.
화면이 뜨는 것까지만 확인했고, 팔 연결은 아직 확인하지 않았다.

## 안 될 때

| 증상 | 확인할 것 |
|---|---|
| 포트가 안 보임 | `connect_usb.sh` 다시 실행 |
| Permission denied | `sudo chmod 666 /dev/ttyACM*` |
| 모터를 못 찾음 | 전원, 3핀 케이블, 점퍼 `B` |
| 두 팔이 반대로 잡힘 | `FOLLOWER`, `LEADER` 값 바꾸기 |
