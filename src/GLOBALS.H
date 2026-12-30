/* global variables */

#ifdef MBBS
extern FILE* mui_cfg;
#else
extern HMCVFILE mui_cfg;
#endif

extern char* monloc;

extern struct room_buffer_struct* BUF[MAX_CHANNELS + 1];
extern struct macro_struct* macros[MAX_CHANNELS];
extern struct port_struct* PORT[MAX_CHANNELS + 1];
extern struct room_cache_struct* room_cache[MAX_ROOM_CACHE];

extern struct globals_struct* globals;
extern struct office_struct vote;
extern struct closet_struct* a_closet;
extern struct free_bag_struct* free_bags;
extern struct container_struct* a_container;
extern struct container_struct* a_bag;
extern struct guild_info_struct* guild;
extern struct pursuer_struct* pursuers;
extern struct invasion_struct* invasion;

extern struct spell_info_struct spell_info[];
extern struct stat_struct stat_level[];

extern struct charstruct a_char;
extern struct item_struct item;
extern struct item_struct new_item;
extern struct room_struct a_room;
extern struct room2_struct a_room2;
extern struct crit_struct crit;
extern struct fame_struct fame;
extern struct mon_struct a_mon;
extern struct public_post_struct file_header;
extern struct public_post_struct temp_msg;

extern char* commands[];
extern char* yn[];
extern char* userid;
extern char prompt[LINE_LEN];

extern short command;
extern short P;
extern short B;
extern short spell_type;
extern short huntress_timer;

extern char temp_userid[USERID_SIZE];
extern char word1[LINE_LEN];
extern char word2[LINE_LEN];
extern char name[LINE_LEN];
extern char str[300];

extern short file_timer;
extern MLONG last_tick;
extern short which1;
extern short which2;
extern short real_which1;
extern short real_which2;
extern short exp_mons;
extern short bp_mons;
extern short slow_mons;
extern short global_timer;
extern short context_count;
extern short my_module;
extern MLONG secs_today;
extern MLONG lsk;

extern FILE* fp_item;
extern FILE* fp_crit;
extern FILE* fp_room;
extern FILE* fp_room2;

extern short big_warrior;
extern short big_sorcerer;
extern short big_barbarian;
extern short big_thief;
extern short big_duelist;
extern short big_cleric;
extern short big_mystic;

extern char* mon_types[];
extern char* room_types[];
extern char* spec_types[];
extern char* trap_types[];
extern char* filters[];
extern char* att[];
extern char* hit[];
extern char* item_types[];
extern char* item_subtypes[];

extern char guy_screen_spec[];
extern char guy_edit_format[];
extern char mon_screen_spec[];
extern char mon_edit_format[];
extern char room_screen_spec[];
extern char room_edit_format[];
extern char item_screen_spec[];
extern char item_edit_format[];
