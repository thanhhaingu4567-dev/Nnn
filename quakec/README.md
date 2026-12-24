# QuakeC source đã tích hợp

Thư mục này chứa source QuakeC đầy đủ đã ghép module rifle, dựa trên `id-Software/quake-rerelease-qc`.

- Upstream: https://github.com/id-Software/quake-rerelease-qc
- License: GPLv2, xem `COPYING.txt`.
- Build: `fteqcc64 -src quakec -Tq1` từ thư mục gốc repo.
- Output: `assets/progs/progs.dat`.

`progs.dat` chỉ chứa game logic. Cần các file nguyên bản của Quake 1 và copy thêm MDL/WAV từ `assets/`.
