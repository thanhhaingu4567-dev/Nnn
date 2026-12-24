# Quake 1 MW3-style rifle viewmodel mod

Module QuakeC cho Quake 1 thay slot nailgun bằng một súng tiểu liên tự động kiểu MW3, với viewmodel MDL nguyên bản và animation draw, fire, idle bob và reload.

## Tính năng

- Súng tiểu liên 30 viên, bắn tự động, hitscan và muzzle flash.
- Viewmodel MDL 12 frame: idle, idle bob, draw 3 frame, fire và reload 6 frame.
- Reload thủ công bằng `impulse 17`, tự reload khi hết đạn và còn reserve.
- `ammo_nails` là tổng đạn; magazine chứa tối đa 30 viên, reserve bằng `ammo_nails - mw3_magazine`.
- Âm thanh fire, reload, draw và empty được sinh bằng Python.
- Không dùng model, texture hay âm thanh bản quyền của Call of Duty.

## Cấu trúc

- `qc/src/mw3_defs.qc`: field, frame constants và public prototypes.
- `qc/src/mw3_rifle.qc`: state machine, bắn, reload, viewmodel và precache.
- `qc/INTEGRATION.md`: các điểm ghép vào source QuakeC gốc.
- `tools/generate_assets.py`: sinh MDL và WAV.
- `assets/progs/mw3_rifle.mdl`: viewmodel đã generate.
- `assets/mw3/`: âm thanh đã generate.
- `tests/test_assets.py`: kiểm tra MDL và WAV.

Repo này chỉ chứa module source, không chứa source QuakeC gốc hoặc `progs.dat` của Quake 1. Cần source QuakeC và QuakeC compiler của bản Quake 1 đang dùng để biên dịch. Module đã được biên dịch thử thành công với `id-Software/quake-rerelease-qc` bằng FTEQCC target `q1`.

## Cài đặt nhanh

1. Đọc `qc/INTEGRATION.md` và ghép các hook vào source QuakeC.
2. Thêm `mw3_defs.qc` sau `defs.qc` trong `progs.src`.
3. Thêm `mw3_rifle.qc` sau `weapons.qc` trong `progs.src`.
4. Biên dịch `progs.dat`.
5. Copy `assets/progs/mw3_rifle.mdl` vào `id1/progs/`.
6. Copy toàn bộ `assets/mw3/` vào `id1/mw3/`.
7. Chạy `bind "r" "impulse 17"` để reload.
8. Dùng impulse 4 để chọn slot nailgun đã được thay bằng rifle.

## Phát triển asset

Yêu cầu Python 3, không cần thư viện ngoài.

```sh
make assets
make test
```

Các frame trong MDL phải khớp với `MW3_FRAME_*` trong `qc/src/mw3_defs.qc`.
