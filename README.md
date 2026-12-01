# Linux system performance hands-on – companion repository

Programs, scripts and unit files for the course **Linux system performance hands-on** (German:
*Linux System Performance zum Anfassen*): finding bottlenecks in CPU, memory, file systems, disks
and network on a Linux server – with the USE method, the 60-second check, sysstat, perf and flame
graphs, ftrace, bcc and bpftrace, fio, PSI and cgroups v2. Linux only, no cloud.

- Course (English): https://itdrills.com
- Course (German): https://it-trainingslager.de

## Layout

Everything runs on the target VM `perf1`; the load generator `last1` only needs standard packages
(`wrk`, `iperf3`, `curl`). Files are sorted by day. Where a day first builds a fault and then fixes
it, the fixed version ends in `-behoben` ("fixed").

| Folder | Day | Content |
|---|---|---|
| `perf1/tag00/etc` | 0 | sysstat collection every minute (timer drop-in) |
| `perf1/tag05` | 5 | C and Python programs for perf, frame pointers and flame graphs |
| `perf1/tag06` | 6 | memory: allocation, page cache, a growing session service |
| `perf1/tag07` | 7 | memory pressure: a leak and a working set for the swap storm |
| `perf1/tag08` | 8 | a logging service with `fsync` per line |
| `perf1/tag09` | 9 | `bioschau.bt` – block I/O per process with bpftrace |
| `perf1/tag10` | 10 | fio job file with several profiles |
| `perf1/tag12` | 12 | a server with a tiny listen backlog |
| `perf1/tag13` | 13 | a service that rereads its settings for every order |
| `perf1/tag14` | 14 | bpftrace scripts for block latency and slow system calls, the till service |
| `perf1/tag15` | 15 | a service throttled by `CPUQuota` |
| `perf1/tag16` | 16 | the final case: shop service, background job, report template |

The course text explains every file step by step and shows the real output from the lab; the files
alone are not a ready-made setup. Identifiers and messages are in German, as in the course.
Addresses (`172.16.0.x`) are examples.

## Versions (checked 2026-11-30)

Ubuntu 24.04 · kernel 6.8.0-151-generic · sysstat 12.6.1 · perf 6.8 · bpfcc-tools 0.29.1 ·
bpftrace 0.20.2 · trace-cmd 3.2 · fio 3.36 · stress-ng 0.17.06 · iperf3 3.16 · wrk 4.1.0 ·
Python 3.12.3 · FlameGraph 41fee1f

## License

MIT
