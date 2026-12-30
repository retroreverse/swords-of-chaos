@echo off
path b:\bin
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MAJOR.C > MAJOR.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MERC.C > MERC.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\BANK.C > BANK.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\HELP.C > HELP.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MAIL.C > MAIL.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\OFFICES.C > OFFICES.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\UTIL.C > UTIL.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\FILEIO.C > FILEIO.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\BAGS.C > BAGS.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\CONTEXT.C > CONTEXT.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\SERVER.C > SERVER.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\FAME.C > FAME.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\TALK.C > TALK.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\QUEST.C > QUEST.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\SUBS.C > SUBS.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MCOMBAT.C > MCOMBAT.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\GCOMBAT.C > GCOMBAT.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MACROS.C > MACROS.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\DEATH.C > DEATH.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MOVING.C > MOVING.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\IPC.C > IPC.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\COMMAND.C > COMMAND.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\EDIT.C > EDIT.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\COMBAT.C > COMBAT.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\MAGIC.C > MAGIC.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\DISPLAY.C > DISPLAY.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\ITEMS.C > ITEMS.LOG
b:\bin\bcc @m:\MAKDLL.CFG @INC.CFG m:\GUILDS.C > GUILDS.LOG
b:\bin\implib GALIMP.LIB m:\MAJORBBS.DEF > IMPLIB.LOG
b:\bin\implib MSGIMP.LIB m:\GALMSG.DEF >> IMPLIB.LOG
b:\bin\implib GSBLIMP.LIB m:\GALGSBL.DEF >> IMPLIB.LOG
b:\bin\tlink @BUILD.LNK > LINK.LOG
if errorlevel 1 goto failed
echo 0 > LINK.RC
goto done
:failed
echo 1 > LINK.RC
:done
exit
