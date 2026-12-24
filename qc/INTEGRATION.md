# Tích hợp vào Quake 1 QuakeC

Module thay `IT_NAILGUN` bằng rifle. Các weapon khác giữ nguyên.

Bản tích hợp sau đây đã được biên dịch thử với `id-Software/quake-rerelease-qc` và FTEQCC target `q1`.

Nếu chỉ cần chạy mod, dùng `assets/progs/progs.dat` đã biên dịch và bỏ qua các bước dưới. Source đầy đủ đã tích hợp nằm trong `quakec/`.

## 1. Thêm source vào progs.src

Thêm `mw3_defs.qc` ngay sau `defs.qc`.

Thêm `mw3_rifle.qc` sau `weapons.qc`.

## 2. Precache trong worldspawn

Thêm vào `worldspawn` trong `world.qc`, sau `W_Precache();`:

```qc
MW3_RiflePrecache();
```

## 3. Equip viewmodel

Trong `W_SetCurrentAmmo` của `weapons.qc`, thay nhánh `IT_NAILGUN` bằng:

```qc
else if (self.weapon == IT_NAILGUN)
{
    MW3_RifleEquip(self);
}
```

## 4. Ngăn auto-switch khi hết magazine

Với source dùng `W_HasNoAmmo`, trong đó `TRUE` nghĩa là hết đạn, thêm ở đầu hàm:

```qc
if (self.weapon == IT_NAILGUN)
{
    if (self.currentammo)
        return FALSE;
    MW3_RifleStartReload(self);
    return TRUE;
}
```

Với source dùng `W_CheckNoAmmo`, trong đó `TRUE` nghĩa là còn đạn, thêm ở đầu hàm:

```qc
if (self.weapon == IT_NAILGUN)
{
    if (self.mw3_magazine > 0)
        return TRUE;
    MW3_RifleStartReload(self);
    return FALSE;
}
```

Nếu hàm nhận `entity targ` thay vì dùng `self`, đổi `self` thành `targ` trong khối tương ứng.

## 5. Thay nhánh bắn nailgun

Trong `W_Attack`, thay nhánh `IT_NAILGUN` bằng:

```qc
else if (self.weapon == IT_NAILGUN)
{
    MW3_RifleFire(self);
}
```

Nhánh `player_nail1()` gốc sẽ bắn spike nên phải thay. Module dùng `EF_MUZZLEFLASH` để giữ muzzle flash.

## 6. Chạy animation và nhận reload impulse

Ở đầu `W_WeaponFrame`, trước mọi early return, đặc biệt trước `if (time < self.attack_finished)`, thêm:

```qc
if (self.impulse == MW3_IMPULSE_RELOAD)
{
    MW3_RifleStartReload(self);
    self.impulse = 0;
}
MW3_RifleTick(self);
```

Giữ nguyên `ImpulseCommands()` và logic attack phía sau.

## 7. Bind reload

```text
bind "r" "impulse 17"
```

## 8. Copy asset

```text
id1/progs/mw3_rifle.mdl
id1/sound/mw3/rifle_fire.wav
id1/sound/mw3/rifle_reload.wav
id1/sound/mw3/rifle_draw.wav
id1/sound/mw3/rifle_empty.wav
```

## 9. Biên dịch

Với source tham chiếu, chạy:

```text
fteqcc64 -src /path/to/quakec -Tq1
```

Sau đó copy `progs.dat` vào `id1/progs.dat`, không copy vào `id1/progs/`.

Với LibreQuake, dùng source `librequake-qcsrc/`, build bằng `fteqcc64 librequake-qcsrc/progs.src -D__LIBREQUAKE__ -O3`, rồi copy `progs-lq1.dat` vào `lq1/progs.dat`. Sound của LibreQuake nằm trong `lq1/sound/mw3/`.
