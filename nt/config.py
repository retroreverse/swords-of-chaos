"""Paths shared by the whole-DLL build and its verifier."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('RETRO_WORKSPACE', '.'))
BC = Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'research/nt-gsbl/toolchain/BC5'
LINK_BC = Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'research/nt-gsbl/toolchain/BC5'
SDK = Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'research/elwynor-rebuilds/ezeglobs/build/nt-sdk'
TARGET = Path.home().joinpath('agent/wgmod/wg312-recovery/nt-module-registration/samples/swordschaos3nt__MUICHAOS.DLL')
TARGET_SHA256 = 'c48d93acb0e591a186924267b41e4f90baf531842e2cf5ee311e6fa88f111421'
FAKETIME_LIB = Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'research/elwynor-rebuilds/ezedmpst/classic/EZEDMPST/libfaketime.so.1'
OUTPUT = 'muichaos.DLL'
