# EC Section B: Computer Architecture (and Digital Logic, OS) and Computer Networks. Research notes

Research notes only. These are not book text. Every question below was copied from a public source and is labelled with its source, year and type. No question here was written by us. Where a source gives no answer key, the "Expected" line is **our** answer, and the label says so.

Transcription conventions:
- Text extracted from PDFs lost superscripts and Greek letters (for example "10 7 bps" for $10^7$ bps, and "ms" for $\mu$s). We restored these in LaTeX math and flagged each one with **[restored]**.
- We rejoined line-break splits ("Whic h of the follo wing"). Typos that are in the source itself ("farward", "brodcast") are left unchanged.
- Options are labelled as in the source: a)/b) for NEC and (A)/(B) for GATE.

---

## Syllabus

Source: the official IOE M.Sc. entrance curriculum for the EC stream, Section B (50 MCQs × 1 mark, 10% negative marking). It is republished verbatim by edusanjal [ec2_edusanjal_ecsyll] and appears in the IOE brochures [ec2_ioe_brochure2080].

- **3. Computer Architecture [10]**: Fundamentals of Computer Architecture & Organization; Number System; Boolean Algebra; Logic Gates; Combination and Sequential Logic; A/D and D/A Conversion; Memory; Instruction Set; Operating System and Application Program Concepts; Computer Applications.
- **4. Computer Networks [5]**: the curriculum lists no subtopics.
- The rest of Section B, for context: Electrical Circuit & System [5]; Electronics Circuit & System [10] (this also lists DAC/ADC); Communication System [4]; OOP/C++ [8]; Discrete Structure [8].

Working scope for this block, following the brief: number systems and codes, Boolean algebra and K-maps, gates and universal-gate counts, combinational blocks (MUX/decoder/adder/CLA), sequential circuits (latches, FFs, counters), ADC/DAC, memory hierarchy (cache mapping, AMAT, virtual memory/TLB, RAM/ROM types, chip arrays), ISA (addressing modes, RISC/CISC, pipelining and hazards), DMA and interrupts, OS (processes/threads, scheduling, synchronisation, deadlock, paging and page replacement, disk scheduling, file allocation). Networks: OSI/TCP-IP, media, framing, error detection (CRC/Hamming/checksum), flow control (stop-and-wait, GBN, SR), MAC (ALOHA, CSMA/CD, Ethernet), switching, IPv4 addressing, subnetting and CIDR, routing (DV/LS), TCP/UDP, congestion control, application protocols and ports, and basic security.

---

## Found questions

No IOE M.Sc. EC past paper, official EC model set or coaching EC set with Section-B architecture or networks questions was found online (see Sources: dead ends). The closest public material is listed below, in priority order:
1. The **official NEC registration (licence) exam model questions**: Computer Engineering (ACtE) from nec.gov.np, and Electronics, Communication & Information (AExE/ECIE) as uploaded to Scribd.
2. **Memory-based NEC licence past questions** compiled by a coaching centre (Yashi Academy, 2080 Mangsir).
3. A **community NEC prep question bank** (nec-license GitBook).
4. **GATE CS** past questions by year, from the chapter-wise and year-wise "GATE Solved Paper – CS" PDFs on mywbut.com. Their answer keys are included in those PDFs.

### A. Computer Architecture, Digital Logic, Microprocessor and OS

#### A1. NEC Registration Exam: official Model Question, Computer Engineering (ACtE)
Source for all items in A1: [ec2_nec_actemodel], https://nec.gov.np/uploads/Model%20Question%20Registration/1763714765897_Model%20question%20of%20Computer%20Engineering.pdf. Type: **NEC-licence (official model)**. The PDF was posted in Nov 2025. Q1–60 match a 60-question set that was already circulating on Scribd in 2023–24 [ec2_scribd_necmodel_old]; Q61–100 are new in the 2025 PDF. **No answer key is published.** The "Expected" lines are ours.

1. **Q7.** Two's complement of 00011011 is:
   a) 11100100  b) 11100101  c) 11000101  d) 11110001
   Expected (ours): b.
2. **Q8.** Elementary building block of combinational circuit is:
   a) Logic gate  b) Flip-flop  c) Both logic gate and flip-flop  d) Memory
   Expected (ours): a.
3. **Q9.** Synchronous circuit that changes its state at specific clock signal is:
   a) Event driven  b) Clock driven  c) Pulse driven  d) Frequency driven
   Expected (ours): b.
4. **Q10.** Bandwidth of microprocessor represents:
   a) Clock speed  b) Width of internal bus  c) Number of bit processed/instruction  d) Number of bit processed/sec
   Expected (ours): c (the textbook definition: bits processed in a single instruction).
5. **Q12.** Interrupt Service Route (ISR) executes
   a) Before execution of current instructions  b) With pause of current instructions  c) After execution of current instructions  d) With execution of no instruction
   Expected (ours): c.
6. **Q19.** What is the purpose of the control unit in a CPU?
   a) To perform arithmetic and logical operations on data. b) To store and retrieve data from memory. c) To interpret instructions and control the flow of data within the CPU. d) To print data from memory
   Expected (ours): c.
7. **Q20.** What is the purpose of the cache replacement policy?
   a) To determine which data to store in the cache. b) To determine which data to evict from the cache when space is needed. c) To determine how many levels of cache to use. d) To determined which data to store in RAM.
   Expected (ours): b.
8. **Q21.** Which of the following is not a type of DMA transfer mode?
   a) Burst mode  b) Cycle-stealing mode  c) Interrupt mode  d) Instruction mode.
   Expected (ours): d. Ambiguous: "interrupt mode" is not a standard DMA mode either. The standard modes are burst, cycle-stealing and transparent.
9. **Q22.** An instruction set refers to a set of -----------
   a) rules for writing code in a specific programming language. b) instructions that a processor can execute. c) input/output operations that a processor can perform. d) printing command
   Expected (ours): b.
10. **Q41.** To enforce ............ two functions are provided enter-critical and exit-critical, where each function takes as an argument the name of the resource that is the subject of competition.
    a) Mutual Exclusion  b) Synchronization  c) Deadlock  d) Starvation
    Expected (ours): a.
11. **Q65.** How many NOR gates are needed to implement an AND gate?
    a. 1  b. 2  c. 3  d. 4
    Expected (ours): c.
12. **Q66.** During a DMA transfer, the CPU is:
    a. Completely shut down  b. Actively involved in data transfer  c. Bypassed or put on hold  d. Reset
    Expected (ours): c.
13. **Q67.** What is the range of an unsigned 8-bit binary number?
    a. -128 to 127  b. 0 to 255  c. -255 to 255  d. -127 to 128
    Expected (ours): b.
14. **Q74.** The CPI (Cycles Per Instruction) in an ideal pipeline is:
    a. 0  b. 1  c. n  d. Depends on clock speed
    Expected (ours): b.
15. **Q75.** Increasing cache size generally:
    a. Always improves performance  b. Improves hit ratio but may increase access time  c. Reduces both hit ratio and access time  d. Does not affect system performance
    Expected (ours): b.
16. **Q76.** In DMA, the data transfer is directly between:
    a. CPU and memory  b. CPU and I/O  c. I/O device and memory  d. Cache and registers
    Expected (ours): c.
17. **Q90.** If mutual exclusion is not enforced, what can occur?
    a. Starvation  b. Semaphore overflow  c. Deadlock  d. Race condition
    Expected (ours): d.
18. **Q91.** A page fault occurs when:
    a. The CPU is idle  b. A page is already in memory  c. A process tries to access a page not in memory  d. Memory is full
    Expected (ours): c.

#### A2. NEC Registration Exam: Model Question, Electronics, Communication & Information Engineering (AExE/ECIE)
Source: [ec2_scribd_necec], https://www.scribd.com/document/871587873/E-C-IE. This is a Scribd upload (2025) titled "Nepal Engineering Council Electronics Exam Questions". Its description says Section A has 60 Qs and Section B has 20 Qs, the pre-2025 NEC format. The text is font-obfuscated on Scribd. We decoded it with a character-substitution table built from known words, and the decoded text reads cleanly. "J#" in the source is "JK". Type: **NEC-licence (model, unofficial upload)**. No answer key. The "Expected" lines are ours.

19. **Q7.** In which function is each term known as min term?
    a. SOP  b. POS  c. Hybrid  d. Both SOP and POS
    Expected (ours): a.
20. **Q8.** In 2's complement addition, the carry generated in the last stage is
    a. Added to LSB  b. Neglected  c. Added to bit next to MSB.  d. Added to the bit next to LSB.
    Expected (ours): b.
21. **Q9.** In a JK master slave Flip flop
    a. Master is clocked when clock is low. b. Slave is clocked when clock is high. c. Master is clocked when clock is high, and slave is clocked when clock is low. d. Master is clocked when clock is low, and slave is clocked when clock is high.
    Expected (ours): c.
22. **Q10.** In a microcomputer the control bus,
    a. Transmits and receives control signals between processor and other devices. b. Transmits and receives control signals and sends and receives data. c. Transmits and receives control signals, sends, and receives data and transmits address of the devices. d. Transmits and receives addresses of devices.
    Expected (ours): a.
23. **Q11.** During DMA transfer, DMA controller transfer data_______
    a. Directly between memory and registers  b. Directly between the I/O module and main memory  c. Directly from memory to CPU  d. Directly from CPU to memory
    Expected (ours): b.
24. **Q12.** Whenever number of devices interrupt a CPU at a time, and if the processor is able to handle them properly, it is said to have_______
    a. Interrupt handling ability  b. Interrupt processing ability  c. Multiple interrupt processing ability  d. Multiple interrupts executing ability.
    Expected (ours): c.
25. **Q19.** In CISC architecture most of the complex instructions are stored in_______.
    a. CMOS  b. Register  c. Transistors  d. Diodes
    Expected: unclear. The stem is poorly posed; CISC complex instructions are microcoded in the control store. Treat this as a low-quality item.
26. **Q20.** Which of the following is not a write policy to avoid cache coherence?
    a. Write through  b. Write within  c. Write back.  d. Buffered write.
    Expected (ours): b.
27. **Q21.** Cycle stealing method is used in______?
    a. Data transfer based on interruption.  b. Data transfer based on polled mode.  c. BUS  d. DMA based data transfer
    Expected (ours): d.
28. **Q24.** The concurrent execution of multiple jobs in a single-user system is known to be:
    a. Multitasking  b. Multi-scheduling  c. Multiprogramming  d. Multiprocessing
    Expected (ours): a. Arguable against c.

#### A3. NEC licence: memory-based past questions (2080 Mangsir sitting), compiled by Yashi Academy
Source: [ec2_yashi_scribd], https://www.scribd.com/document/974979735/Yashi-Academy-Computer-Past-Questions, headed "NEC COMPUTER LICENSE PREPARATION (2080/08)". The same items appear in "BCT Past Question Collection 2080" [ec2_bct2080_scribd]. Type: **NEC-licence (memory-based, coaching compilation)**. The answers are the ✓ marks in the source.

29. What is another name for a simple SR flip-flop? a) A monostable multivibrator b) A bistable multivibrator c) An astable multivibrator d) A Schmitt trigger. **Answer: b.**
30. What is an alternative name for pipelining? a) Assembly line operation b) Parallel processing c) Sequential execution d) Batch processing. **Answer: a.**
31. How many interrupts are there in the 8085 microprocessor? a) 5 b) 8 c) 10 d) 13. **Answer: d.** (The source explains 5 hardware + 8 software RST.)
32. A 4 to 16 decoder can be used as a code converter. What will be the inputs and outputs of the converter, respectively? a) Binary, Octal b) Octal, Binary c) Hexadecimal, Binary. **Answer (Yashi): c.** The BCT 2080 collection words it "4:16 code converter decoder" and gives "Input is binary and output is hexadecimal". The two sources conflict, so recall is unreliable.
33. Which logic gate is the building block for an encoder? a) AND b) OR c) NOT d) XOR. **Answer: b.**

#### A4. NEC prep community bank (nec-license GitBook, "Computer Organization and Embedded System", set-3)
Source: [ec2_gitbook_coa3], https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-3. Type: **other (NEC-prep community bank)**. Many of its items are old Indian competitive-exam MCQs. The answers are as given on the page.

34. **Q111.** An assembler that runs on one machine but produces machine code for another machine is called. 1. Simulator 2. Cross-compiler 3. Emulator 4. Boot-strap loader. **Answer: 2.** (The strictly correct term is cross-assembler.)
35. **Q113.** When even-parity ASCII text is transmitted asynchronously at a rate of 10 character per second over a line, what percentage of the received bits actually contain data (as opposed to overhead)? 1. 7/11 2. 700/11 3. 8/11 4. 80/11. **Answer: 2.** (Frame = 1 start + 7 data + 1 parity + 2 stop = 11 bits.)
36. **Q122.** Which of the following binary numbers are not divisible by 4? 1. 10101010101010 2. 1110001110001 3. 100101100 4. Both A and C. **Answer: 4** as given. Check: 100101100 ends in 00, so it **is** divisible by 4. The key is doubtful; the correct choice would be (2) only.
37. **Q126.** Maximum number of I/O devices that can be addressed by Intel 8085 is 1. 65,536 2. 512 3. 255 4. 256. **Answer: 4.**
38. **Q132.** Which one of the following instructions may be used to clear the accumulator content (i.e. A=00h) irrespective of its initial value? 1. CLR A 2. SUB A 3. ORA A 4. MOV A, 00h. **Answer: 2.**
39. **Q145.** To change an upper-case character to a lower-case character in ASCII, the correct mast and operation should be 1. 0100000 and NOR 2. 0100000 and NAND 3. 0100000 and OR 4. 1011111 and NAND. **Answer: 3.**

#### A5. GATE CS: Digital Logic
Source: "GATE Solved Paper – CS: Digital Logic" chapter-wise PDF [ec2_mywbut_dl], https://www.mywbut.com/gate/gate%20chapter%20wise%20solved%20papers/cs/Digital%20Logic.pdf. Type: **GATE**. The answers come from the PDF's answer key. Only items where we checked the key are included; this key has errors elsewhere (see caveats).

40. **GATE 2001.** The 2's complement representation of $(-539)_{10}$ in hexadecimal is (A) ABE (B) DBC (C) DE5 (D) 9E7. **Key: C.**
41. **GATE 2002.** The decimal value 0.25 (A) is equivalent to the binary value 0.1 (B) is equivalent to the binary value 0.01 (C) is equivalent to the binary value 0.00111..... (D) cannot be represented precisely in binary. **Key: B.**
42. **GATE 2002.** The 2's complement representation of the decimal value $-15$ is (A) 1111 (B) 11111 (C) 111111 (D) 10001. **Key: D.**
43. **GATE 2004.** If $73_x$ (in base-$x$ number system) is equal to $54_y$ (in base-$y$ number system), the possible values of $x$ and $y$ are (A) 8, 16 (B) 10, 12 (C) 9, 13 (D) 8, 11. **Key: D.**
44. **GATE 2005.** The range of integers that can be represented by an $n$ bit 2's complement number system is (A) $-2^{n-1}$ to $(2^{n-1}-1)$ (B) $-(2^{n-1}-1)$ to $(2^{n-1}-1)$ (C) $-2^{n-1}$ to $2^{n-1}$ (D) $-(2^{n-1}+1)$ to $(2^{n-1}-1)$ **[restored]**. **Key: A.**
45. **GATE 2005.** The hexadecimal representation of $(657)_8$ is (A) 1AF (B) D78 (C) D71 (D) 32F **[restored subscript]**. **Key: A.**
46. **GATE 2007.** What is the maximum number of different Boolean functions involving $n$ Boolean variables? (A) $n^2$ (B) $2^n$ (C) $2^{2^n}$ (D) $2^{n^2}$ **[restored]**. **Key: C.**
47. **GATE 2007.** Suppose only one multiplexer and one inverter are allowed to be used to implement any Boolean function of $n$ variables. What is the minimum size of the multiplexer needed? (A) $2^n$ line to 1 line (B) $2^{n+1}$ line to 1 line (C) $2^{n-1}$ line to 1 line (D) $2^{n-2}$ line to 1 line **[restored]**. **Key: C.**
48. **GATE 2008.** In the IEEE floating point representation the hexadecimal value 0x00000000 corresponds to (A) the normalized value $2^{-127}$ (B) the normalized value $2^{-126}$ (C) the normalized value +0 (D) the special value +0. **Key: D.**
49. **GATE 2009.** What is the minimum number of gates required to implement the Boolean function $(AB+C)$ if we have to use only 2-input NOR gates? (A) 2 (B) 3 (C) 4 (D) 5. **Key: B.**
50. **GATE 2011.** The minimum number of D flip-flops needed to design a mod-258 counter is (A) 9 (B) 8 (C) 512 (D) 258. **Key: A.**

#### A6. GATE CS: Computer Organization & Architecture
Source: year-wise "GATE Solved Paper – CS" PDFs for 2005, 2008 and 2012 ([ec2_mywbut_cs2005], [ec2_mywbut_cs2008], [ec2_mywbut_cs2012]). Type: **GATE**. The answers come from each PDF's key, and we checked each one.

51. **GATE 2005 Q26.** Which one of the following is true for a CPU having a single interrupt request line and a single interrupt grant line? (A) Neither vectored interrupt nor multiple interrupting devices are possible (B) Vectored interrupts are not possible but multiple interrupting devices are possible (C) vectored interrupts and multiple interrupting devices are both possible (D) vectored interrupt is possible but multiple interrupting devices are not possible. **Key: B.**
52. **GATE 2005 Q27.** Normally user programs are prevented from handing I/O directly by I/O instructions in them. For CPUs having explicit I/O instructions, such I/O protection is ensured by having the I/O instructions privileged. In a CPU with memory mapped I/O, there is no explicit I/O instruction. Which one of the following is true for a CPU with memory mapped I/O? (A) I/O protection is ensured by operating system routine(s) (B) I/O protection is ensured by a hardware trap (C) I/O protection is ensured during system configuration (D) I/O protection is not possible. **Key: A.**
53. **GATE 2005 Q29.** Increasing the RAM of a computer typically improves performance because (A) Virtual memory increases (B) Larger RAMs are faster (C) Fewer page faults occur (D) Fewer segmentation faults occur. **Key: C.**
54. **GATE 2005 Q32.** Consider a direct mapped cache of size 32 KB with block size 32 bytes. The CPU generates 32 bit addresses. The number of bits needed for cache indexing and the number of tag bits are respectively (A) 10, 17 (B) 10, 22 (C) 15, 17 (D) 5, 17. **Key: A.**
55. **GATE 2005 Q34.** A device with data transfer rate 10 KB/sec is connected to a CPU. Data is transferred byte-wise. Let the interrupt overhead be 4 $\mu$sec **[restored]**. The byte transfer time between the device interface register and CPU or memory is negligible. What is the minimum performance gain of operating the device under interrupt mode over operating it under program controlled mode? (A) 15 (B) 25 (C) 35 (D) 45. **Key: B.**
56. **GATE 2005 Q35.** Consider a disk drive with the following specification: 16 surfaces, 512 tracks/surface, 512 sectors/track, 1 KB/sector, rotation speed 3000 rpm. The disk is operated in cycle stealing mode whereby whenever one 4 byte word is ready it is sent to memory; similarly, for writing, the disk interface reads a 4 byte word from the memory in each DMA cycle. Memory cycle time is 40 nsec. The maximum percentage of time that the CPU gets blocked during DMA operation is (A) 10 (B) 25 (C) 40 (D) 50. **Key: B.**
57. **GATE 2008 Q28.** Which of the following is/are true of the auto increment addressing mode? 1. It is useful in creating self relocating code 2. If it is included in an Instruction Set Architecture, then an additional ALU is required for effective address calculation 3. The amount of increment depends on the size of the data item accessed. (A) 1 only (B) 2 only (C) 3 only (D) 2 and 3 only. **Key: C.**
58. **GATE 2008 Q30.** For inclusion to hold between two cache level L1 and L2 in a multilevel cache hierarchy, which of the following are necessary? 1. L1 must be a write-through cache 2. L2 must be write-through cache 3. The associativity of L2 must be greater that of L1 4. The L2 cache must be at least as large as the L1 cache. (A) 4 only (B) 1 and 2 only (C) 1, 2 and 4 only (D) 1, 2, 3 and 4. **Key: A.**
59. **GATE 2008 Q31.** Which of the following are NOT true in a pipe lined processor? 1. Bypassing can handle all RAW hazards. 2. Register renaming can eliminate all register carried WAR hazards. 3. Control hazard penalties can be eliminated by dynamic branch prediction. (A) 1 and 2 only (B) 1 and 3 only (C) 2 and 3 only (D) 1, 2 and 3. **Key: D.**
60. **GATE 2012 Q19.** The amount of ROM needed to implement a 4 bit multiplier is (A) 64 bits (B) 128 bits (C) 1 Kbits (D) 2 Kbits. **Key: D.**
61. **GATE 2012 Q20.** Register renaming is done in pipelined processors (A) as an alternative to register allocation at compile time (B) for efficient access to function parameters and local variables (C) to handle certain kinds of hazards (D) as part of address translation. **Key: C.**
62. **GATE 2012 Q54–55 (linked).** A computer has a 256 KByte, 4-way set associative, write back data cache with block size of 32 Bytes. The processor sends 32 bit addresses to the cache controller. Each cache tag directory entry contains, in addition to address tag, 2 valid bits, 1 modified bit and 1 replacement bit. **Q54.** The number of bits in the tag field of an address is (A) 11 (B) 14 (C) 16 (D) 27. **Key: C.** **Q55.** The size of the cache tag directory is (A) 160 Kbits (B) 136 Kbits (C) 40 Kbits (D) 32 Kbits. **Key: A.**

#### A7. GATE CS: Operating Systems
Source: "GATE Solved Paper – CS: Operating System" chapter-wise PDF [ec2_mywbut_os]. Type: **GATE**. The answers come from the PDF key, and we checked each one.

63. **GATE 2001.** Consider a set of $n$ tasks with known run times $r_1, r_2, \ldots, r_n$ to be run on a uniprocessor machine. Which of the following processor scheduling algorithms will result in the maximum throughput? (A) Round-Robin (B) Shortest-Job-First (C) Highest-Response-Ratio-Next (D) First-come-First-Served. **Key: B.**
64. **GATE 2001.** Consider a virtual memory system with FIFO page replacement policy. For an arbitrary page access pattern, increasing the number of page frames in main memory will (A) Always decrease the number of page faults (B) Always increase the number of page faults (C) Sometimes increase the number of page faults (D) Never affect the number of page faults. **Key: C.**
65. **GATE 2002.** Which of the following scheduling algorithms is non-preemptive? (A) Round Robin (B) First-In First-Out (C) Multilevel Queue Scheduling (D) Multilevel Queue Scheduling with Feedback. **Key: B.**
66. **GATE 2003.** In a system with 32 bit virtual addresses and 1 KB page size, use of one-level page tables for virtual to physical address translation is not practical because of (A) the large amount of internal fragmentation (B) the large amount of external fragmentation (C) the large memory overhead in maintaining page tables (D) the large computation overhead in the translation process. **Key: C.**
67. **GATE 2004.** Consider the following set of processes, with the arrival times and the CPU-burst times given in milliseconds: P1 (0, 5), P2 (1, 3), P3 (2, 3), P4 (4, 1). What is the average turnaround time for these processes with the preemptive shortest remaining processing time first (SRPT) algorithm? (A) 5.50 (B) 5.75 (C) 6.00 (D) 6.25. **Key: A.**
68. **GATE 2007 (common data).** A process has been allocated 3 page frames. Assume that none of the pages of the process are available in the memory initially. The process makes the following sequence of page references (reference string): 1, 2, 1, 3, 7, 4, 5, 6, 3, 1. If optimal page replacement policy is used, how many page faults occur for the above reference string? (A) 7 (B) 8 (C) 9 (D) 10. **Key: A.** Follow-up: Least Recently Used (LRU) page replacement policy is a practical approximation to optimal page replacement. For the above reference string, how many more page faults occur with LRU than with the optimal page replacement policy? (A) 0 (B) 1 (C) 2 (D) 3. **Key: C.**
69. **GATE 2009.** Consider a disk system with 100 cylinders. The requests to access the cylinders occur in following sequence: 4, 34, 10, 7, 19, 73, 2, 15, 6, 20. Assuming that the head is currently at cylinder 50, what is the time taken to satisfy all requests if it takes 1 ms to move from one cylinder to adjacent one and shortest seek time first policy is used? (A) 95 ms (B) 119 ms (C) 233 ms (D) 276 ms. **Key: B.**
70. **GATE 2009.** A multilevel page table is preferred in comparison to a single level page table for translating virtual address to physical address because (A) It reduces the memory access time to read or write a memory location (B) It helps to reduce the size of page table needed to implement the virtual address space of a process (C) It is required by the translation lookaside buffer (D) It helps to reduce the number of page faults in page replacement algorithms. **Key: B.**
71. **GATE 2010.** A system uses FIFO policy for page replacement. It has 4 page frames with no pages loaded to begin with. The system first accesses 100 distinct pages in some order and then accesses the same 100 pages but now in the reverse order. How many page faults will occur? (A) 196 (B) 192 (C) 197 (D) 195. **Key: A.**
72. **GATE 2011.** Let the page fault service time be 10 ms in a computer with average memory access time being 20 ns. If one page fault is generated for every $10^6$ memory accesses **[restored]**, what is the effective access time for the memory? (A) 21 ns (B) 30 ns (C) 23 ns (D) 35 ns. **Key: B.**
73. **GATE 2011.** Consider the following table of arrival time and burst time for three processes P0 (0 ms, 9 ms), P1 (1 ms, 4 ms), P2 (2 ms, 9 ms). The pre-emptive shortest job first scheduling algorithm is used. Scheduling is carried out only at arrival or completion of processes. What is the average waiting time for the three processes? (A) 5.0 ms (B) 4.33 ms (C) 6.33 ms (D) 7.33 ms. **Key: A.**
74. **GATE 2012.** A process executes the code `fork(); fork(); fork();` The total number of child processes created is (A) 3 (B) 4 (C) 7 (D) 8. **Key: C.**
75. **GATE 2012.** Consider the virtual page reference string 1, 2, 3, 2, 4, 1, 3, 2, 4, 1 on a demand paged virtual memory system running on a computer system that has main memory size of 3 page frames which are initially empty. Let LRU, FIFO and OPTIMAL denote the number of page faults under the corresponding page replacement policy. Then (A) OPTIMAL < LRU < FIFO (B) OPTIMAL < FIFO < LRU (C) OPTIMAL = LRU (D) OPTIMAL = FIFO. **Key: B.**

### B. Computer Networks

#### B1. NEC Registration Exam: official Model Question, Computer Engineering (ACtE)
Source and type as in A1 [ec2_nec_actemodel]. No answer key; the "Expected" lines are ours.

76. **Q25.** Which of the following is an example of a physical layer protocol?
    a) Ethernet  b) TCP  c) HTTP  d) ISP
    Expected (ours): a.
77. **Q26.** The PPP of the OSI model operates at ---------------
    a) Physical layer  b) Data link layer  c) Network layer  d) Transport layer
    Expected (ours): b.
78. **Q27.** Which of the following is a type of routing algorithm used in the network layer?
    a) Link-state routing  b) Distance-vector routing  c) Path-vector routing  d) All of the above.
    Expected (ours): d.
79. **Q28.** Which protocol is responsible for error detection and correction at the transport layer?
    a) TCP  b) UDP  c) ICMP  d) ARP
    Expected (ours): a.
80. **Q29.** Which application layer protocol is used for sending and receiving emails?
    a) HTTP  b) FTP  c) SMTP  d) POP
    Expected (ours): c. (POP is retrieval only.)
81. **Q30.** Which of the following is not a common type of firewall?
    a) Packet-filtering firewall  b) Stateful inspection firewall  c) Proxy firewall  d) Encryption firewall
    Expected (ours): d.
82. **Q78.** Which protocol provides connectionless, unreliable service?
    a. TCP  b. UDP  c. ICMP  d. HTTP
    Expected (ours): b.
83. **Q79.** Which command is used in Windows to view the ARP cache?
    a. ipconfig  b. arp -a  c. ping  d. netstat
    Expected (ours): b.
84. **Q80.** Port number 25 is associated with which protocol?
    a) HTTP  b) FTP  c) SMTP  d) Telnet
    Expected (ours): c.
85. **Q81.** What does FTP stand for?
    a) File Transfer Protocol  b) Fast Transfer Protocol  c) File Transmission Process  d) File Transfer Program
    Expected (ours): a.
86. **Q82.** Which layer of the OSI model does SSL operate on?
    a) Application  b) Transport  c) Network  d) Data Link
    Expected (ours): b. Textbooks disagree (some say session/presentation); among these options, "Transport" is the usual intended answer.

#### B2. NEC Model Question, AExE/ECIE (Scribd upload, decoded)
Source and type as in A2 [ec2_scribd_necec]. No answer key.

87. **Q25.** If you use either Telnet or FTP, which is the highest layer you are using to transmit data?
    a. Presentation  b. Application  c. Session  d. Transport
    Expected (ours): b.
88. **Q26.** In Ethernet CSMA/CD, the special bit sequence is transmitted by media access management to handle collision is called____________.
    a. Preamble  b. Postamble  c. Jam  d. Jitter
    Expected (ours): c.
89. **Q27.** An IPv4 address is a _______ __ address, which is categorized into different IP classes.
    a. 256 bits  b. 128 bits  c. 16 bits  d. 32 bits
    Expected (ours): d.

#### B3. NEC licence memory-based (Yashi Academy, 2080/08)
Source and type as in A3 [ec2_yashi_scribd]. The answers are the source's ✓ marks.

90. Which OSI layer is responsible for binary transmission? a) Data Link layer b) Network layer c) Physical layer d) Transport layer. **Answer: c.**
91. What does distance vector routing depend on? a) Hop counts b) Bandwidth c) Latency d) IP addresses. **Answer: a.**
92. What causes propagation delay? a) Network congestion b) Router processing time c) Distance between routers d) Packet size. **Answer: c.**

#### B4. GATE CS: Computer Networks
Source: "GATE Solved Paper – CS: Computer Network" chapter-wise PDF [ec2_mywbut_cn], https://www.mywbut.com/gate/gate%20chapter%20wise%20solved%20papers/cs/Computer%20Network.pdf. Type: **GATE**. The answers come from the PDF key, and we checked each one.

93. **GATE 2004.** Which of the following is NOT true with respective to a transparent bridge and a router? (A) Both bridge and router selectively farward data packets (B) A bridge uses IP addresses while a router uses MAC addresses (C) A bridge builds up its routing table by inspecting incoming packets (D) A router can connect between a LAN and a WAN. **Key: B.**
94. **GATE 2004.** The routing table of a router is shown below: 128.75.43.0 / 255.255.255.0 → Eth 0; 128.75.43.0 / 255.255.255.128 → Eth 1; 192.12.17.5 / 255.255.255.255 → Eth 3; default → Eth 2. On which interface will the router farward packets addressed to destinations 128.75.43.16 and 192.12.17.10 respectively? (A) Eth 1 and Eth 2 (B) Eth 0 and Eth 2 (C) Eth 0 and Eth 3 (D) Eth 1 and Eth 3. **Key: A.**
95. **GATE 2005.** Packets of the same session may be routed through different paths in (A) TCP, but not UDP (B) TCP and UDP (C) UDP but not TCP (D) Neither TCP, nor UDP. **Key: B.**
96. **GATE 2005.** The address resolution protocol (ARP) is used for (A) Finding the IP address from the DNS (B) Finding the IP address of the default gateway (C) Finding the IP address that corresponds to a MAC address (D) Finding the MAC address that corresponds to an IP address. **Key: D.**
97. **GATE 2005.** The maximum window size for data transmission using the selective reject protocol with $n$-bit frame sequence numbers is (A) $2^n$ (B) $2^{n-1}$ (C) $2^n-1$ (D) $2^{n-2}$ **[restored]**. **Key: B.**
98. **GATE 2005.** In a network of LANs connected by bridges, packets are sent from one LAN to another through intermediate bridges. Since more than one path may exist between two LANs, packets may have to be routed through multiple bridges. Why is the spanning tree algorithm used for bridge-routing? (A) For shortest path routing between LANs (B) For avoiding loops in the routing paths (C) For fault tolerance (D) For minimizing collisions. **Key: B.**
99. **GATE 2005.** Suppose the round trip propagation delay for a 10 Mbps Ethernet having 48-bit jamming signal is 46.4 $\mu$s **[restored]**. The minimum frame size is: (A) 94 (B) 416 (C) 464 (D) 512. **Key: D.**
100. **GATE 2006.** Station A uses 32 byte packets to transmit messages to Station B using a sliding window protocol. The round trip delay between A and B is 80 milliseconds and the bottleneck bandwidth on the path between A and B is 128 kbps. What is the optimal window size that A should use? (A) 20 (B) 40 (C) 160 (D) 320. **Key: B.**
101. **GATE 2006.** Station A needs to send a message consisting of 9 packets to Station B using a sliding window (window size 3) and go-back-n error control strategy. All packets are ready and immediately available for transmission. If every 5th packet that A transmits gets lost (but no acks from B ever get lost), then what is the number of packets that A will transmit for sending the message to B? (A) 12 (B) 14 (C) 16 (D) 18. **Key: C.**
102. **GATE 2007.** Which one of the following uses UDP as the transport protocol? (A) HTTP (B) Telnet (C) DNS (D) SMTP. **Key: C.**
103. **GATE 2007.** There are $n$ stations in a slotted LAN. Each station attempts to transmit with a probability $p$ in each time slot. What is the probability that ONLY one station transmits in a given time slot? (A) $np(1-p)^{n-1}$ (B) $(1-p)^{n-1}$ (C) $p(1-p)^{n-1}$ (D) $1-(1-p)^{n-1}$ **[restored]**. **Key: A.**
104. **GATE 2007.** The message 11001001 is to be transmitted using the CRC polynomial $x^3+1$ to protect it from errors. The message that should be transmitted is: (A) 11001001000 (B) 11001001011 (C) 11001010 (D) 110010010011. **Key: B.**
105. **GATE 2007.** Match the following: P. SMTP, Q. BGP, R. TCP, S. PPP with 1. Application layer, 2. Transport layer, 3. Data link layer, 4. Network layer, 5. Physical layer. (A) P-2, Q-1, R-3, S-5 (B) P-1, Q-4, R-2, S-3 (C) P-1, Q-4, R-2, S-5 (D) P-2, Q-4, R-1, S-3. **Key: B.**
106. **GATE 2008.** If a class B network on the Internet has a subnet mask of 255.255.248.0, what is the maximum number of hosts per subnet? (A) 1022 (B) 1023 (C) 2046 (D) 2047. **Key: C.**
107. **GATE 2008.** A computer on a 10 Mbps network is regulated by a token bucket. The token bucket is filled at a rate of 2 Mbps. It is initially filled to capacity with 16 Megabits. What is the maximum duration for which the computer can transmit at the full 10 Mbps? (A) 1.6 seconds (B) 2 seconds (C) 5 seconds (D) 8 seconds. **Key: B.**
108. **GATE 2008.** In the slow start phase of the TCP congestion control algorithm, the size of the congestion window (A) Does not increase (B) Increases linearly (C) Increases quadratically (D) Increases exponentially. **Key: D.**
109. **GATE 2010.** Suppose computers A and B have IP addresses 10.105.1.113 and 10.105.1.91 respectively and they both use the same netmask N. Which of the values of N given below should not be used if A and B should belong to the same network? (A) 255.255.255.0 (B) 255.255.255.128 (C) 255.255.255.192 (D) 255.255.255.224. **Key: D.**
110. **GATE 2012.** In the IPv4 addressing format, the number of networks allowed under Class C addresses is (A) $2^{14}$ (B) $2^{7}$ (C) $2^{21}$ (D) $2^{24}$ **[restored]**. **Key: C.**
111. **GATE 2012.** An Internet Service Provider (ISP) has the following chunk of CIDR-based IP addresses available with it: 245.248.128.0/20. The ISP wants to give half of this chunk of addresses to Organization A, and a quarter to Organization B, while retaining the remaining with itself. Which of the following is a valid allocation of addresses to A and B? (A) 245.248.136.0/21 and 245.248.128.0/22 (B) 245.248.128.0/21 and 245.248.128.0/22 (C) 245.248.132.0/22 and 245.248.132.0/21 (D) 245.248.136.0/24 and 245.248.132.0/21. **Key: A.** (The PDF text shows "254.248…" in the stem, which is an extraction or typo error.)
112. **GATE 2012.** The Protocol Data Unit (PDU) for the application layer in the Internet stack is (A) Segment (B) Datagram (C) Message (D) Frame. **Key: C.**

**Count:** 112 items. Computer Architecture block (A1–A7): 75. Networks (B1–B4): 37.
By type: NEC-licence official model (ACtE) 29; NEC-licence model (AExE, Scribd upload) 13; NEC-licence memory-based (Yashi) 8; NEC-prep community bank 6; GATE 56 (DL 11, COA 12, OS 13, CN 20; multi-part linked items counted once); IOE-MSc-past-memory 0; IOE-official-model 0; coaching EC model 0; PSC 0.

---

## High-yield formulas & facts

### Number systems and codes
- $n$-bit ranges: unsigned $[0, 2^n-1]$; sign-magnitude and 1's complement $[-(2^{n-1}-1), 2^{n-1}-1]$ (two zeros); 2's complement $[-2^{n-1}, 2^{n-1}-1]$.
- 2's complement = invert + 1. Shortcut: copy bits from the LSB up to and including the first 1, then invert the rest. Sign extension replicates the MSB.
- Overflow in 2's-complement addition happens when $c_{n} \oplus c_{n-1} = 1$, which is the same as two operands of the same sign giving a result of the opposite sign. The final carry is discarded (AExE Q8).
- In 1's-complement addition the end-around carry is added to the LSB.
- Base conversion: octal ↔ binary in groups of 3 bits, hex ↔ binary in groups of 4. Example: $(657)_8 = (1\,1010\,1111)_2 = (1AF)_{16}$.
- Decimal digits of an $n$-bit number: $d \approx n\log_{10}2 \approx 0.3n$.
- BCD: 4 bits per digit; add 6 when the digit sum is > 9. Gray code: $g_i = b_{i+1} \oplus b_i$, MSB unchanged.
- ASCII: lower case = upper case OR 0100000 (bit 5).
- IEEE-754 single precision: 1|8|23, bias 127, value $(-1)^s(1.f)2^{e-127}$. $e=0, f=0 \Rightarrow \pm 0$ (special); $e=255, f=0 \Rightarrow \pm\infty$; $e=255, f\ne0 \Rightarrow$ NaN. Double precision: 1|11|52, bias 1023.

### Boolean algebra, gates, combinational logic
- Number of Boolean functions of $n$ variables: $2^{2^n}$.
- Universal gates. NAND counts: NOT 1, AND 2, OR 3, NOR 4, XOR 4, XNOR 5. NOR counts: NOT 1, OR 2, **AND 3** (NEC Q65), NAND 4, XNOR 4, XOR 5.
- Minterm ↔ SOP, maxterm ↔ POS (AExE Q7). In a K-map, adjacent cells differ in one variable; use don't-cares only when they enlarge a group.
- A $2^n{:}1$ MUX implements any $n$-variable function; with one inverter, a $2^{n-1}{:}1$ MUX is enough (GATE 2007).
- An $n{:}2^n$ decoder plus OR gates gives any SOP. Encoders are built from OR gates (NEC recall).
- Decoder trees: a 6-to-64 decoder from 3-to-8 decoders needs $8+1=9$.
- Full adder: $S=A\oplus B\oplus C$, $C_{out}=AB+C(A\oplus B)$. CLA: $G_i=A_iB_i$, $P_i=A_i\oplus B_i$, $C_{i+1}=G_i+P_iC_i$.
- Ripple-carry delay grows as $O(n)$; CLA delay is constant (about 4 gate levels).
- ROM for an $m$-bit × $m$-bit multiplier: $2^{2m}$ words × $2m$ bits. For 4-bit: $2^8\times 8 = 2$ Kbit (GATE 2012).

### Sequential logic
- SR NOR latch: S=R=1 is invalid. SR NAND latch: S̄=R̄=0 is invalid (forces Q=Q̄=1). JK with J=K=1 toggles; T FF $Q^+=T\oplus Q$; D FF $Q^+=D$.
- An SR latch is a bistable multivibrator (NEC recall).
- Characteristic equations: JK $Q^+=J\bar Q+\bar K Q$; SR $Q^+=S+\bar R Q$ (with $SR=0$).
- Master–slave: the master is enabled on clock high and the slave on clock low, so the output changes on the falling edge (AExE Q9). This cures the race-around condition.
- Counters: mod-$N$ needs $\lceil\log_2 N\rceil$ flip-flops (mod-258 needs 9). $n$ cascaded T/JK FFs divide $f$ by $2^n$.
- Ring counter: $n$ states. Johnson (twisted-ring) counter: $2n$ states.
- Asynchronous (ripple) counter delay is $n\,t_{pd}$; a synchronous counter has a single $t_{pd}$.

### A/D and D/A conversion
- Resolution (step) $= V_{FS}/2^n$ for the LSB step; some texts use $V_{FS}/(2^n-1)$, so check the definition. % resolution $=100/(2^n-1)$.
- Quantisation error $=\pm\tfrac12$ LSB. SQNR $\approx 6.02n+1.76$ dB.
- R-2R ladder needs only two resistor values. A binary-weighted DAC needs an $R:2^{n-1}R$ spread.
- ADC types by speed: flash (fastest, $2^n-1$ comparators) > SAR ($n$ clock cycles) > dual-slope (slowest, best noise rejection).
- A counter-ramp ADC takes up to $2^n$ clocks.

### Memory
- Chip arrays: number of chips $= \dfrac{\text{total words}\times\text{total width}}{\text{chip words}\times\text{chip width}}$. Example: $256K\times1$ chips for 1 MB gives $\frac{1M\times8}{256K\times1}=32$.
- Address lines $=\log_2(\text{words})$.
- Cache address split (byte-addressable, address width $A$, cache $C$ bytes, block $B$ bytes, $k$-way):
  - offset $=\log_2 B$
  - lines $=C/B$; sets $=C/(B\cdot k)$
  - index $=\log_2(\text{sets})$; tag $=A-\text{index}-\text{offset}$
  - Direct-mapped: $k=1$. Fully associative: index = 0.
  - Example: 32 KB, 32 B block, DM, 32-bit address → offset 5, index 10, tag 17 (GATE 2005).
- Tag directory size = lines × (tag + valid + dirty + replacement bits). Example: GATE 2012, $8192\times(16+4)=160$ Kbit.
- AMAT $= h\,t_c + (1-h)(t_c + t_m)$ for hierarchical access, or $h\,t_c+(1-h)t_m$ for simultaneous access. **Check which model the question assumes.**
- Two-level AMAT $= t_{L1} + m_1\,(t_{L2} + m_2\,t_{M})$.
- Write policies: write-through (often with a write buffer) and write-back (dirty bit). On a miss: write-allocate or no-write-allocate. "Write within" is not a policy (AExE Q20).
- Replacement policies: LRU, FIFO, random, LFU. Cache inclusion requires $|L2|\ge|L1|$ (GATE 2008).
- RAM/ROM: SRAM is a 6-transistor flip-flop cell (fast, cache). DRAM is 1 transistor + 1 capacitor and needs refresh (main memory).
- ROM family: mask ROM; PROM (one-time programmable, fuses); EPROM (UV-erased); EEPROM (electrically erased byte-wise, Fowler–Nordheim tunnelling); Flash (block erase).
- Virtual memory: #pages $=2^{VA}/P$. Page-table size = #pages × PTE size. Frame bits $= PA-\log_2P$.
- TLB EAT $= h(t_{TLB}+t_m) + (1-h)(t_{TLB} + (L+1)t_m)$, where $L$ is the number of page-table levels.
- With page faults: EAT $=(1-p)t_m + p\,t_{fault}$. Example: $p=10^{-6}$, 10 ms service, 20 ns access → 30 ns (GATE 2011).
- Multilevel page tables reduce the memory spent on page tables, not the access time.
- Belady's anomaly occurs only with FIFO (not with stack algorithms such as LRU or OPT).
- Disk: average rotational latency $= \tfrac12 \times 60/\text{rpm}$; for 6000 rpm that is 5 ms. Access time = seek + latency + transfer.

### Instruction set, CPU, pipelining, I/O
- Addressing modes: immediate, direct, indirect, register, register-indirect, indexed ($EA=X+R$), base, relative ($EA=PC+d$), auto-increment/decrement. Arrays use indexed mode, `*p++` uses auto-increment, and pointers use indirect mode.
- RISC: fixed-length instructions, load/store, many registers, hardwired control, about 1 CPI. CISC: variable-length instructions, many addressing modes, microprogrammed control.
- Pipeline with $k$ stages, $n$ instructions, cycle $\tau$:
  - $T_{pipe}=(k+n-1)\tau$ and $T_{nonpipe}=nk\tau$
  - speed-up $S=\dfrac{nk}{k+n-1}\to k$ as $n\to\infty$; efficiency $=S/k$; throughput $=n/T$
  - With unequal stages, $\tau=\max(\text{stage})+\text{latch delay}$.
  - With stalls: $S=\dfrac{\text{CPI}_{ideal}\times k}{\text{CPI}_{ideal}+\text{stalls/instr}}$, where the ideal CPI is 1 (NEC Q74).
- Hazards: structural, data (RAW true dependence; WAR/WAW name dependences, removed by register renaming) and control (branches).
- Remedies: forwarding/bypassing (cannot remove all RAW, e.g. a load-use hazard), stalls, branch prediction, delayed branch.
- CPU time $= IC\times CPI\times T_{clk}$; MIPS $= f/(CPI\times10^6)$; Amdahl: $S=\dfrac{1}{(1-f)+f/s}$.
- Instruction formats (expanding opcode): count the opcode space level by level, with $2^{\text{opcode bits}}$ total patterns.
- I/O modes: programmed (polling), interrupt-driven, DMA (burst, cycle-stealing, transparent). During DMA the CPU is bypassed or put on hold, and data moves directly between I/O and memory.
- Cycle-stealing % blocked = (memory cycle time × word transfer rate).
- Interrupts: the ISR runs after the current instruction completes. Vectored versus polled (daisy chain).
- 8085: 5 hardware interrupts (TRAP non-maskable, RST 7.5, 6.5, 5.5, INTR) plus 8 software RSTs. I/O space is 256 ports (8-bit addresses). 16-bit address bus, 64 KB.
- 8086: 16-bit data bus, 20-bit address bus (1 MB).

### OS
- Process states: new, ready, running, waiting, terminated. Threads share code, data and files but each has its own registers and stack.
- Scheduling: turnaround = completion − arrival; waiting = turnaround − burst; response = first run − arrival.
  - SJF/SRTF minimise average waiting time but can starve long jobs.
  - RR: larger quantum behaves like FCFS; smaller quantum means more context switches.
  - FCFS has the convoy effect.
- `fork()` called $n$ times creates $2^n-1$ children.
- Deadlock: the four Coffman conditions are mutual exclusion, hold-and-wait, no preemption and circular wait.
  - Prevention breaks one of the conditions. Avoidance uses the Banker's algorithm (safe state). Detection and recovery is the third option.
  - With $n$ processes each needing at most $m$ units, deadlock is impossible if $R \ge n(m-1)+1$.
- Synchronisation: a critical-section solution needs mutual exclusion, progress and bounded waiting. Semaphores: $P$/wait decrements, $V$/signal increments. Peterson's solution handles 2 processes; test-and-set is also used.
- Page replacement: OPT ≤ LRU in faults (usually); FIFO suffers from Belady's anomaly.
- Disk scheduling: FCFS, SSTF, SCAN, C-SCAN, LOOK.
- File allocation: contiguous, linked, indexed. The Unix inode uses direct pointers plus single, double and triple indirect blocks. Max file size $=(d + n + n^2 + n^3)\times B$ with $n = B/\text{addr size}$.

### Networks
- Layers (OSI): Physical (bits, signals, Ethernet PHY), Data-link (framing, MAC, PPP, HDLC, switches/bridges), Network (IP, ICMP, routing, routers), Transport (TCP/UDP, ports), Session, Presentation, Application (HTTP, SMTP, DNS, FTP).
- PDU names: bits → frame → packet/datagram → segment (TCP) or user datagram (UDP) → message (application).
- Delays: $T_t = L/R$; $T_p = d/v$ with $v\approx 2\times10^8$ m/s in copper or fibre. One bit occupies a length of $v/R$ (GATE 2007: at 10 Mbps and 200 m/µs that is 20 m).
- Bandwidth-delay product $= R\times RTT$. Optimal window $= R\cdot RTT / L$ (GATE 2006: $128\text{k}\times0.08/256 = 40$).
- Store-and-forward over $h$ hops with $n$ packets: $T = (n+h-1)T_t + h\,T_p$.
- Flow control, with $a = T_p/T_t$:
  - Stop-and-wait: $\eta = \dfrac{1}{1+2a}$.
  - Sliding window $W$: $\eta = \min\!\left(1, \dfrac{W}{1+2a}\right)$.
  - Go-Back-N: $W \le 2^n-1$. Selective repeat: $W \le 2^{n-1}$.
  - Sequence-number bits needed: $\lceil\log_2(1+2a)\rceil$ for GBN-full pipe (GATE 2009 style).
  - Throughput $= \eta R$.
- Error detection and correction:
  - Parity detects odd numbers of errors.
  - Hamming: to detect $d$ errors you need $d_{min} \ge d+1$; to correct $t$ errors you need $d_{min} \ge 2t+1$. Check bits $r$ satisfy $2^r \ge m+r+1$ (example: 7-bit data needs 4).
  - CRC: append $\deg G$ zeros, divide mod 2, and the remainder replaces the zeros. $G(x)$ containing the factor $(x+1)$ detects all odd-bit errors. CRC detects all burst errors of length $\le \deg G$.
  - Internet checksum: 16-bit 1's-complement sum, then complement.
- Async framing: start + data + parity + stop bits, so efficiency = data bits / total bits (NEC bank: 7/11).
- Manchester encoding: baud rate = 2 × bit rate, i.e. the bit rate is half the baud rate.
- MAC protocols:
  - Pure ALOHA $S = Ge^{-2G}$, max $1/(2e)\approx18.4\%$ at $G=0.5$.
  - Slotted ALOHA $S=Ge^{-G}$, max $1/e\approx36.8\%$ at $G=1$.
  - P(exactly one of $n$ transmits) $= np(1-p)^{n-1}$.
  - CSMA/CD: $L_{min} = 2\,T_p\,R$. Classic Ethernet: 64-byte (512-bit) minimum frame and 1500-byte MTU. In GATE 2005 the minimum frame is $46.4\,\mu s\times10$ Mbps $+$ 48-bit jam $=464+48=512$ bits. Binary exponential backoff: after the $k$-th collision, wait $r\in[0,2^k-1]$ slots. A jam signal is sent on collision (AExE Q26).
  - CSMA/CD efficiency $\approx 1/(1+6.44a)$.
- Switching: circuit switching (setup + reserved bandwidth) versus packet switching (datagram or virtual circuit). Hub = L1, switch/bridge = L2 (MAC learning, spanning tree to avoid loops), router = L3.
- IPv4 (32-bit):
  - Classes: A 1–126 (/8), B 128–191 (/16), C 192–223 (/24), D 224–239 multicast, E 240–255.
  - Network counts: A $2^7$, B $2^{14}$, C $2^{21}$.
  - Hosts per subnet $=2^{h}-2$; subnets $=2^{s}$ (or $2^s-2$ in the old convention; GATE 2007 used 62).
  - Mask arithmetic: block size $=256-\text{mask octet}$. Network address = IP AND mask. Broadcast address = network OR (NOT mask).
  - Same network iff (IP1 AND mask) = (IP2 AND mask), checked from each host's own mask.
  - Longest-prefix match for forwarding.
  - Private ranges: 10/8, 172.16/12, 192.168/16. Loopback 127/8.
  - CIDR: splitting a /20 into halves gives /21s and into quarters gives /22s, and blocks must align on their size.
- Fragmentation: offset is in 8-byte units; each fragment payload is a multiple of 8 except the last. MF flag, DF flag, TTL (prevents looping).
- Routing:
  - Distance vector (Bellman–Ford, RIP, hop count, max 15) suffers from count-to-infinity. Fixes are split horizon and poison reverse.
  - Link state (Dijkstra, OSPF) floods LSPs.
  - Path vector: BGP (inter-AS).
- TCP: connection-oriented, reliable, byte-stream. Three-way handshake (SYN, SYN-ACK, ACK); 20–60 B header; 32-bit sequence number; 16-bit window (scaling extends it).
- UDP: connectionless, 8 B header. Used by DNS, DHCP, SNMP, TFTP, RTP.
- TCP congestion control:
  - Slow start doubles cwnd per RTT (exponential) up to ssthresh, then congestion avoidance adds 1 MSS per RTT (AIMD).
  - On a timeout: ssthresh = cwnd/2, cwnd = 1 MSS. On 3 duplicate ACKs (Reno): fast retransmit and fast recovery, cwnd = ssthresh.
- Token bucket: max burst time $= C/(M-\rho)$ (GATE 2008: $16/(10-2)=2$ s).
- Well-known ports:
  - FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, DHCP 67/68, TFTP 69, HTTP 80
  - POP3 110, NTP 123, IMAP 143, SNMP 161/162, BGP 179, HTTPS 443, SMTP-submission 587, SMTPS 465, IMAPS 993, POP3S 995.
- Email: SMTP pushes mail (client → server and server → server); POP3/IMAP pull it; webmail uses HTTP.
- ARP maps IP → MAC (Windows: `arp -a`). RARP/DHCP give an IP from a MAC. ICMP is used by ping and traceroute.
- Security:
  - Symmetric ciphers: DES 56-bit key, AES 128/192/256.
  - RSA: $n=pq$, $\phi=(p-1)(q-1)$, $ed\equiv1 \pmod{\phi}$, $C=M^e \bmod n$, $M = C^d \bmod n$.
  - Digital signature: sign with the private key, verify with the public key. Hashes: MD5 128-bit, SHA-1 160-bit.
  - Firewalls: packet-filter, stateful, proxy/application gateway (there is no "encryption firewall").
  - IPSec: transport mode or tunnel mode, with AH or ESP. SSL/TLS sits above TCP.

---

## Patterns & frequency

Evidence is thin, because no IOE M.Sc. EC paper is public. The observations below come from the official IOE weights, the NEC ACtE/AExE model sets and the GATE topic spread.

1. **Weight.** About 10 Section-B marks go to Computer Architecture (which covers digital logic, memory, ISA, OS and applications) and about 5 to Networks. That is 15 of 50, the largest share of Section B together with Electronics (10).
2. **NEC model style (the best proxy for B.E.-level, 1-mark, 4-option items).** Questions are short and definitional, with almost no numericals.
   - COA in the ACtE set: CU purpose, cache replacement, DMA modes, ISR timing, instruction set, ideal CPI, cache size trade-off, DMA path.
   - Digital: 2's complement, universal-gate count (NOR→AND = 3), unsigned range.
   - OS: mutual exclusion, race condition, page fault.
   - Networks: layer placement (Ethernet, PPP, SSL), routing types, TCP vs UDP, SMTP port 25, ARP command, FTP expansion, firewall types.
   - The AExE set adds JK master–slave, minterm/SOP, the final carry in 2's complement, control bus, DMA and cycle stealing, multiple interrupts, CISC, cache write policies, CSMA/CD jam, and IPv4 = 32 bits.
3. **Recurring NEC recall topics (2080 Mangsir):** SR FF = bistable, pipelining = assembly line, 8085 interrupt count (13 = 5 HW + 8 SW), decoder/encoder building blocks, physical layer function, DV metric = hop count, propagation delay ∝ distance.
4. **Most repeated GATE CS concepts that work as 1-mark MCQs:**
   - DL: 2's-complement ranges and representation; base conversion; universal-gate counts; MUX-as-function-generator; FF count for mod-N.
   - COA: cache index/tag split (almost every year); tag-directory size; pipeline hazards/renaming; DMA cycle-stealing %; interrupt vs polled gain; addressing modes.
   - OS: page-replacement fault counts and Belady; scheduling averages (SRTF/SJF/RR); EAT with TLB and page faults; fork count; multilevel paging.
   - CN: subnet/same-network tests and hosts per mask; CIDR allocation; CSMA/CD minimum frame; sliding-window optimal size and efficiency; GBN/SR window limits; CRC remainder; slotted-ALOHA probability; protocol–layer matching; ARP/DNS-over-UDP; TTL purpose; TCP slow start.
5. **Likely IOE mix (an inference, not evidence).** Mostly conceptual NEC-style items, plus 2–4 quick numericals: 2's complement or base conversion, cache tag/index bits or AMAT, pipeline speed-up, subnet host count or same-subnet check, stop-and-wait or sliding-window efficiency, CRC, or Hamming check bits.
   - A/D and D/A appears in both the Electronics and Computer Architecture lists. Expect resolution, step size and flash comparator count.
   - Expect ports and protocol layers in nearly every networks block.
6. **Traps seen in sources.**
   - Ambiguous NEC stems (DMA "interrupt mode", SSL layer, CISC "stored in").
   - Community and coaching keys that are wrong (gitbook Q122).
   - Old-versus-new subnet counting conventions ($2^s$ vs $2^s-2$).
   - Hierarchical-versus-simultaneous AMAT formulas.

---

## Sources consulted (including dead ends)

**Used:**
- NEC official ACtE model question PDF (100 Qs, Nov 2025): https://nec.gov.np/uploads/Model%20Question%20Registration/1763714765897_Model%20question%20of%20Computer%20Engineering.pdf. No answer key. [ec2_nec_actemodel]
- Older 60-Q NEC computer model on Scribd: https://www.scribd.com/document/728307326/model-question-computer-engineering and https://www.scribd.com/document/659226358/model-qu. Its text is identical to Q1–60 of the official PDF. [ec2_scribd_necmodel_old]
- NEC E/C/IE model on Scribd (font-obfuscated, decoded by substitution): https://www.scribd.com/document/871587873/E-C-IE [ec2_scribd_necec]
- Yashi Academy NEC Computer past questions 2080/08: https://www.scribd.com/document/974979735/Yashi-Academy-Computer-Past-Questions. A related Studocu version also exists: https://www.studocu.com/row/document/.../nec-computer-engineering-past-exam-questions-yashi-academy/151768326 [ec2_yashi_scribd]
- BCT Past Question Collection 2080: https://www.scribd.com/document/929952049/Computer-Engineering-Nec-Past-Questions [ec2_bct2080_scribd]
- nec-license GitBook, COA set-3: https://nec-license.gitbook.io/books/4.-computer-organization-and-embedded-system/mcqs/set-3. The page is partially elided in extraction. [ec2_gitbook_coa3]
- mywbut GATE CS chapter-wise solved papers (with answer keys): Computer Network, Digital Logic and Operating System. Year-wise papers 2005, 2008, 2010 and 2012 (2010 was read but not used). [ec2_mywbut_cn], [ec2_mywbut_dl], [ec2_mywbut_os], [ec2_mywbut_cs2005], [ec2_mywbut_cs2008], [ec2_mywbut_cs2012]
- EC syllabus (edusanjal) [ec2_edusanjal_ecsyll]; IOE brochure 2080 [ec2_ioe_brochure2080]; ioeagrineer blog with the 2078 exam format [ec2_ioeagrineer_2078].
- EngineeringNepal NEC page, used only for the exam pattern (60×1 + 20×2 up to 2023; 100×1 from the Nov 2025 model). Its questions are self-written and rewritten, so none were taken. [ec2_engnepal_necpattern]

**Dead ends / not usable:**
- **No IOE M.Sc. EC past or model Section-B paper was found** on ioenotes.edu.np (only exam details and syllabus), edusanjal (syllabus), collegenp, scribd/studocu (MSc brochures only), or the reddit r/IOENepal threads (advice only, no questions).
- ioe.promod.com.np "IOE M.Sc Entrance Model Questions" (2018): the 4 JPGs are **Section A** math/English from a Lok Sewa coaching centre, with no EC Section B. [ec2_promod_mscmodel]
- gateoverflow.in sits behind a Cloudflare challenge, so it could not be read with curl, extract or the browser. gate.iitk.ac.in official GATE PDFs: DNS did not resolve, and the extract tool refused them. The GeeksforGeeks COA PYQ page is an index only.
- The mywbut chapter-wise "Computer Organization" PDF returned 404 under several names, so we used the year-wise papers instead. gnindia.dronacharya COA PDF: 404.
- Studocu "PANA 2080 Mangsir" quiz and Lok Sewa "old questions computer" quiz: the first timed out; the second has stems and explanations but no options. NTC L7 Computer Engineer PDF: syllabus only, no questions.
- Scribd Lok Sewa/Nepal-Police IT MCQ PDFs and "300+ COA MCQ": generic, unattributed MCQ dumps, not used.
- engineeringnepal.com.np MCQ bank: self-authored ("reworded, not copied"), so it was not used as a source of found questions.
