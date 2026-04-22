#!/usr/bin/env python3
"""
Virtual Memory Management Simulator - Results Generator (CLI Version)
Generates results and creates plots without GUI progress bar
"""

import sys
import os
import subprocess
import shutil
import matplotlib.pyplot as plt
plt.rcParams['figure.figsize'] = [16, 9]
plt.rcParams.update({'font.size': 18})
plt.style.use('dark_background')

totalProgress = 0
CONTR_PROCESS = 7
CONTR_PLOT = 3

# Global variables
PAGING = ''
REPLACEMENT = ''
PATH_TO_PROCESS_LIST = ''
PATH_TO_PROCESS_TRACE = ''
PAGE_SIZE = ''
pageFaults = 0
processCount = 0
memoryRequestCount = 0
pageFaultTracker = []

def generateStatistics_Plot1():
    global pageFaults, PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, REPLACEMENT, PAGING
    global totalProgress

    pageSizeList = ['1', '2', '4', '8', '16', '32']
    pageFaultList = []
    pageIndex = 0

    for i, pageSize in enumerate(pageSizeList):
        print(f"Testing page size {pageSize}...", end=' ', flush=True)
        if pageSize == PAGE_SIZE:
            pageFaultList.append(pageFaults)
            pageIndex = i
            print("(using main result)")
        else:
            processInfo = ['python', 'simulator.py', REPLACEMENT, PAGING, PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, pageSize, '0']

            process = subprocess.Popen(processInfo, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            dataBytes, errBytes = process.communicate()
            
            if errBytes:
                print(f"Error: {errBytes.decode()}")
                continue
                
            dataStr = dataBytes.decode('utf-8')
            data = list(map(int, dataStr.split(' ')))
            pageFaultList.append(data[2])
            print(f"{data[2]} page faults")
        
        totalProgress += CONTR_PROCESS

    return pageSizeList, pageFaultList, pageIndex

def generateStatistics_Plot2():
    global pageFaults, PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, PAGE_SIZE, PAGING, REPLACEMENT
    global totalProgress
    
    simCombinations = [['DEMAND', 'FIFO'], ['DEMAND', 'LRU'], ['DEMAND', 'CLOCK'], ['PRE', 'FIFO'], ['PRE', 'LRU'], ['PRE', 'CLOCK']]
    mainIndex = 0

    for i, combination in enumerate(simCombinations):
        combo_name = f"{combination[0]} + {combination[1]}"
        print(f"Testing {combo_name}...", end=' ', flush=True)
        
        if combination[0] == PAGING and combination[1] == REPLACEMENT:
            simCombinations[i].append(pageFaults)
            mainIndex = i
            print("(using main result)")
        else:
            processInfo = ['python', 'simulator.py', combination[1], combination[0], PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, PAGE_SIZE, '0']

            process = subprocess.Popen(processInfo, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            dataBytes, errBytes = process.communicate()
            
            if errBytes:
                print(f"Error: {errBytes.decode()}")
                continue
                
            dataStr = dataBytes.decode('utf-8')
            data = list(map(int, dataStr.split(' ')))
            simCombinations[i].append(data[2])
            print(f"{data[2]} page faults")

        totalProgress += CONTR_PROCESS

    combinationList = [combination[0] + ' + ' + combination[1] for combination in simCombinations]
    pageFaultList = [combination[2] for combination in simCombinations]

    return combinationList, pageFaultList, mainIndex

def createPlot1():
    global totalProgress
    print("\nGenerating Plot 1 (Page Size Comparison)...")
    pageSizeList, pageFaultList, pageIndex = generateStatistics_Plot1()
    
    _, ax = plt.subplots(figsize=(16, 9))
    
    bars = plt.barh(pageSizeList, pageFaultList)  
    bars[pageIndex].set_color('r')  
    ax.spines['right'].set_color('black')
    ax.spines['top'].set_color('black')
    ax.xaxis.set_tick_params(pad=5)
    ax.yaxis.set_tick_params(pad=10)
    ax.grid(visible=True, color='grey', linestyle='-.', linewidth=0.5, alpha=0.2)
    ax.invert_yaxis()
    
    for i in ax.patches:
        plt.text(i.get_width()+0.2, i.get_y()+0.45, str(round((i.get_width()), 2)), color='white')

    plt.ylabel('Page size')
    plt.xlabel('Number of page faults')
    plt.tight_layout()

    plt.savefig('./Plots/plot1.png')
    plt.close()
    print("Plot 1 saved!")

    totalProgress += CONTR_PLOT

def createPlot2():
    global totalProgress
    print("\nGenerating Plot 2 (Algorithm Comparison)...")
    combinationList, pageFaultList, mainIndex = generateStatistics_Plot2()

    _, ax = plt.subplots(figsize=(16, 9))
    
    bars = plt.barh(combinationList, pageFaultList) 
    bars[mainIndex].set_color('r')  
    ax.spines['right'].set_color('black')
    ax.spines['top'].set_color('black')
    ax.xaxis.set_tick_params(pad=5)
    ax.yaxis.set_tick_params(pad=10)
    ax.grid(visible=True, color='grey', linestyle='-.', linewidth=0.5, alpha=0.2)
    ax.invert_yaxis()
    
    for i in ax.patches:
        plt.text(i.get_width()+0.2, i.get_y()+0.45, str(round((i.get_width()), 2)), color='white')

    plt.ylabel('Different combinations of paging and replacement methods')
    plt.xlabel('Number of pagefaults')
    plt.tight_layout()

    plt.savefig('./Plots/plot2.png')
    plt.close()
    print("Plot 2 saved!")

    totalProgress += CONTR_PLOT

def executeMainRequest():
    global totalProgress, CONTR_PROCESS, pageFaults, processCount, memoryRequestCount

    print("\nRunning main simulation...")
    processInfo = ['python', 'simulator.py', REPLACEMENT, PAGING, PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, PAGE_SIZE, '1']

    backend = subprocess.Popen(processInfo, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    dataBytes, errBytes = backend.communicate()
    dataStr = dataBytes.decode('utf-8')
    
    try:
        data = list(map(int, dataStr.split(' ')))
    except ValueError:
        error_msg = errBytes.decode('utf-8') if errBytes else dataStr
        print(f"Error running simulator: {error_msg}")
        raise ValueError(f"Invalid simulator output. Check your input files. Details: {error_msg}")

    processCount = data[0]
    memoryRequestCount = data[1]
    pageFaults = data[2]

    print(f"Main result: {pageFaults} page faults")
    totalProgress += CONTR_PROCESS

def printData():
    global REPLACEMENT, PAGING, PAGE_SIZE
    global processCount, memoryRequestCount, pageFaults
    print(processCount, memoryRequestCount, PAGING, REPLACEMENT, PAGE_SIZE, pageFaults, end='')

def main():
    global PAGING, REPLACEMENT, PATH_TO_PROCESS_LIST, PATH_TO_PROCESS_TRACE, PAGE_SIZE

    argData = sys.argv

    PAGING = argData[1]
    REPLACEMENT = argData[2]
    PATH_TO_PROCESS_LIST = argData[3]
    PATH_TO_PROCESS_TRACE = argData[4]
    PAGE_SIZE = argData[5]

    print("=" * 80)
    print("VIRTUAL MEMORY MANAGEMENT SIMULATOR - RESULTS GENERATOR")
    print("=" * 80)
    print(f"Configuration:")
    print(f"  Paging Policy: {PAGING}")
    print(f"  Replacement Algorithm: {REPLACEMENT}")
    print(f"  Page Size: {PAGE_SIZE}")
    print(f"  Process List: {PATH_TO_PROCESS_LIST}")
    print(f"  Process Trace: {PATH_TO_PROCESS_TRACE}")
    print("=" * 80)

    # Creating directory to store plots
    dir_path = './Plots'
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)
    os.makedirs(dir_path)

    # Execute all functions
    executeMainRequest()
    createPlot1()
    createPlot2()

    print("\n" + "=" * 80)
    print("Results generation complete!")
    print(f"Plots saved to: {os.path.abspath(dir_path)}")
    print("=" * 80)
    
    printData()

if __name__ == "__main__":
    main()
