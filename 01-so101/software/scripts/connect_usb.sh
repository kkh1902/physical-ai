#!/usr/bin/env bash
# Windows에 꽂은 로봇팔 보드를 WSL로 넘기고 포트 이름을 알려준다.
#
#   bash 01-so101/software/scripts/connect_usb.sh        보드를 자동으로 찾아 연결
#   bash 01-so101/software/scripts/connect_usb.sh 2-3    자동으로 못 찾을 때 BUSID 직접 지정
#
# USB를 뽑았다 꽂으면 연결이 끊기므로 다시 실행한다.
set -euo pipefail

USBIPD="${USBIPD:-/mnt/c/Program Files/usbipd-win/usbipd.exe}"
BOARD_VID="1A86"   # 서보 보드에 흔히 쓰이는 WCH USB 칩 (실물 도착 후 확인 필요)

[ -e "$USBIPD" ] || { echo "usbipd가 없습니다: $USBIPD"; exit 1; }

ports() { ls /dev/ttyACM* /dev/ttyUSB* 2>/dev/null || true; }

# "BUSID 공유여부 연결여부"를 한 줄씩 출력
find_boards() {
  "$USBIPD" state </dev/null | python3 -c '
import json, sys
vid, want = sys.argv[1], sys.argv[2]
for d in json.load(sys.stdin)["Devices"]:
    if not d["BusId"]:
        continue
    if d["BusId"] == want or (not want and f"VID_{vid}" in d["InstanceId"].upper()):
        print(d["BusId"], "yes" if d["PersistedGuid"] else "no", "yes" if d["ClientIPAddress"] else "no")
' "$BOARD_VID" "${1:-}"
}

boards="$(find_boards "${1:-}")"
if [ -z "$boards" ]; then
  echo "로봇팔 보드를 찾지 못했습니다. USB와 전원을 확인하세요."
  echo "아래 목록에 보드가 보이면 BUSID를 붙여 다시 실행하세요. 예: connect_usb.sh 2-3"
  "$USBIPD" list </dev/null
  exit 1
fi

while read -r busid shared attached; do
  if [ "$attached" = yes ]; then
    echo "[$busid] 이미 WSL에 연결됨"
    continue
  fi
  if [ "$shared" = no ]; then
    echo "[$busid] 처음 연결합니다. Windows 관리자 창에서 '예'를 눌러 주세요."
    powershell.exe -NoProfile -Command "Start-Process -Verb RunAs -Wait -FilePath '$(wslpath -w "$USBIPD")' -ArgumentList 'bind','--busid','$busid'" </dev/null
  fi
  before="$(ports)"
  "$USBIPD" attach --wsl --busid "$busid" </dev/null
  new=""
  for _ in $(seq 10); do
    new="$(comm -13 <(echo "$before") <(ports))"
    [ -n "$new" ] && break
    sleep 0.5
  done
  echo "[$busid] 연결됨 → ${new:-포트가 아직 안 보임}"
done <<< "$boards"

found="$(ports)"
[ -n "$found" ] || { echo "포트가 없습니다. 'sudo modprobe cdc_acm' 실행 후 다시 시도하세요."; exit 1; }
echo "포트 사용 권한을 엽니다 (비밀번호가 필요할 수 있음)"
# shellcheck disable=SC2086
sudo chmod 666 $found
echo "사용할 포트:"
echo "$found"
