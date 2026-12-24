#define MW3_MAG_SIZE 30
#define MW3_IMPULSE_RELOAD 17

#define MW3_FRAME_IDLE 0
#define MW3_FRAME_IDLE_BOB 1
#define MW3_FRAME_DRAW_LOW 2
#define MW3_FRAME_DRAW_MID 3
#define MW3_FRAME_DRAW_HIGH 4
#define MW3_FRAME_FIRE 5
#define MW3_FRAME_RELOAD_LOW 6
#define MW3_FRAME_RELOAD_TILT 7
#define MW3_FRAME_RELOAD_MAG_OUT 8
#define MW3_FRAME_RELOAD_MAG_IN 9
#define MW3_FRAME_RELOAD_BOLT 10
#define MW3_FRAME_RELOAD_HIGH 11

#define MW3_ANIM_NONE 0
#define MW3_ANIM_DRAW 1
#define MW3_ANIM_FIRE 2
#define MW3_ANIM_RELOAD 3

.float mw3_initialized;
.float mw3_magazine;
.float mw3_reload_take;
.float mw3_reloading;
.float mw3_anim;
.float mw3_anim_step;
.float mw3_anim_time;
.float mw3_bob_time;

void() MW3_RiflePrecache;
void(entity client) MW3_RifleEquip;
void(entity client) MW3_RifleTick;
void(entity client) MW3_RifleStartReload;
void(entity client) MW3_RifleFire;
