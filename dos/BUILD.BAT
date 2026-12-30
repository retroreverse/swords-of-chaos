@echo off
rem Native DOS build script for swords-of-chaos (SWORDSOF.DLL)
rem No Python required. Override tool paths via environment variables:
rem   set BC_DIR=C:\BC5
rem   set WG_INC=C:\WGSDEV\INC
rem   set WG_LIB=C:\WGSDEV\LIB
rem   set PHAR_DIR=C:\PHARLAP

if "%BC_DIR%"=="" set BC_DIR=C:\BC5
if "%WG_INC%"=="" set WG_INC=C:\WGSDEV\INC
if "%WG_LIB%"=="" set WG_LIB=C:\WGSDEV\LIB
if "%PHAR_DIR%"=="" set PHAR_DIR=C:\PHARLAP

if not exist obj mkdir obj
if not exist out mkdir out

echo Building DOS target SWORDSOF.DLL using %BC_DIR%\BIN\BCC.EXE ...
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\ACTKEY.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\BAGS.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\BANK.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\COMBAT.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\COMMAND.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\CONTEXT.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\DEATH.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\DISPLAY.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\EDIT.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\FAME.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\FILEIO.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\GCOMBAT.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\GUILDS.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\HELP.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\IPC.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\ITEMS.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MACROS.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MAGIC.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MAIL.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MAJOR.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MCOMBAT.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MERC.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\MOVING.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\OFFICES.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\QUEST.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\SERVER.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\SOCKEY.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\SOCKEY3.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\SUBS.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\TALK.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\UTIL.C
if errorlevel 1 goto fail
%BC_DIR%\BIN\BCC.EXE -c -ml -2 -w- -K -k- -N- -d -I..\src -I%WG_INC% -I%BC_DIR%\INCLUDE -I%PHAR_DIR%\INC -nobj ..\src\WGKEY.C
if errorlevel 1 goto fail

echo Generating TLINK response file obj\link.rsp ...
echo /Tw /c /C /m /n + > obj\link.rsp
echo obj\ACTKEY.obj + >> obj\link.rsp
echo obj\BAGS.obj + >> obj\link.rsp
echo obj\BANK.obj + >> obj\link.rsp
echo obj\COMBAT.obj + >> obj\link.rsp
echo obj\COMMAND.obj + >> obj\link.rsp
echo obj\CONTEXT.obj + >> obj\link.rsp
echo obj\DEATH.obj + >> obj\link.rsp
echo obj\DISPLAY.obj + >> obj\link.rsp
echo obj\EDIT.obj + >> obj\link.rsp
echo obj\FAME.obj + >> obj\link.rsp
echo obj\FILEIO.obj + >> obj\link.rsp
echo obj\GCOMBAT.obj + >> obj\link.rsp
echo obj\GUILDS.obj + >> obj\link.rsp
echo obj\HELP.obj + >> obj\link.rsp
echo obj\IPC.obj + >> obj\link.rsp
echo obj\ITEMS.obj + >> obj\link.rsp
echo obj\MACROS.obj + >> obj\link.rsp
echo obj\MAGIC.obj + >> obj\link.rsp
echo obj\MAIL.obj + >> obj\link.rsp
echo obj\MAJOR.obj + >> obj\link.rsp
echo obj\MCOMBAT.obj + >> obj\link.rsp
echo obj\MERC.obj + >> obj\link.rsp
echo obj\MOVING.obj + >> obj\link.rsp
echo obj\OFFICES.obj + >> obj\link.rsp
echo obj\QUEST.obj + >> obj\link.rsp
echo obj\SERVER.obj + >> obj\link.rsp
echo obj\SOCKEY.obj + >> obj\link.rsp
echo obj\SOCKEY3.obj + >> obj\link.rsp
echo obj\SUBS.obj + >> obj\link.rsp
echo obj\TALK.obj + >> obj\link.rsp
echo obj\UTIL.obj + >> obj\link.rsp
echo obj\WGKEY.obj + >> obj\link.rsp
echo , out\SWORDSOF.DLL, out\SWORDSOF.map, %WG_LIB%\wgserver.lib %WG_LIB%\galgsbl.lib %BC_DIR%\LIB\cl.lib >> obj\link.rsp
%BC_DIR%\BIN\TLINK.EXE @obj\link.rsp
if errorlevel 1 goto fail
echo SUCCESS: Built out\SWORDSOF.DLL
goto end

:fail
echo ERROR: DOS build of SWORDSOF.DLL failed.
exit /b 1

:end
