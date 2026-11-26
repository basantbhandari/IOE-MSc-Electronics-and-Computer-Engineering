# Chapter 13 (Computer Networks): writer report

File: `chapters/13-networks.tex` (generated from `build/parts/13/theory.tex` + `build/parts/13/qbank.py`
by `build/parts/13/assemble.py`). This resumed an interrupted job. The existing theory and the question bank were kept, then fixed and assembled.

## Final check lines
```
PASS chapters/13-networks.tex  (85 questions)
OK 13-networks.pdf  pages=21  big-overfull-boxes=0
```
Target was 40, and there are 85 questions.

## Question counts by tag
- External, GATE CS (2004 to 2012, `ec2_mywbut_cn`): 20
- External, NEC Licence: 17 in total. That is ACtE official model (`ec2_nec_actemodel`) 11, AExE model (`ec2_scribd_necec`) 3, and 2080 recall (`ec2_yashi_scribd`) 3
- Practice (original): 48
- Past/Model: 0. No IOE-MSc or coaching items exist in the research.
- Answer letters: a 18, b 27, c 22, d 18. The longest run is 3.

## Subtopics (sections)
OSI/TCP-IP, PDUs and devices; physical media, encoding and delays; framing and error detection/correction
(parity, Hamming, CRC, checksum); flow control and ARQ (S&W, GBN, SR); MAC (ALOHA, CSMA/CD/CA, backoff),
Ethernet and switching; IPv4, subnetting, CIDR, fragmentation, ARP/DHCP/ICMP and IPv6; routing (DV/LS, RIP/OSPF/BGP);
TCP/UDP and congestion control (including the token bucket); application protocols and ports; security basics (crypto, RSA,
signatures, firewalls, IPSec/TLS).

## Research coverage
All 37 Networks questions in research (B1 to B4) are included. None were omitted. NEC items have no source key, so we solved them,
and each solution says so. GATE 2012 CIDR stem typo (254 to 245) and the restored GATE 2005 μs are noted in the solutions.

## Verification
I checked every numerical answer with `.venv/bin/python`: CRC (11001001/1001 gives 011; 100100/1101 gives 001; the theory example gives 1110),
Hamming r for m=12 is 5, distance 3, bit stuffing, async efficiency 8/11, stop-and-wait 20%, window 5/21, GBN sequence bits 5, optimal window 40,
CSMA/CD 512 and 250 bits, ALOHA, subnetting (2046 hosts, the /27 split, the CIDR allocation, .192 network, /23, fragment offset 370),
token bucket 2 s, the cwnd timeline (7 RTTs), RSA d=7, and 45 keys. I traced the GBN 9-packet problem by hand and got 16, which matches the GATE key.

## Fixes made to the interrupted work
- A Python syntax error broke `qbank.py`: an unescaped apostrophe in a raw string.
- LaTeX `''` closing quotes inside raw strings had silently split the strings. Those quotes are now `\textquotedblright{}`.
- All option strings are now raw strings.
- `\'` (which LaTeX reads as an acute accent) is converted to a plain `'` at assembly time.
- Four overfull formula and port tables were converted to `tabularx`.

## Concerns
- Two small overfull boxes remain (13pt and 27pt): one is in the security bullet list and the other is in a long GATE-tag stem.
- The NEC "SSL layer" and "send and receive email (SMTP)" items have contestable keys. The solutions explain the reasoning behind each.
- The build log has a generic "There were undefined references" warning, but it names no specific missing citation.
- The answer letters lean slightly towards b (27 of 85).
