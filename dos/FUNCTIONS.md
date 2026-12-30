# Functions and their addresses in the original DLL

This list gives, for each of the 525 functions of the source, the place of its code in the original
`MUICHAOS.DLL`: the code segment, a colon, and the offset in that segment, both in hexadecimal
(`2:0491` is offset 0491 of code segment 2). Use it to find a function in the original file or in
its link map. The names are the source's own, in the spelling the source uses; a "yes" in the
last column marks the 140 functions that the DLL exports (the DLL's table spells them in capitals).
The files are listed in the order the original links them; three files share a code segment with a
neighbour (`BANK.C` and `HELP.C` in segment 4; `GCOMBAT.C`, `MACROS.C` and `DEATH.C` in segment 17),
and the offsets of the later ones continue after the earlier file's code.

## MAJOR.C (27 functions)

| Address | Function | Exported |
|---|---|---|
| 2:0000 | `init__muichaos` | yes |
| 2:0491 | `chaos_login` | yes |
| 2:051C | `chaos_status` | yes |
| 2:07B0 | `Greet_User` |  |
| 2:10A3 | `chaos_input` | yes |
| 2:50CE | `chaos_hup` |  |
| 2:5162 | `chaos_clean` |  |
| 2:528C | `chaos_delete` |  |
| 2:52C4 | `Remove_User` |  |
| 2:53DB | `chaos_shutdown` |  |
| 2:5536 | `Unique_Check` |  |
| 2:59BC | `Newday` |  |
| 2:605E | `New_Guy` |  |
| 2:62CA | `escape_key` |  |
| 2:66FD | `Set_Globals` |  |
| 2:8371 | `Check_Validus` |  |
| 2:8B3C | `Download_Handler` |  |
| 2:8C77 | `Main_Menu` |  |
| 2:8CEC | `NOTIFY` |  |
| 2:8D4A | `Set_Class` |  |
| 2:8EE0 | `Set_Race` |  |
| 2:8FDB | `tvar_socblurb` | yes |
| 2:902B | `tvar_socver` | yes |
| 2:9038 | `Suicide` | yes |
| 2:924F | `Switch` | yes |
| 2:96B9 | `Outlaw` | yes |
| 2:97BD | `Change_Name_Title` | yes |

## MERC.C (10 functions)

| Address | Function | Exported |
|---|---|---|
| 3:0000 | `Sell` | yes |
| 3:0CC3 | `Guild_Sell` | yes |
| 3:12BF | `Buy` | yes |
| 3:17EF | `Guild_Buy` | yes |
| 3:1D33 | `Catalog` | yes |
| 3:211D | `Guild_Catalog` | yes |
| 3:2314 | `Read_Catalog` | yes |
| 3:24B6 | `Write_Catalog` | yes |
| 3:255C | `Read_Guild_Catalog` | yes |
| 3:2625 | `Write_Guild_Catalog` | yes |

## BANK.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 4:0000 | `Bank_Deposit` | yes |
| 4:0125 | `Guild_Deposit` | yes |
| 4:031E | `Bank_Withdrawl` | yes |
| 4:058F | `Guild_Withdrawl` | yes |
| 4:0888 | `Transfer_Funds` | yes |
| 4:0E67 | `Transfer_To_Guild` | yes |

## HELP.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 4:10E2 | `help` |  |
| 4:13CD | `help_command` |  |
| 4:1577 | `command_sort` |  |
| 4:16BA | `help_commands` |  |
| 4:1927 | `Spell_Help` |  |
| 4:1A7C | `Class_Help` |  |

## MAIL.C (12 functions)

| Address | Function | Exported |
|---|---|---|
| 5:0000 | `Mail_Menu` | yes |
| 5:0245 | `Put_Public_Message` | yes |
| 5:05CA | `Post_Forum` | yes |
| 5:0A93 | `Post` | yes |
| 5:0F60 | `Check_Mail` | yes |
| 5:12A4 | `New_Mail_Check` | yes |
| 5:132F | `Erase_Mail` | yes |
| 5:137A | `Check_Public` | yes |
| 5:187B | `Check_Guild_Forum` | yes |
| 5:1DEC | `New_Public` | yes |
| 5:1ED3 | `New_Guild_Messages` | yes |
| 5:1FF6 | `Censor` | yes |

## OFFICES.C (16 functions)

| Address | Function | Exported |
|---|---|---|
| 6:0000 | `Office_Menu` | yes |
| 6:05A6 | `Reset_Vote_Minutes` |  |
| 6:06E4 | `Impeach` |  |
| 6:0A24 | `Abdicate` |  |
| 6:0C2B | `Resign_Office` |  |
| 6:0EF8 | `Erase_Votes` |  |
| 6:109B | `Display_My_Votes` |  |
| 6:128B | `Cast_Vote` |  |
| 6:18CB | `Display_Offices` |  |
| 6:1D4A | `Init_Offices` |  |
| 6:1E26 | `Vote_Check` |  |
| 6:2422 | `Parole` |  |
| 6:2606 | `Pardon` |  |
| 6:2779 | `Penalize` | yes |
| 6:290E | `Arrest` | yes |
| 6:2C72 | `Pay_Fine` |  |

## UTIL.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 7:0000 | `Reports` | yes |
| 7:00D4 | `Room_Report` |  |
| 7:0830 | `Item_Report` |  |
| 7:09D9 | `Monster_Report` |  |
| 7:0C1F | `Write_Report_Monster` |  |
| 7:0F9D | `Write_Report_Item` | yes |

## FILEIO.C (49 functions)

| Address | Function | Exported |
|---|---|---|
| 8:0000 | `Who_Is` | yes |
| 8:0338 | `Create_New` | yes |
| 8:036B | `Print_Text_File` |  |
| 8:047E | `Init_Data_Files` |  |
| 8:0523 | `Open_Data_Files` |  |
| 8:06F5 | `Close_Data_Files` |  |
| 8:075E | `Sort_Spell_Info` |  |
| 8:145F | `Clear_Old_Characters` |  |
| 8:1693 | `Copy_Static_Data` |  |
| 8:1AE4 | `Find_A_Char` |  |
| 8:1B22 | `Add_Guy` |  |
| 8:1D7C | `Write_My_Rec` |  |
| 8:1E75 | `Write_Him` |  |
| 8:1EBA | `Find_Name_Index` |  |
| 8:1F98 | `Write_Username` |  |
| 8:20AC | `Read_A_Char` |  |
| 8:2135 | `Write_A_Char` |  |
| 8:21D2 | `List_Sysops` |  |
| 8:2287 | `Write_News` |  |
| 8:23D0 | `Init_Perm_Mon` |  |
| 8:2792 | `Init_Items` |  |
| 8:2A8C | `Init_Rooms` |  |
| 8:2F5C | `Read_Room` |  |
| 8:318F | `Write_Room` |  |
| 8:325E | `Write_Room2` |  |
| 8:332A | `Read_Item` |  |
| 8:339F | `Write_Item` |  |
| 8:3414 | `Read_Critter` |  |
| 8:348A | `Write_Critter` |  |
| 8:3504 | `Display_Obits` |  |
| 8:35AF | `Coward_Check` |  |
| 8:3888 | `Write_Coward` |  |
| 8:392D | `who` |  |
| 8:3D55 | `Poobahs` |  |
| 8:3EB2 | `Villains` |  |
| 8:3F40 | `Next_Poobah` |  |
| 8:486D | `Next_Evil` |  |
| 8:4C3C | `Init_Poobahs` |  |
| 8:4FD0 | `List_Perm_Monsters` |  |
| 8:51F5 | `List_Perm_Items` |  |
| 8:5306 | `Read_Closet` |  |
| 8:53E9 | `Write_Sticky` |  |
| 8:5A57 | `Read_Sticky` |  |
| 8:5F1A | `Old_Read_Sticky` |  |
| 8:5FF8 | `Write_Closet` |  |
| 8:6081 | `Display_Announcement` |  |
| 8:612C | `Dump_File` |  |
| 8:63B3 | `Dayfile` |  |
| 8:64A4 | `Day_Out` | yes |

## BAGS.C (14 functions)

| Address | Function | Exported |
|---|---|---|
| 9:0000 | `Open_Bag_Path` | yes |
| 9:00C9 | `Init_Free_Bag` | yes |
| 9:025E | `Find_Bag_Item` | yes |
| 9:0627 | `Lose_Bag_Item` | yes |
| 9:080D | `Put_In_Bag` | yes |
| 9:0FCF | `Get_From_Bag` | yes |
| 9:10EB | `Toss_From_Bag` | yes |
| 9:11DB | `Bag_Broke` | yes |
| 9:13B2 | `Dump_Bag` | yes |
| 9:177D | `Print_Bag_Contents` | yes |
| 9:1C66 | `Talisman_Count` | yes |
| 9:1D66 | `Weigh_Bag_Contents` | yes |
| 9:1EA3 | `Bag_Value` | yes |
| 9:1FE4 | `Kill_Container` | yes |

## CONTEXT.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 10:0000 | `Seek_Character` | yes |
| 10:0031 | `Seek_Buffer` |  |
| 10:005F | `Seek_Monster` |  |
| 10:00A2 | `Seek_Port` |  |
| 10:00D0 | `Next_User` |  |
| 10:015A | `Previous_User` | yes |

## SERVER.C (63 functions)

| Address | Function | Exported |
|---|---|---|
| 11:0000 | `Chaos_Server` | yes |
| 11:057D | `Advance_Invasion` |  |
| 11:0A13 | `Start_Invasion` |  |
| 11:1286 | `Find_Non_Town_Room` |  |
| 11:13EC | `Random_Occurances` |  |
| 11:1839 | `Elapse_Timers` |  |
| 11:18CC | `Invasion_Check` |  |
| 11:1AE6 | `Check_Rovers` |  |
| 11:1E39 | `Move_Captive` |  |
| 11:2279 | `Find_Exit` |  |
| 11:2913 | `Monster_Arrived` |  |
| 11:3032 | `Port_Check` |  |
| 11:3554 | `lose_player` |  |
| 11:395B | `heal_mon` |  |
| 11:39DE | `regen_mon_magic` |  |
| 11:3A2B | `regen_guy_magic` |  |
| 11:3A74 | `heal_guy` |  |
| 11:3AEF | `timers` |  |
| 11:4E9F | `guy_time_expired` |  |
| 11:4FB6 | `mon_time_expired` |  |
| 11:5111 | `Monster_Attack` |  |
| 11:53E1 | `Start_Attacks` |  |
| 11:5619 | `Find_Unknown_Enemies` |  |
| 11:5680 | `start_an_attack` |  |
| 11:573D | `select_attack` |  |
| 11:5CB3 | `Mon_Bashes_Guy` |  |
| 11:5FFF | `Hit_Guy` |  |
| 11:6794 | `got_drained` |  |
| 11:6821 | `do_hit_vector` |  |
| 11:68AC | `Steal` |  |
| 11:6B1F | `Monster_Casts` |  |
| 11:6B97 | `Set_Monster_Action` |  |
| 11:6C1C | `select_spell` |  |
| 11:7137 | `teleport_guy` |  |
| 11:71DE | `Defensive_Spell` |  |
| 11:76D7 | `Sandman` |  |
| 11:77BE | `Shockwaver` |  |
| 11:7B08 | `Monster_Dispels_Magic` |  |
| 11:7D4A | `Offensive_Spell` |  |
| 11:870C | `inform_defensive` |  |
| 11:874F | `Monster_Cast_Inform` |  |
| 11:87CD | `Guy_Dodged` |  |
| 11:8BC2 | `guy_died` |  |
| 11:8D89 | `Armor_Entropy` |  |
| 11:8F26 | `magnet_check` |  |
| 11:8F8C | `Scroll_Cheat_Check` |  |
| 11:903F | `Encounter` |  |
| 11:92EE | `Make_Monster` |  |
| 11:99B1 | `Server_Send` |  |
| 11:9A66 | `Server_Message` |  |
| 11:9BB5 | `flub_check` |  |
| 11:9D2E | `turf_fury_check` |  |
| 11:A058 | `Remove_Rover` |  |
| 11:A217 | `Perm_Left` |  |
| 11:A40C | `Pesterize` |  |
| 11:A449 | `Pick_It_Up` |  |
| 11:A612 | `got_poisoned` |  |
| 11:A68F | `combat_message` |  |
| 11:A943 | `wield_weps` |  |
| 11:AFB1 | `Spell_OK` |  |
| 11:B13A | `Guy_Ring_Expired` |  |
| 11:B1CC | `Guy_Becomes_Visible` |  |
| 11:B287 | `Got_Weak` | yes |

## FAME.C (7 functions)

| Address | Function | Exported |
|---|---|---|
| 12:0000 | `Edit_Fame` | yes |
| 12:00D1 | `Fame_Check` | yes |
| 12:064D | `Record_Set` |  |
| 12:06FE | `Hall_Of_Fame` |  |
| 12:0F01 | `My_Current_Fame` | yes |
| 12:1415 | `Read_Fame` |  |
| 12:147D | `Write_Fame` |  |

## TALK.C (7 functions)

| Address | Function | Exported |
|---|---|---|
| 13:0000 | `monster_talk` | yes |
| 13:0276 | `friendly_msg` |  |
| 13:02B8 | `hostile_msg` |  |
| 13:02FA | `Oracle` |  |
| 13:0609 | `Huntress` |  |
| 13:0710 | `Huntress_Quest` |  |
| 13:0830 | `New_Huntress_Quest` | yes |

## QUEST.C (11 functions)

| Address | Function | Exported |
|---|---|---|
| 14:0000 | `Train` | yes |
| 14:01B7 | `Award_Trancers` | yes |
| 14:025E | `Display_Quests` |  |
| 14:1AB5 | `Select_Quest` |  |
| 14:3AD6 | `Auto_Quest` |  |
| 14:5897 | `Thief_Robbing_Experience` |  |
| 14:5ADC | `No_Quests` |  |
| 14:5B8B | `Quest_Ops` |  |
| 14:7791 | `Give_Experience_From_Kill` |  |
| 14:7E26 | `Calc_Experience` |  |
| 14:7E99 | `Not_Enough_Gold` | yes |

## SUBS.C (60 functions)

| Address | Function | Exported |
|---|---|---|
| 15:0000 | `Monster_Name` |  |
| 15:0056 | `Menu_Notice` | yes |
| 15:024F | `findguy_or_mon` | yes |
| 15:03E1 | `find_remote_guy` |  |
| 15:04E3 | `POSNUM` |  |
| 15:050D | `Approximate_Level` | yes |
| 15:05BB | `Next_Level` |  |
| 15:06EC | `same_to` |  |
| 15:0752 | `Voting_Power` |  |
| 15:07C8 | `Has_Focus` |  |
| 15:0831 | `Money` |  |
| 15:0955 | `Titles` |  |
| 15:0B45 | `Remove_Mon` |  |
| 15:13FF | `Set_Mon_Stats` |  |
| 15:182A | `Calc_Mon_Bonus` |  |
| 15:1984 | `Calc_Player_AC` |  |
| 15:1A7A | `Create_Item` |  |
| 15:24D1 | `Weight` |  |
| 15:2769 | `Set_Guy_Points` |  |
| 15:28B3 | `Set_Mon_Points` |  |
| 15:2949 | `Compute_Bonus` |  |
| 15:2A1A | `Max_Value` |  |
| 15:2AFB | `Cat_Item` |  |
| 15:2BB7 | `Calc_Exp_Needed` |  |
| 15:2D27 | `Stat_Lev` |  |
| 15:2D88 | `find_timer` |  |
| 15:2F35 | `Find_Ring` |  |
| 15:321B | `Make_A_Timer` |  |
| 15:33CB | `Local_Psy` |  |
| 15:344C | `Morphed` |  |
| 15:36E1 | `Jailed` |  |
| 15:39FF | `Can_Attack_Guy` |  |
| 15:4059 | `Really_Brief_Userid` |  |
| 15:408A | `Brief_Userid` |  |
| 15:40BB | `cat_spec_ex` |  |
| 15:41F2 | `find_monster` |  |
| 15:460D | `find_guy` |  |
| 15:46F4 | `Set_Action_Time` |  |
| 15:4786 | `action_ok` |  |
| 15:489E | `Blocked` |  |
| 15:4BD0 | `Reveal_Me` |  |
| 15:4E8C | `Update_Perm_Mon` |  |
| 15:4F66 | `Update_Perm_Item` |  |
| 15:4FFC | `go_attack` |  |
| 15:5814 | `restore_stats` |  |
| 15:595D | `Set_Main_Prompt` |  |
| 15:5E65 | `Set_His_Prompt` |  |
| 15:6176 | `Fatigue` |  |
| 15:6367 | `RANDOM` |  |
| 15:63A7 | `LRAND` |  |
| 15:64C9 | `Room_Cover` |  |
| 15:6544 | `Misc_Checks` |  |
| 15:6973 | `Start_Mon_Name` |  |
| 15:6A91 | `Set_Mon_Name` |  |
| 15:6BAD | `Brief_Mon_Name` |  |
| 15:6C8D | `Parse_Input` |  |
| 15:6F96 | `Set_Prompt` |  |
| 15:7008 | `Set_Int` |  |
| 15:7062 | `Set_Long` |  |
| 15:70D5 | `Set_Str` | yes |

## MCOMBAT.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 16:0000 | `Drag_Mon` | yes |
| 16:02A3 | `Bash_Mon` | yes |
| 16:06BB | `Attack_Mon` |  |
| 16:0EF5 | `Monster_Wounds` |  |
| 16:0FA3 | `Killed_Mon` |  |
| 16:1B0E | `Find_Scroll` | yes |

## GCOMBAT.C (4 functions)

| Address | Function | Exported |
|---|---|---|
| 17:0000 | `Drag_Guy` | yes |
| 17:02C1 | `Bash_Guy` | yes |
| 17:0775 | `Attack_Guy` |  |
| 17:0B7C | `Killed_Guy` | yes |

## MACROS.C (6 functions)

| Address | Function | Exported |
|---|---|---|
| 17:10C0 | `Erase_Macros` | yes |
| 17:10F8 | `Macro_Check` |  |
| 17:1263 | `Set_Macro` |  |
| 17:15BF | `List_Macros` | yes |
| 17:165B | `Read_My_Macros` |  |
| 17:177F | `Write_Macros` |  |

## DEATH.C (2 functions)

| Address | Function | Exported |
|---|---|---|
| 17:1808 | `Got_Killed` | yes |
| 17:1EA1 | `The_Big_Sleep` | yes |

## MOVING.C (25 functions)

| Address | Function | Exported |
|---|---|---|
| 18:0000 | `Force_Guy_Move` | yes |
| 18:012D | `Danger_Move` | yes |
| 18:02BE | `was_pursued` |  |
| 18:05A4 | `Pursuit_Check` |  |
| 18:09FF | `No_Follow` |  |
| 18:0A56 | `Filter_Check` |  |
| 18:0FD9 | `clear_old_room` |  |
| 18:16BC | `Stop_Me_Check` |  |
| 18:18C7 | `move_me_to` |  |
| 18:2581 | `Do_Trap` |  |
| 18:2A63 | `One_Shot_Damage` |  |
| 18:2BAD | `Put_Perms_In` |  |
| 18:308D | `lose` |  |
| 18:326E | `stop_following` |  |
| 18:339B | `follow` |  |
| 18:35BA | `Flee` |  |
| 18:397A | `Go_Special` |  |
| 18:3D9B | `Set_Tracks` |  |
| 18:3ED4 | `Went_Spec` |  |
| 18:4760 | `Moving` |  |
| 18:4F44 | `Captive_Check` |  |
| 18:529C | `Do_Followers` |  |
| 18:5352 | `monsters_can_go_to` |  |
| 18:5591 | `Go_Closet` |  |
| 18:5613 | `Closet_Check` | yes |

## IPC.C (5 functions)

| Address | Function | Exported |
|---|---|---|
| 19:0000 | `Send_Buf` | yes |
| 19:0041 | `Message` | yes |
| 19:0639 | `send` | yes |
| 19:070A | `Sign_Me_On` | yes |
| 19:12F8 | `sign_me_off` | yes |

## COMMAND.C (20 functions)

| Address | Function | Exported |
|---|---|---|
| 20:0000 | `do_command` | yes |
| 20:16F4 | `Inventory_Swap` |  |
| 20:1AE4 | `Find_Stuff` |  |
| 20:2156 | `Guards` |  |
| 20:235D | `yelled` |  |
| 20:25BC | `Zap` |  |
| 20:2720 | `Suspend` |  |
| 20:28E0 | `talk` |  |
| 20:29A8 | `Set_Options` |  |
| 20:2A2F | `List_Options` |  |
| 20:2D44 | `cash_offered` |  |
| 20:2FAF | `Track` |  |
| 20:3155 | `hide` |  |
| 20:32AD | `Ignore` |  |
| 20:336F | `do_send` |  |
| 20:3ACB | `Quit` |  |
| 20:3D13 | `Search` |  |
| 20:40A2 | `Smash_Door` |  |
| 20:431B | `limbo` |  |
| 20:4566 | `Arena_Bet` | yes |

## EDIT.C (15 functions)

| Address | Function | Exported |
|---|---|---|
| 21:0000 | `GameOp_Menu` | yes |
| 21:06CA | `List_Permits` |  |
| 21:0985 | `Set_Permit` |  |
| 21:09E7 | `Edit_Store` |  |
| 21:0D8C | `Edit_Offices` |  |
| 21:11BE | `Edit_Guy` |  |
| 21:1791 | `Guy_Edit_Done` |  |
| 21:1DC9 | `Edit_Perm_Mon` |  |
| 21:201C | `Edit_Items` |  |
| 21:3098 | `Item_FSE_Done` |  |
| 21:3976 | `Edit_Monsters` |  |
| 21:43E5 | `Mon_FSE_Done` |  |
| 21:49F2 | `Room_FSE_Done` |  |
| 21:51F1 | `Mon_Edit_Done` |  |
| 21:5328 | `Edit_Room` | yes |

## COMBAT.C (14 functions)

| Address | Function | Exported |
|---|---|---|
| 22:0000 | `Perform_Attack` | yes |
| 22:06CA | `attack` | yes |
| 22:0993 | `Drag` | yes |
| 22:0FE1 | `Vector_Check` |  |
| 22:1012 | `Roll_Dice` |  |
| 22:1178 | `Entropy` |  |
| 22:162F | `Calc_Mon_AC` |  |
| 22:186C | `Flubbed` |  |
| 22:1DCE | `Instilled_Weapons` |  |
| 22:2DE1 | `Instilled_Monster_Weapons` |  |
| 22:377F | `Calc_Damage` |  |
| 22:40D0 | `Combat_Bonus` |  |
| 22:4457 | `Wep_Index` |  |
| 22:450E | `Monster_Fled` | yes |

## MAGIC.C (31 functions)

| Address | Function | Exported |
|---|---|---|
| 23:0000 | `Chant` | yes |
| 23:0186 | `Instill` |  |
| 23:0AE5 | `Trance` |  |
| 23:0C0A | `uncast_spells` |  |
| 23:0E73 | `cast` |  |
| 23:10EE | `Elicit` |  |
| 23:1198 | `Curse` |  |
| 23:19D2 | `Fear_Spell` |  |
| 23:1BA0 | `Sleep` |  |
| 23:1EDF | `Shockwave` |  |
| 23:250A | `Make_Magic` |  |
| 23:6056 | `Dispel_Magic` |  |
| 23:65C9 | `Summon` |  |
| 23:6D84 | `teleport_to` |  |
| 23:6E61 | `inform_room` |  |
| 23:6F88 | `Dodged` |  |
| 23:798D | `Bring_OK` |  |
| 23:8144 | `Seek_OK` |  |
| 23:82D2 | `Terror` |  |
| 23:836C | `visioning` |  |
| 23:8643 | `Vision_Room` |  |
| 23:8905 | `Spying` |  |
| 23:8AC7 | `revelation` |  |
| 23:8D84 | `Spying_OK` |  |
| 23:8E05 | `Healing` |  |
| 23:939C | `find_a_mon` |  |
| 23:9534 | `Go_Invisible` |  |
| 23:9681 | `Ring_Magic` |  |
| 23:9828 | `Permanant_Affect` |  |
| 23:9907 | `Affect_Expired` |  |
| 23:9AC0 | `Find_Teleport_Room` | yes |

## DISPLAY.C (37 functions)

| Address | Function | Exported |
|---|---|---|
| 24:0000 | `Current_Time` | yes |
| 24:00B4 | `Listen` |  |
| 24:049B | `Ruckus` |  |
| 24:059A | `List_Mon_Timers` |  |
| 24:06BC | `list_timers` |  |
| 24:0923 | `Stats` |  |
| 24:1558 | `Look_At_What` |  |
| 24:174E | `Look_At` |  |
| 24:1781 | `Look_At_Monster` |  |
| 24:1CBC | `Look_At_Guy` |  |
| 24:2426 | `Ignore_Status` |  |
| 24:24C0 | `where` |  |
| 24:2731 | `Display_Burden` |  |
| 24:27F2 | `Inventory` |  |
| 24:2AAA | `Guild_Balance` |  |
| 24:2B22 | `print_exit` |  |
| 24:2BEF | `Print_My_Spells` |  |
| 24:2D03 | `Print_All_Spells` |  |
| 24:2D53 | `Print_Arsh_Spells` |  |
| 24:2DF5 | `Print_Weapon_Spells` |  |
| 24:2E72 | `Health` |  |
| 24:2F27 | `level_fix` |  |
| 24:2F93 | `text_num` |  |
| 24:2FF5 | `print_room` |  |
| 24:320F | `display_attacks` |  |
| 24:32A7 | `Display_Room` |  |
| 24:381F | `Display_Items` |  |
| 24:38FC | `Display_Monsters` |  |
| 24:3B91 | `Monster_Summary` |  |
| 24:3E16 | `print_mon` |  |
| 24:3E69 | `Display_Guys` |  |
| 24:4059 | `Special_Exit` |  |
| 24:4158 | `display_ground_items` |  |
| 24:42B6 | `show_mon_equip` |  |
| 24:43E2 | `Display_Current_Bounty` |  |
| 24:471B | `FIND` |  |
| 24:478C | `FIND_MON` | yes |

## ITEMS.C (32 functions)

| Address | Function | Exported |
|---|---|---|
| 25:0000 | `Lose_Ground_Item` | yes |
| 25:014D | `Put_In_Room` | yes |
| 25:0271 | `Dump_In_Room` | yes |
| 25:0302 | `lose_items` | yes |
| 25:0560 | `find_item` | yes |
| 25:07D9 | `Calc_Weight` | yes |
| 25:092F | `Give_Me` | yes |
| 25:0AEC | `Lose_Item` | yes |
| 25:0E5B | `Set_Value` | yes |
| 25:0F84 | `Calc_Val` | yes |
| 25:112F | `steal_item` | yes |
| 25:125B | `rob_guy` | yes |
| 25:1614 | `rob_monster` | yes |
| 25:1E45 | `give_item` | yes |
| 25:2073 | `item_offered` | yes |
| 25:2333 | `Return_Item` | yes |
| 25:255E | `Label_Item` | yes |
| 25:26F7 | `Restricted_Item` | yes |
| 25:286C | `Use_Item` | yes |
| 25:2B91 | `use_magic_device` | yes |
| 25:2F1A | `Hold_It` | yes |
| 25:32D6 | `Focus_It` | yes |
| 25:3649 | `Wear_It` | yes |
| 25:386D | `Wield` | yes |
| 25:3D21 | `find_ground_item` | yes |
| 25:3F18 | `drop_item` | yes |
| 25:42A1 | `Assemble_Puzzle` | yes |
| 25:451A | `get_item` | yes |
| 25:4923 | `toss_item` | yes |
| 25:4B74 | `Look_At_Item` | yes |
| 25:52F2 | `Display_Item` | yes |
| 25:5408 | `Color_Display_Item` | yes |

## GUILDS.C (28 functions)

| Address | Function | Exported |
|---|---|---|
| 26:0000 | `Guild_Menu` | yes |
| 26:0623 | `steal_turf` |  |
| 26:0788 | `check_turf` |  |
| 26:0AA0 | `lucky_room_check` |  |
| 26:1275 | `do_turf_fee` |  |
| 26:13E7 | `do_dues` |  |
| 26:163C | `change_treasury` |  |
| 26:1706 | `Resign` |  |
| 26:183E | `Black_Ball` |  |
| 26:1A20 | `Accept` |  |
| 26:1BF8 | `Change_Debt` |  |
| 26:1DCE | `Join_Guild` |  |
| 26:1F65 | `Master_Resign` |  |
| 26:2017 | `Appoint_Guild_Master` |  |
| 26:2189 | `Turf_Status` |  |
| 26:2209 | `Next_Turf` |  |
| 26:2857 | `Edit_Guild` | yes |
| 26:3216 | `Find_Guild_Member` |  |
| 26:3300 | `Guild_Master_Died` |  |
| 26:346F | `Clean_Closed_Guild` |  |
| 26:35A7 | `Guild_Members` |  |
| 26:3A74 | `List_Masters` |  |
| 26:3BF3 | `Guild_Turf_Check` |  |
| 26:3F93 | `Close_Non_Mastered_Guilds` |  |
| 26:4168 | `Write_Guild_Stuff` |  |
| 26:41CE | `Init_Guild_Stuff` |  |
| 26:4323 | `Clear_Old_Turf` |  |
| 26:4475 | `Read_Guild_Storage` |  |
