void(entity victim, entity inflictor, entity attacker, float damage) T_Damage;

void(entity client, float frame, float delay) MW3_RifleSetFrame =
{
    client.weaponmodel = "progs/mw3_rifle.mdl";
    client.weaponframe = frame;
    client.mw3_anim_time = time + delay;
};

void(entity client) MW3_RifleStartDraw =
{
    client.mw3_anim = MW3_ANIM_DRAW;
    client.mw3_anim_step = 0;
    client.mw3_reloading = 0;
    client.mw3_reload_take = 0;
    MW3_RifleSetFrame(client, MW3_FRAME_DRAW_LOW, 0.08);
    client.attack_finished = time + 0.25;
};

void(entity client) MW3_RifleStartReload =
{
    local float need;

    if (client.weapon != IT_NAILGUN)
        return;
    if (client.mw3_reloading)
        return;
    if (client.mw3_anim == MW3_ANIM_DRAW)
        return;

    need = MW3_MAG_SIZE - client.mw3_magazine;
    if (need <= 0)
        return;
    if (client.ammo_nails <= client.mw3_magazine)
    {
        sound(client, CHAN_WEAPON, "mw3/rifle_empty.wav", 1, ATTN_NORM);
        client.attack_finished = time + 0.25;
        return;
    }

    client.mw3_reload_take = need;
    if (client.ammo_nails - client.mw3_magazine < need)
        client.mw3_reload_take = client.ammo_nails - client.mw3_magazine;
    client.mw3_reloading = 1;
    client.mw3_anim = MW3_ANIM_RELOAD;
    client.mw3_anim_step = 0;
    MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_LOW, 0.15);
    client.attack_finished = time + 1.5;
    sound(client, CHAN_WEAPON, "mw3/rifle_reload.wav", 1, ATTN_NORM);
};

void(entity client) MW3_RifleFire =
{
    local vector src;
    local vector end;

    if (client.weapon != IT_NAILGUN)
        return;
    if (client.mw3_reloading || client.mw3_anim == MW3_ANIM_DRAW)
        return;
    if (time < client.attack_finished)
        return;
    if (client.mw3_magazine <= 0)
    {
        MW3_RifleStartReload(client);
        return;
    }

    client.mw3_magazine = client.mw3_magazine - 1;
    client.ammo_nails = client.ammo_nails - 1;
    client.currentammo = client.mw3_magazine;
    client.attack_finished = time + 0.1;
    client.mw3_anim = MW3_ANIM_FIRE;
    client.mw3_anim_step = 0;
    MW3_RifleSetFrame(client, MW3_FRAME_FIRE, 0.06);
    client.show_hostile = time + 1;
    client.punchangle_x = -2;

    sound(client, CHAN_WEAPON, "mw3/rifle_fire.wav", 1, ATTN_NORM);
    client.effects = client.effects | EF_MUZZLEFLASH;

    makevectors(client.v_angle);
    src = client.origin + client.view_ofs;
    end = src + v_forward * 4096;
    end = end + v_right * (random() - 0.5) * 12;
    end = end + v_up * (random() - 0.5) * 12;
    traceline(src, end, TRUE, client);
    if (trace_ent.takedamage)
        T_Damage(trace_ent, client, client, 9);
};

void(entity client) MW3_RifleEquip =
{
    if (client.weapon != IT_NAILGUN)
        return;

    if (!client.mw3_initialized)
    {
        client.mw3_initialized = 1;
        client.mw3_magazine = client.ammo_nails;
        if (client.mw3_magazine > MW3_MAG_SIZE)
            client.mw3_magazine = MW3_MAG_SIZE;
    }

    client.currentammo = client.mw3_magazine;
    client.items = client.items | IT_NAILS;
    if (client.weaponmodel != "progs/mw3_rifle.mdl")
    {
        client.weaponmodel = "progs/mw3_rifle.mdl";
        MW3_RifleStartDraw(client);
    }
};

void(entity client) MW3_RifleTick =
{
    if (client.weapon != IT_NAILGUN)
    {
        client.mw3_anim = MW3_ANIM_NONE;
        client.mw3_anim_time = 0;
        client.mw3_reloading = 0;
        client.mw3_reload_take = 0;
        return;
    }

    if (client.mw3_anim_time > 0 && time >= client.mw3_anim_time)
    {
        if (client.mw3_anim == MW3_ANIM_DRAW)
        {
            if (client.mw3_anim_step == 0)
            {
                client.mw3_anim_step = 1;
                MW3_RifleSetFrame(client, MW3_FRAME_DRAW_MID, 0.08);
            }
            else if (client.mw3_anim_step == 1)
            {
                client.mw3_anim_step = 2;
                MW3_RifleSetFrame(client, MW3_FRAME_DRAW_HIGH, 0.08);
            }
            else
            {
                client.mw3_anim = MW3_ANIM_NONE;
                client.mw3_anim_time = 0;
                client.weaponframe = MW3_FRAME_IDLE;
            }
        }
        else if (client.mw3_anim == MW3_ANIM_FIRE)
        {
            client.mw3_anim = MW3_ANIM_NONE;
            client.mw3_anim_time = 0;
            client.weaponframe = MW3_FRAME_IDLE;
        }
        else if (client.mw3_anim == MW3_ANIM_RELOAD)
        {
            if (client.mw3_anim_step == 0)
            {
                client.mw3_anim_step = 1;
                MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_TILT, 0.2);
            }
            else if (client.mw3_anim_step == 1)
            {
                client.mw3_anim_step = 2;
                MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_MAG_OUT, 0.3);
            }
            else if (client.mw3_anim_step == 2)
            {
                client.mw3_anim_step = 3;
                MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_MAG_IN, 0.3);
            }
            else if (client.mw3_anim_step == 3)
            {
                client.mw3_magazine = client.mw3_magazine + client.mw3_reload_take;
                client.currentammo = client.mw3_magazine;
                client.mw3_reload_take = 0;
                client.mw3_anim_step = 4;
                MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_BOLT, 0.3);
                sound(client, CHAN_WEAPON, "mw3/rifle_draw.wav", 1, ATTN_NORM);
            }
            else if (client.mw3_anim_step == 4)
            {
                client.mw3_anim_step = 5;
                MW3_RifleSetFrame(client, MW3_FRAME_RELOAD_HIGH, 0.2);
            }
            else
            {
                client.mw3_reloading = 0;
                client.mw3_anim = MW3_ANIM_NONE;
                client.mw3_anim_time = 0;
                client.weaponframe = MW3_FRAME_IDLE;
            }
        }
    }

    if (client.mw3_anim == MW3_ANIM_NONE)
    {
        if (client.mw3_magazine <= 0 && client.ammo_nails > 0 && !client.mw3_reloading)
        {
            MW3_RifleStartReload(client);
        }
        else if (time >= client.mw3_bob_time && (client.velocity_x != 0 || client.velocity_y != 0))
        {
            if (client.weaponframe == MW3_FRAME_IDLE)
                client.weaponframe = MW3_FRAME_IDLE_BOB;
            else
                client.weaponframe = MW3_FRAME_IDLE;
            client.mw3_bob_time = time + 0.35;
        }
        else if (client.weaponframe != MW3_FRAME_IDLE && client.weaponframe != MW3_FRAME_IDLE_BOB)
        {
            client.weaponframe = MW3_FRAME_IDLE;
        }
    }
};

void() MW3_RiflePrecache =
{
    precache_model("progs/mw3_rifle.mdl");
    precache_sound("mw3/rifle_fire.wav");
    precache_sound("mw3/rifle_reload.wav");
    precache_sound("mw3/rifle_draw.wav");
    precache_sound("mw3/rifle_empty.wav");
};
