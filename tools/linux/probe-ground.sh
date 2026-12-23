#!/usr/bin/env bash
# Run a local debug build against a separate data directory. F9 captures a frame.
set -eu
cd "$(dirname "$0")/../.."
probe="$PWD/build/probe"
if [[ ! -x build/test/lasrecomp || ! -f "$probe/extracted/lasgame.so" ]]; then
    echo "Missing build/test/lasrecomp or isolated build/probe/extracted data" >&2
    exit 1
fi
data="$probe"
if [[ ${1:-} == --field ]]; then
    data="$PWD/build/field"
    export LARECOMP_NO_VIOLET_RIM="${LARECOMP_NO_VIOLET_RIM:-1}"
    [[ -d "$data/save/save_0" ]] || { echo "Missing isolated field save" >&2; exit 1; }
fi
mkdir -p "$data/build"
export LD_LIBRARY_PATH="$probe/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LARECOMP_DATA_ROOT="$data"
export LARECOMP_STRIX1_DEPTH="${LARECOMP_STRIX1_DEPTH:-1}"
export LARECOMP_DEBUG_DATA=1 LARECOMP_DEBUG_FRAMES=1
# Terrain lighting draw identified in the field captures.
export LARECOMP_CAPTURE_FS="${LARECOMP_CAPTURE_FS-1f805599a6b15df8}"
export LARECOMP_CAPTURE_INPUTS="${LARECOMP_CAPTURE_INPUTS-$LARECOMP_CAPTURE_FS}"
exec build/test/lasrecomp --play "$probe/extracted"
