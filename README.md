# Virtual Memory Management Simulator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![C++](https://img.shields.io/badge/C++-11-blue.svg)](https://isocpp.org/)

## Overview

Advanced **Virtual Memory Management Simulator** implementing **paging schemes** (Demand, Pre-paging) and **page replacement algorithms** (FIFO, LRU, CLOCK). Hybrid **Python/C++** architecture with **cyberpunk-themed Tkinter GUI**, **matplotlib plots**, and comprehensive statistics. Analyzes page faults across configurations for optimal policy selection.

## Features
- **Paging**: Demand (lazy), Pre (anticipatory prefetch).
- **Replacement**: FIFO (queue), LRU (timestamp), CLOCK (circular reference bit).
- **Memory**: Fixed 512B physical, variable page size (1-32B).
- **Plots**: Page size vs faults, policy combos (dark theme, bar charts).
- **Responsive GUI**: Cyberpunk neon UI, file browser, validation.
- **CLI Demo**: quick_demo.py.
```

**Core Flow:**
1. GUI config → params (policy, files, page_size).
2. CLI plotter calls simulator.cpp via `python simulator.py`? subprocess.
3. C++ sim: Parse plist/ptrace, simulate faults, output `processes requests faults`.
4. Plots + stats → results GUI.

**C++ simulator.cpp Details:**
- **Headers**: simInput.h (read plist/ptrace), simConstants.h, simClass.h (Process, PageTableEntry, MemoryEntry).
- **Metrics**: Page faults, timestamps (nanoseconds).
- **Args**: `replacement paging plist ptrace page_size [print_details]`.
- **Output**: `num_processes trace_size total_faults [trackers]`.

## Usage

### Full Run
```bash
python driver.py
```
1. Browse `Data/plist.txt`, `ptrace.txt` (or Set Default).
2. Select policies, page size.
3. Submit → Processing → Results GUI + `./Plots/plot1.png plot2.png`.

### Quick Demo
```bash
python quick_demo.py
```

### CLI Test
```bash
python generateResults_cli.py DEMAND FIFO Data/plist.txt Data/ptrace.txt 2
```

## Sample Output
```
Configuration:
  Paging: DEMAND
  Replacement: FIFO
  Page Size: 2
  Process List: Data/plist.txt
  Process Trace: Data/ptrace.txt

Main result: 93990 page faults
Plot 1 saved!
Plot 2 saved!
10 93990 DEMAND FIFO 2 93990
```

**Plots**:
- **Plot1**: Page size (1,2,4,...,32) vs faults (red highlight).
- **Plot2**: 6 combos (DEMAND/PRE x FIFO/LRU/CLOCK).

## Dependencies
- **Python**: tkinter, matplotlib, PIL/Pillow, opencv-python (viewer), subprocess.
- **C++11**: chrono, vector, queue, bits/stdc++ (g++).
- Install: `pip install matplotlib pillow opencv-python`

**Build**: No compile (simulator.cpp called? Check if python simulator.py exists/wrapper).

## Performance
- Trace: ~10 processes, 93k requests.
- Faults: 93k (DEMAND FIFO page=2).
- Gen time: <1min (7 sims).

## Data Format
**plist.txt**: `process_id total_memory`
**ptrace.txt**: `process_id memory_location`

## Customization
- **Policies**: Edit driver calls.
- **Sim**: simulator.cpp (MEMORY_SIZE, impl).
- **Plots**: generateResults_cli.py (figsize, style='dark_background').
- **GUI**: menuGUI_modern_fixed_click.py (neon colors).

## Troubleshooting
- `No such file`: Check Data/ files exist.
- Plots missing: mkdir Plots.
- C++ errors: Verify simInput.h etc.

## Technical Notes
- **Pre-paging**: Load page + next invalid.
- **CLOCK**: Pointer circular, usedBit reset on second pass.
- **Metrics**: High-res chrono for LRU timestamps.

## License
MIT

## Contributing
1. Fork.
2. `git checkout -b feat/xyz`.
3. Commit/tests.
4. PR.


