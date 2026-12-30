"""Run the original Borland tools under headless Wine."""
from pathlib import Path
import datetime
import os
import subprocess
import time

from config import BC, FAKETIME_LIB, HERE, LINK_BC, TARGET

PREFIX = HERE / 'faketime-prefix'
HEADLESS = dict(os.environ, DISPLAY='', SDL_VIDEODRIVER='dummy',
                SDL_AUDIODRIVER='dummy', WINEDEBUG='-all',
                WINEDLLOVERRIDES='winedbg.exe=d', TZ='UTC',
                WINEPREFIX=str(PREFIX))


def win(path):
    return 'Z:' + str(Path(path).resolve()).replace('/', '\\')


def run(args, env=HEADLESS, timeout=300):
    return subprocess.run(args, cwd=HERE, env=env, text=True, errors='replace',
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          timeout=timeout)


def prefix():
    if not (PREFIX / 'system.reg').exists():
        result = run(['wineboot', '-u'])
        if result.returncode:
            raise RuntimeError(result.stdout[-1200:])


def bcc32(sources, outdir, flags, includes, log):
    """Compile C sources to OMF objects in outdir with one BCC32 run."""
    prefix()
    outdir.mkdir(exist_ok=True)
    response = outdir / (Path(log).stem + '.RSP')
    response.write_text(' '.join(flags) + ' -I' + ';'.join(map(win, includes)) +
                        ' -n' + win(outdir) + '\n' +
                        '\n'.join(win(s) for s in sources) + '\n')
    env = dict(HEADLESS, TMP=win(outdir), TEMP=win(outdir))
    result = run(['wine', str(BC / 'BIN/BCC32.EXE'), '@' + win(response)], env)
    (HERE / log).write_text(result.stdout)
    if result.returncode or 'Error ' in result.stdout:
        errors = [line for line in result.stdout.splitlines() if line.startswith('Error')]
        raise RuntimeError('BCC32 %s: %d errors\n%s' % (log, len(errors), '\n'.join(errors[:40])))
    print('BCC32', log, 'exit 0,', len(sources), 'sources')


def link_time():
    """TLINK32 stores the packed DOS date and time in the PE time field."""
    data = TARGET.read_bytes()
    pe = int.from_bytes(data[0x3c:0x40], 'little')
    stamp = int.from_bytes(data[pe + 8:pe + 12], 'little')
    date, clock = stamp & 0xffff, stamp >> 16
    return datetime.datetime(1980 + (date >> 9), (date >> 5) & 15, date & 31,
                             clock >> 11, (clock >> 5) & 63, (clock & 31) * 2)


def tlink32(response, output, log, clock=True):
    """Link; with clock, on a private Wine session at the archived link time."""
    prefix()
    run(['wineserver', '-k'], timeout=20)
    env = HEADLESS
    if clock:
        assert FAKETIME_LIB.exists()
        env = dict(HEADLESS, LD_PRELOAD=str(FAKETIME_LIB),
                   FAKETIME=link_time().strftime('%Y-%m-%d %H:%M:%S'),
                   FAKETIME_DONT_FAKE_MONOTONIC='1')
        subprocess.Popen(['wineserver', '-p'], cwd=HERE, env=env,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True)
        time.sleep(1)
    try:
        output.unlink(missing_ok=True)
        result = run(['wine', str(LINK_BC / 'BIN/TLINK32.EXE'), '@' + win(response)], env, 180)
        (HERE / log).write_text(result.stdout)
        print('TLINK32 exit', result.returncode,
              'errors', result.stdout.count('Error:'),
              'warnings', result.stdout.count('Warning:'))
        if result.returncode or not output.exists():
            raise RuntimeError(result.stdout[-3000:])
    finally:
        if clock:
            run(['wineserver', '-k'], env, 20)
