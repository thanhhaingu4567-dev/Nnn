# LibreQuake QuakeC source đã tích hợp

Source này dựa trên `lavenderdotpet/LibreQuake/qcsrc` và đã ghép module rifle.

- Upstream: https://github.com/lavenderdotpet/LibreQuake
- License: GPLv2, xem `COPYING.txt`.
- Build từ thư mục gốc repo: `fteqcc64 librequake-qcsrc/progs.src -D__LIBREQUAKE__ -O3`.
- Output: `assets/progs/progs-lq1.dat`.

Cài đặt vào LibreQuake:

- Copy `progs-lq1.dat` vào `lq1/progs.dat`.
- Copy `mw3_rifle.mdl` vào `lq1/progs/`.
- Copy các WAV vào `lq1/sound/mw3/`.
