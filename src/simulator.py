#!/usr/bin/env python3
"""
Virtual Memory Management Simulator - Python Implementation
Simulates virtual memory with different paging and replacement algorithms
"""

import sys
import time
from collections import deque
import math

# Constants
FIFO = 0
LRU = 1
CLOCK = 2
PRE = 3
DEMAND = 4
MEMORY_SIZE = 512

class PageTableEntry:
    def __init__(self):
        self.valid = 0
        self.frame = -1

class PageInfo:
    def __init__(self):
        self.addedTime = -1
        self.lastAccessedTime = -1

class MemoryEntry:
    def __init__(self):
        self.occupied = 0
        self.processId = -1
        self.pageNumber = -1
        self.usedBit = 0

class Process:
    def __init__(self, processId, totalMemory, pageSize):
        self.processId = processId
        self.totalMemory = totalMemory
        self.pageTable = []
        self.pages = []
        
        numPages = math.ceil(totalMemory / pageSize)
        for i in range(numPages):
            self.pageTable.append(PageTableEntry())
            self.pages.append(PageInfo())

class ProcessTraceEntry:
    def __init__(self, processId, pageNumber):
        self.processId = processId
        self.pageNumber = pageNumber

class VirtualMemorySimulator:
    def __init__(self, processListFile, processTraceFile, replacementType, pagingType, pageSize):
        self.processListFile = processListFile
        self.processTraceFile = processTraceFile
        self.replacementType = replacementType
        self.pagingType = pagingType
        self.pageSize = pageSize
        
        self.processes = []
        self.memory = [MemoryEntry() for _ in range(MEMORY_SIZE)]
        self.processTraceList = deque()
        
        self.pageFault = 0
        self.pointer = 0
        self.start_time = time.time()
        
        self.loadProcessList()
        self.loadProcessTrace()
    
    def get_time(self):
        """Get elapsed time in nanoseconds since start"""
        return int((time.time() - self.start_time) * 1e9)
    
    def loadProcessList(self):
        """Load process list from file"""
        try:
            with open(self.processListFile, 'r') as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) >= 2:
                        processId = int(parts[0])
                        totalMemory = int(parts[1])
                        self.processes.append(Process(processId, totalMemory, self.pageSize))
        except Exception as e:
            print(f"Error loading process list: {e}")
            sys.exit(1)
    
    def loadProcessTrace(self):
        """Load process trace from file"""
        try:
            with open(self.processTraceFile, 'r') as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) >= 2:
                        processId = int(parts[0])
                        pageNumber = int(parts[1])
                        self.processTraceList.append(ProcessTraceEntry(processId, pageNumber))
        except Exception as e:
            print(f"Error loading process trace: {e}")
            sys.exit(1)
    
    def fifoReplace(self):
        """Replace page using FIFO algorithm"""
        firstComeFrame = 0
        firstComeTime = self.processes[self.memory[0].processId].pages[self.memory[0].pageNumber].addedTime
        
        for i in range(self.pageSize, MEMORY_SIZE, self.pageSize):
            current_time = self.processes[self.memory[i].processId].pages[self.memory[i].pageNumber].addedTime
            if current_time < firstComeTime:
                firstComeTime = current_time
                firstComeFrame = i // self.pageSize
        
        processId = self.memory[firstComeFrame * self.pageSize].processId
        pageNumber = self.memory[firstComeFrame * self.pageSize].pageNumber
        
        for i in range(self.pageSize):
            self.memory[firstComeFrame * self.pageSize + i].occupied = 0
            self.memory[firstComeFrame * self.pageSize + i].processId = -1
            self.memory[firstComeFrame * self.pageSize + i].pageNumber = -1
        
        self.processes[processId].pageTable[pageNumber].valid = 0
        self.processes[processId].pageTable[pageNumber].frame = -1
        self.processes[processId].pages[pageNumber].addedTime = -1
        self.processes[processId].pages[pageNumber].lastAccessedTime = -1
    
    def lruReplace(self):
        """Replace page using LRU algorithm"""
        firstAccessedFrame = 0
        firstAccessedTime = self.processes[self.memory[0].processId].pages[self.memory[0].pageNumber].lastAccessedTime
        
        for i in range(self.pageSize, MEMORY_SIZE, self.pageSize):
            current_time = self.processes[self.memory[i].processId].pages[self.memory[i].pageNumber].lastAccessedTime
            if current_time < firstAccessedTime:
                firstAccessedTime = current_time
                firstAccessedFrame = i // self.pageSize
        
        processId = self.memory[firstAccessedFrame * self.pageSize].processId
        pageNumber = self.memory[firstAccessedFrame * self.pageSize].pageNumber
        
        for i in range(self.pageSize):
            self.memory[firstAccessedFrame * self.pageSize + i].occupied = 0
            self.memory[firstAccessedFrame * self.pageSize + i].processId = -1
            self.memory[firstAccessedFrame * self.pageSize + i].pageNumber = -1
        
        self.processes[processId].pageTable[pageNumber].valid = 0
        self.processes[processId].pageTable[pageNumber].frame = -1
        self.processes[processId].pages[pageNumber].addedTime = -1
        self.processes[processId].pages[pageNumber].lastAccessedTime = -1
    
    def clockReplace(self):
        """Replace page using CLOCK algorithm"""
        frame_count = MEMORY_SIZE // self.pageSize
        
        while self.memory[self.pointer * self.pageSize].usedBit != 0:
            for i in range(self.pageSize):
                self.memory[self.pointer * self.pageSize + i].usedBit = 0
            
            self.pointer = (self.pointer + 1) % frame_count
    
    def replacement(self):
        """Execute replacement algorithm"""
        if self.replacementType == FIFO:
            self.fifoReplace()
        elif self.replacementType == LRU:
            self.lruReplace()
        elif self.replacementType == CLOCK:
            self.clockReplace()
    
    def fifoLoad(self, processId, pageNumber):
        """Load page using FIFO"""
        for i in range(0, MEMORY_SIZE, self.pageSize):
            if not self.memory[i].occupied:
                self.processes[processId].pageTable[pageNumber].valid = 1
                self.processes[processId].pageTable[pageNumber].frame = i // self.pageSize
                
                current_time = self.get_time()
                self.processes[processId].pages[pageNumber].addedTime = current_time
                self.processes[processId].pages[pageNumber].lastAccessedTime = current_time
                
                for j in range(self.pageSize):
                    self.memory[i + j].occupied = 1
                    self.memory[i + j].processId = processId
                    self.memory[i + j].pageNumber = pageNumber
                
                return True
        
        return False
    
    def lruLoad(self, processId, pageNumber):
        """Load page using LRU"""
        for i in range(0, MEMORY_SIZE, self.pageSize):
            if not self.memory[i].occupied:
                self.processes[processId].pageTable[pageNumber].valid = 1
                self.processes[processId].pageTable[pageNumber].frame = i // self.pageSize
                
                current_time = self.get_time()
                self.processes[processId].pages[pageNumber].addedTime = current_time
                self.processes[processId].pages[pageNumber].lastAccessedTime = current_time
                
                for j in range(self.pageSize):
                    self.memory[i + j].occupied = 1
                    self.memory[i + j].processId = processId
                    self.memory[i + j].pageNumber = pageNumber
                
                return True
        
        return False
    
    def clockLoad(self, processId, pageNumber):
        """Load page using CLOCK"""
        frame_count = MEMORY_SIZE // self.pageSize
        
        if self.memory[self.pointer * self.pageSize].usedBit == 0:
            if self.memory[self.pointer * self.pageSize].occupied:
                frame_processId = self.memory[self.pointer * self.pageSize].processId
                frame_pageNumber = self.memory[self.pointer * self.pageSize].pageNumber
                
                for i in range(self.pageSize):
                    self.memory[self.pointer * self.pageSize + i].occupied = 0
                    self.memory[self.pointer * self.pageSize + i].processId = -1
                    self.memory[self.pointer * self.pageSize + i].pageNumber = -1
                
                self.processes[frame_processId].pageTable[frame_pageNumber].valid = 0
                self.processes[frame_processId].pageTable[frame_pageNumber].frame = -1
            
            self.processes[processId].pageTable[pageNumber].valid = 1
            self.processes[processId].pageTable[pageNumber].frame = self.pointer
            
            for i in range(self.pageSize):
                self.memory[self.pointer * self.pageSize + i].occupied = 1
                self.memory[self.pointer * self.pageSize + i].processId = processId
                self.memory[self.pointer * self.pageSize + i].pageNumber = pageNumber
                self.memory[self.pointer * self.pageSize + i].usedBit = 1
            
            self.pointer = (self.pointer + 1) % frame_count
            return True
        
        return False
    
    def load(self, processId, pageNumber):
        """Load page into memory"""
        if self.replacementType == FIFO:
            loaded = self.fifoLoad(processId, pageNumber)
        elif self.replacementType == LRU:
            loaded = self.lruLoad(processId, pageNumber)
        elif self.replacementType == CLOCK:
            loaded = self.clockLoad(processId, pageNumber)
        else:
            loaded = False
        
        if not loaded:
            self.replacement()
            self.load(processId, pageNumber)
    
    def findNext(self, processId, pageNumber):
        """Find next page to prefetch"""
        pageCount = math.ceil(self.processes[processId].totalMemory / self.pageSize)
        
        for i in range(pageNumber + 1, pageCount):
            if not self.processes[processId].pageTable[i].valid:
                return i
        
        for i in range(pageNumber):
            if not self.processes[processId].pageTable[i].valid:
                return i
        
        return -1
    
    def prePaging(self, processId, pageNumber):
        """Pre-paging (prefetch next page)"""
        self.load(processId, pageNumber)
        
        nextPageNumber = self.findNext(processId, pageNumber)
        if nextPageNumber != -1:
            self.load(processId, nextPageNumber)
    
    def demandPaging(self, processId, pageNumber):
        """Demand paging (load only when needed)"""
        self.load(processId, pageNumber)
    
    def paging(self, processId, pageNumber):
        """Execute paging strategy"""
        if self.pagingType == PRE:
            self.prePaging(processId, pageNumber)
        elif self.pagingType == DEMAND:
            self.demandPaging(processId, pageNumber)
    
    def check(self, processId, pageNumber):
        """Check if page is in memory, handle page fault if needed"""
        # Validate indices
        if processId < 0 or processId >= len(self.processes):
            return
        if pageNumber < 0 or pageNumber >= len(self.processes[processId].pageTable):
            return
        
        if not self.processes[processId].pageTable[pageNumber].valid:
            self.pageFault += 1
            self.paging(processId, pageNumber)
        else:
            current_time = self.get_time()
            self.processes[processId].pages[pageNumber].lastAccessedTime = current_time
            
            frame = self.processes[processId].pageTable[pageNumber].frame
            if self.replacementType == CLOCK:
                for i in range(self.pageSize):
                    self.memory[frame * self.pageSize + i].usedBit = 1
    
    def run(self):
        """Run the simulation"""
        while self.processTraceList:
            trace = self.processTraceList.popleft()
            self.check(trace.processId, trace.pageNumber)
        
        return self.pageFault
    
    def simulate(self):
        """Execute simulation and return results"""
        page_faults = self.run()
        num_processes = len(self.processes)
        
        return page_faults, num_processes, page_faults

def main():
    if len(sys.argv) < 6:
        print("Usage: simulator.py <replacement> <paging> <plist_file> <ptrace_file> <page_size> [print_details]")
        sys.exit(1)
    
    replacement = sys.argv[1]
    paging = sys.argv[2]
    plist_file = sys.argv[3]
    ptrace_file = sys.argv[4]
    page_size = int(sys.argv[5])
    
    # Convert string policy names to constants
    replacement_map = {"FIFO": FIFO, "LRU": LRU, "CLOCK": CLOCK}
    paging_map = {"PRE": PRE, "DEMAND": DEMAND}
    
    replacement_type = replacement_map.get(replacement, FIFO)
    paging_type = paging_map.get(paging, DEMAND)
    
    simulator = VirtualMemorySimulator(plist_file, ptrace_file, replacement_type, paging_type, page_size)
    page_faults, num_processes, result = simulator.simulate()
    
    # Output format: page_faults num_processes page_faults (matching C++ output)
    print(f"{page_faults} {num_processes} {page_faults}", end='')

if __name__ == "__main__":
    main()
