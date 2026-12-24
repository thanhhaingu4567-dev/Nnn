# Quake 1 MW3-style rifle viewmodel mod

Mod Quake 1 thay slot nailgun bằng một súng tiểu liên tự động kiểu MW3, với viewmodel MDL nguyên bản và animation draw, fire, idle bob và reload.

## Tính năng

- Súng tiểu liên 30 viên, bắn tự động, hitscan và muzzle flash.
- Viewmodel MDL 12 frame: idle, idle bob, draw 3 frame, fire và reload 6 frame.
- Reload thủ công bằng `impulse 17`, tự reload khi hết đạn và còn reserve.
- `ammo_nails` là tổng đạn; magazine chứa tối đa 30 viên, reserve bằng `ammo_nails - mw3_magazine`.
- Âm thanh fire, reload, draw và empty được sinh bằng Python.
- Đã có `progs.dat` biên dịch sẵn.
- Không dùng model, texture hay âm thanh bản quyền của Call of Duty.

## Cấu trúc

- `assets/progs/progs.dat`: game logic đã biên dịch, có thể copy vào Quake 1.
- `assets/progs/mw3_rifle.mdl`: viewmodel đã generate.
- `assets/mw3/`: âm thanh đã generate.
- `quakec/`: source QuakeC đầy đủ đã tích hợp, dùng để build lại `progs.dat`.
- `qc/src/`: module rifle tham chiếu.
- `qc/INTEGRATION.md`: hướng dẫn ghép module vào source QuakeC khác.
- `tools/generate_assets.py`: sinh MDL và WAV.
- `tests/test_assets.py`: kiểm tra MDL và WAV.

## Cài đặt nhanh

1. Backup `id1/progs/progs.dat` gốc.
2. Copy `assets/progs/progs.dat` và `assets/progs/mw3_rifle.mdl` vào `id1/progs/`.
3. Copy toàn bộ `assets/mw3/` vào `id1/mw3/`.
4. Chạy `bind "r" "impulse 17"` để reload.
5. Dùng impulse 4 để chọn slot nailgun đã được thay bằng rifle.

Cần các file nguyên bản của Quake 1. `progs.dat` chỉ chứa game logic, không gồm map, model hay sound gốc.

## Build lại progs.dat

Yêu cầu FTEQCC:

```sh
make progs
```

Hoặc chạy trực tiếp:

```sh
fteqcc64 -src quakec -Tq1
```

## Phát triển asset và test

Yêu cầu Python 3, không cần thư viện ngoài.

```sh
make assets
make test
```

Các frame trong MDL phải khớp với `MW3_FRAME_*` trong `qc/src/mw3_defs.qc`.

## License

`quakec/` và `assets/progs/progs.dat` được phân phối theo GPLv2 vì được build từ source `id-Software/quake-rerelease-qc`. Xem `quakec/COPYING.txt`.
