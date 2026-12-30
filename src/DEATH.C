#include <header.h>
#include <globals.h>

/*****************************************************************************
        user managed to buy the farm
*/
void EXPORT Got_Killed(short death_source) {
  short i;
  short statlose = numopt(STATLOSE, -32767, 32767);
  short talismans;
  short lose_str = TRUE;
  short lose_con = TRUE;
  short lose_dex = TRUE;
  short lose_int = TRUE;
  short lose_psy = TRUE;
  short my_level;

  No_Follow();
  MY_PORT->fine = 0;

  if (me.perm[DEATH_PERM]) {
    statlose = 0;
  }

  if (TYPE != ARENA || (TYPE == ARENA && death_source != MURDERED)) {
    ++MY_PORT->deaths;

    talismans = lose_items() + (5 - statlose);
    if (talismans > 5) {
      talismans = 5;
    }

    if (talismans == 5) {
      MY_PORT->death[0] = 0;
    }

    while (talismans) {
      if (RANDOM(10) == 1 && lose_str) {
        lose_str = FALSE;
        --talismans;
      } else if (RANDOM(10) == 1 && lose_con) {
        lose_con = FALSE;
        --talismans;
      } else if (RANDOM(10) == 1 && lose_dex) {
        lose_dex = FALSE;
        --talismans;
      } else if (RANDOM(10) == 1 && lose_int) {
        lose_int = FALSE;
        --talismans;
      } else if (RANDOM(10) == 1 && lose_psy) {
        lose_psy = FALSE;
        --talismans;
      }
    }
  }

  if (me.in_guild) {
    ABUF(B)->turf_change = TRUE;
    ABUF(B)->rm2.Turf_Kills[me.in_guild] = 0;

    if (MY_PORT->lucky_room) {
      ABUF(B)->rm2.last_kill = today();
    }
  }

  if (TYPE != ARENA) {
    if (lose_con) {
      --me.Con;
    }

    if (me.Int > 1 && lose_int) {
      --me.Int;
    }

    if (me.Dex > 1 && lose_dex) {
      --me.Dex;
    }

    if (me.Psy > 1 && lose_psy) {
      --me.Psy;
    }

    if (me.Str > 1 && lose_str) {
      --me.Str;
    }

    Set_Guy_Points(&me.dpts, &me.mpts, me.Str, me.Con, me.Psy, me.class);

    me.generic_exp = 0;
    me.gold = 0;
    my_level = Approximate_Level(P);

    for (i = 1; i != 14; ++i) {
      Auto_Quest(i, DEATH, my_level);
    }

    me.focus = me.lw = me.shld = me.rw = me.armor = -1;
  }

  if (MY_PORT->death[0]) {
    Write_News(MY_PORT->death);
    MY_PORT->death[0] = 0;
  }

  if (death_source == USER_DEATH) {
    prfmsg(MSG832);
  }

  if (me.Con < 2) {
    The_Big_Sleep(death_source);
  } else {
    me.location = globals->townsq;
    restore_stats(TOTAL_RESTORE);
    ABUF(B)->death_room = TRUE;
    move_me_to(me.location, CLEAR_OLD);
    MY_PORT->action_timer = globals->bashtime;
    MY_PORT->bashed = TRUE;
    MY_PORT->bashed_time = globals->bashtime / 2;

    if (death_source != USER_DEATH) {
      Send_Buf(MY_PORT->usrnum);
    }
  }
}
/*****************************************************************************
        user died the big death
*/
short EXPORT The_Big_Sleep(short death_source) {
  sprintf(str, getmsg(MSG833), me.name, me.title);

  Message(str, GLOBAL);

  if (me.guild_master) {
    Guild_Master_Died(me.name, me.in_guild);
  }

  move_me_to(0, CLEAR_OLD);

  prfmsg(MSG834);
  if (death_source != USER_DEATH) {
    prfmsg(MSG835);
    Send_Buf(MY_PORT->usrnum);
  }

  MY_PORT->big_sleep = TRUE;

  DONE;
}
