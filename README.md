# Quake 1 MW3-style rifle viewmodel mod

Mod Quake 1 thay slot nailgun bằng một súng tiểu liên tự động kiểu MW3, với viewmodel MDL nguyên bản và animation draw, fire, idle bob và reload.

## Tính năng

- Súng tiểu liên 30 viên, bắn tự động, hitscan và muzzle flash.
- Viewmodel MDL 12 frame: idle, idle bob, draw 3 frame, fire và reload 6 frame.
- Reload thủ công bằng `impulse 17`, tự reload khi hết đạn và còn reserve.
- `ammo_nails` là tổng đạn; magazine chứa tối đa 30 viên, reserve bằng `ammo_nails - mw3_magazine`.
- Âm thanh fire, reload, draw và empty được sinh bằng Python.
- Có binary riêng cho Quake 1 và LibreQuake.
- Không dùng model, texture hay âm thanh bản quyền của Call of Duty.

## Cấu trúc

- `assets/progs/progs.dat`: game logic cho Quake 1 gốc.
- `assets/progs/progs-lq1.dat`: game logic cho LibreQuake.
- `assets/progs/mw3_rifle.mdl`: viewmodel đã generate.
- `assets/mw3/`: âm thanh đã generate.
- `quakec/`: source QuakeC đầy đủ cho Quake 1 gốc.
- `librequake-qcsrc/`: source QuakeC đầy đủ cho LibreQuake.
- `qc/src/`: module rifle tham chiếu.
- `qc/INTEGRATION.md`: hướng dẫn ghép module vào source QuakeC khác.
- `tools/generate_assets.py`: sinh MDL và WAV.
- `tests/test_assets.py`: kiểm tra MDL, WAV và progs.dat.

## Cài đặt cho LibreQuake

Đường dẫn quan trọng: `progs.dat` nằm ở gốc `lq1/`, còn sound nằm trong `lq1/sound/`.

1. Backup `lq1/progs.dat` gốc.
2. Copy `assets/progs/progs-lq1.dat` vào `lq1/progs.dat`.
3. Copy `assets/progs/mw3_rifle.mdl` vào `lq1/progs/`.
4. Copy toàn bộ `assets/mw3/` vào `lq1/sound/mw3/`.
5. Chạy `bind "r" "impulse 17"` để reload.
6. Dùng impulse 4 để chọn slot nailgun đã được thay bằng rifle.

## Cài đặt cho Quake 1 gốc

Đường dẫn quan trọng: `progs.dat` nằm ở gốc `id1/`, còn sound nằm trong `id1/sound/`.

1. Backup `id1/progs.dat` gốc.
2. Copy `assets/progs/progs.dat` vào `id1/progs.dat`.
3. Copy `assets/progs/mw3_rifle.mdl` vào `id1/progs/`.
4. Copy toàn bộ `assets/mw3/` vào `id1/sound/mw3/`.
5. Chạy `bind "r" "impulse 17"` để reload.
6. Dùng impulse 4 để chọn slot nailgun đã được thay bằng rifle.

Cần các file nguyên bản của Quake 1 hoặc LibreQuake. Các file `progs.dat` chỉ chứa game logic, không gồm map, model hay sound gốc.

## Build lại

Yêu cầu FTEQCC:

```sh
make progs      # Quake 1 gốc
make progs-lq1  # LibreQuake
```

## Phát triển asset và test

Yêu cầu Python 3, không cần thư viện ngoài.

```sh
make assets
make test
```

Các frame trong MDL phải khớp với `MW3_FRAME_*` trong `qc/src/mw3_defs.qc`.

## License

`quakec/`, `librequake-qcsrc/` và các file `progs.dat` tương ứng được phân phối theo GPLv2 vì được build từ source của id Software và LibreQuake. Xem `quakec/COPYING.txt` và `librequake-qcsrc/COPYING.txt`.
