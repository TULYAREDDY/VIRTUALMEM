#!/usr/bin/env python3
"""
Quick Demo of Virtual Memory Management Simulator
Shows various simulation results without creating plots
"""

import subprocess
import sys

def run_simulation(replacement, paging, plist, ptrace, page_size):
    """Run a single simulation and return page faults"""
    process_info = ['python', 'simulator.py', replacement, paging, plist, ptrace, str(page_size), '0']
    process = subprocess.Popen(process_info, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()
    
    if error:
        print(f"Error: {error.decode()}")
        return None
    
    data = list(map(int, output.decode().split()))
    return data[2]  # page faults is the third element

def main():
    plist_file = "./Data/plist.txt"
    ptrace_file = "./Data/ptrace.txt"
    
    print("=" * 80)
    print("VIRTUAL MEMORY MANAGEMENT SIMULATOR - QUICK DEMO")
    print("=" * 80)
    print()
    
    # Demo 1: Compare different page sizes with FIFO + DEMAND
    print("Demo 1: Effect of Page Size on Page Faults")
    print("(Using FIFO Replacement + DEMAND Paging)")
    print("-" * 50)
    print(f"{'Page Size':<15} {'Page Faults':<15}")
    print("-" * 50)
    
    for page_size in [1, 2, 4, 8, 16, 32]:
        faults = run_simulation("FIFO", "DEMAND", plist_file, ptrace_file, page_size)
        if faults is not None:
            print(f"{page_size:<15} {faults:<15}")
    
    print()
    print("Demo 2: Effect of Replacement Algorithms")
    print("(Using Page Size 2 + DEMAND Paging)")
    print("-" * 50)
    print(f"{'Replacement':<20} {'Page Faults':<15}")
    print("-" * 50)
    
    for replacement in ["FIFO", "LRU", "CLOCK"]:
        faults = run_simulation(replacement, "DEMAND", plist_file, ptrace_file, 2)
        if faults is not None:
            print(f"{replacement:<20} {faults:<15}")
    
    print()
    print("Demo 3: Effect of Paging Policy")
    print("(Using Page Size 2 + FIFO Replacement)")
    print("-" * 50)
    print(f"{'Paging Policy':<20} {'Page Faults':<15}")
    print("-" * 50)
    
    for paging in ["DEMAND", "PRE"]:
        faults = run_simulation("FIFO", paging, plist_file, ptrace_file, 2)
        if faults is not None:
            print(f"{paging:<20} {faults:<15}")
    
    print()
    print("Demo 4: All 6 Combinations")
    print("(Using Page Size 2)")
    print("-" * 70)
    print(f"{'Paging':<10} {'Replacement':<15} {'Page Faults':<15}")
    print("-" * 70)
    
    for paging in ["DEMAND", "PRE"]:
        for replacement in ["FIFO", "LRU", "CLOCK"]:
            faults = run_simulation(replacement, paging, plist_file, ptrace_file, 2)
            if faults is not None:
                print(f"{paging:<10} {replacement:<15} {faults:<15}")
    
    print()
    print("=" * 80)
    print("Demo Complete!")
    print("=" * 80)

if __name__ == "__main__":
    main()
