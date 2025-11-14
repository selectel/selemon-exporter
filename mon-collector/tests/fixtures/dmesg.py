import pytest

from mon_collector.utils.base import UtilException


@pytest.fixture
def dmesg_logs_gpu():
    return [
        "[ 24.098866] [drm] Initialized nvidia-drm 0.0.0 for 0000:21:00.0 on minor 1",
        "[ 24.099056] [drm] [nvidia-drm] [GPU ID 0x00008100] Loading driver",
        "[ 24.756561] NVRM: GPU at PCI:0000:81:00: GPU-6822aeb1-39df-ff3d-3bf7-0effce90b106",
        "[ 24.756568] NVRM: Xid (PCI:0000:81:00): 140, pid='', name=, An uncorrectable ECC error detected (possible firmware handling failure) DRAM:-1840691462, LTC:0, MMU:0, PCIE:0",
        "[ 24.758530] NVRM: GPU 0000:81:00.0: RmInitAdapter failed! (0x62:0x40:2535)",
        "[ 24.760811] NVRM: GPU 0000:81:00.0: rm_init_adapter failed, device minor number 1",
        "[ 24.761029] [drm:nv_drm_load [nvidia_drm]] ERROR [nvidia-drm] [GPU ID 0x00008100] Failed to allocate NvKmsKapiDevice",
        "[ 24.761222] [drm:nv_drm_register_drm_device [nvidia_drm]] ERROR [nvidia-drm] [GPU ID 0x00008100] Failed to register device",
        "[ 24.761363] [drm] [nvidia-drm] [GPU ID 0x0000a100] Loading driver",
        "[ 26.117262] [drm] Initialized nvidia-drm 0.0.0 for 0000:a1:00.0 on minor 2",
        "[ 26.165669] fbcon: Taking over console",
        "[ 31.328085] Initializing XFRM netlink socket",
        "[ 237.230144] NVRM: GPU at PCI:0000:81:00: GPU-6822aeb1-39df-ff3d-3bf7-0effce90b106",
        "[ 237.230150] NVRM: Xid (PCI:0000:81:00): 120, pid='', name=, GSP task exception: load access fault (cause:0x5) @ pc:0x5634d94, task:1",
        "[ 237.230156] NVRM: Reported by libos task:0 v2.0 [0] @ ts:1760358285",
        "[ 237.230158] NVRM: RISC-V CSR State:",
        "[    8.449164] nvidia-gpu 0000:01:00.3: enabling device (0000 -> 0002)",
        "[    8.449588] nvidia-gpu 0000:1b:00.3: pcim_iomap failed",
        "[    8.454833] nvidia-gpu: probe of 0000:1b:00.3 failed with error -12",
        "[    8.463437] nvidia-gpu 0000:3d:00.3: enabling device (0100 -> 0102)",
        "[    8.463658] nvidia-gpu 0000:3e:00.3: enabling device (0100 -> 0102)",
        "[    8.463957] nvidia-gpu 0000:88:00.3: pcim_iomap failed",
        "[    8.469274] nvidia-gpu: probe of 0000:88:00.3 failed with error -12",
        "[    8.469347] nvidia-gpu 0000:b1:00.3: enabling device (0100 -> 0102)",
        "[    8.469650] nvidia-gpu 0000:b2:00.3: enabling device (0100 -> 0102)",
        "[    8.469874] nvidia-gpu 0000:da:00.3: enabling device (0140 -> 0142)",
        "[   13.530535] nvidia: module license 'NVIDIA' taints kernel.",
        "[   13.530566] nvidia: module license 'NVIDIA' taints kernel.",
        "[   13.530567] nvidia: module license 'NVIDIA' taints kernel.",
        "[   13.941860] nvidia-nvlink: Nvlink Core is being initialized, major device number 237",
        "[   13.971635] nvidia 0000:01:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.067892] nvidia: probe of 0000:1b:00.0 failed with error -1",
        "[   14.086169] nvidia 0000:3d:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.148153] nvidia 0000:3e:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.233280] nvidia: probe of 0000:88:00.0 failed with error -1",
        "[   14.250154] nvidia 0000:b1:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.344817] nvidia 0000:b2:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.409780] nvidia 0000:da:00.0: vgaarb: changed VGA decodes: olddecodes=io+mem,decodes=none:owns=none",
        "[   14.466432] NVRM: The NVIDIA probe routine failed for 2 device(s).",
        "[   14.473446] NVRM: loading NVIDIA UNIX x86_64 Kernel Module  470.182.03  Fri Feb 24 03:29:56 UTC 2023",
        "[   14.493909] nvidia-modeset: Loading NVIDIA Kernel Mode Setting Driver for UNIX platforms  470.182.03  Fri Feb 24 03:18:06 UTC 2023",
        "[   14.510351] [drm] [nvidia-drm] [GPU ID 0x00000100] Loading driver",
        "[   14.517395] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:01:00.0 on minor 1",
        "[   14.526519] [drm] [nvidia-drm] [GPU ID 0x00003d00] Loading driver",
        "[   14.533533] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:3d:00.0 on minor 2",
        "[   14.542180] [drm] [nvidia-drm] [GPU ID 0x00003e00] Loading driver",
        "[   14.549204] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:3e:00.0 on minor 3",
        "[   14.557863] [drm] [nvidia-drm] [GPU ID 0x0000b100] Loading driver",
        "[   14.564849] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:b1:00.0 on minor 4",
        "[   14.573414] [drm] [nvidia-drm] [GPU ID 0x0000b200] Loading driver",
        "[   14.580377] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:b2:00.0 on minor 5",
        "[   14.589023] [drm] [nvidia-drm] [GPU ID 0x0000da00] Loading driver",
        "[   14.596031] [drm] Initialized nvidia-drm 0.0.0 20160202 for 0000:da:00.0 on minor 6"
    ]

@pytest.fixture
def dmesg_logs_mce():
    return [
        "[Fri Jan 31 01:57:00 2025] mce: [Hardware Error]: Machine check events logged",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]: Hardware error from APEI Generic Hardware Error Source: 0",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]: It has been corrected by h/w and requires no further action",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]: event severity: corrected",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:  Error 0, type: corrected",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:  fru_text: Card02, ChnA, DIMM0",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   section_type: memory error",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   error_status: 0x0000000000000000",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   physical_address: 0x0000002ca23ea880",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   node: 1 card: 0 module: 0 rank: 0 bank: 5 row: 50511 column: 1090",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   error_type: 13, scrub corrected error",
        "[Fri Jan 31 01:57:00 2025] [Hardware Error]:   DIMM location: NODE 2 CPU2_DIMM_A1",
        "[Fri Jan 31 01:57:00 2025] mce: [Hardware Error]: Machine check events logged",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: Deferred error, no action required.",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: CPU:2 (19:1:1) MC18_STATUS[Over|-|MiscV|AddrV|-|-|SyndV|UECC|Deferred|-|-]: 0xdc2030000000011b",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: Error Addr: 0x0000000042abe5c0",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: PPIN: 0x02b632715e54c018",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: IPID: 0x0000009600550f00, Syndrome: 0xf785edb10b800011",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: Unified Memory Controller Ext. Error Code: 0, DRAM ECC error.",
        "Mar 21 20:16:39 cmp1314 kernel: [Hardware Error]: cache level: L3/GEN, tx: GEN, mem-tx: RD",
        "Mar 21 20:16:44 cmp1314 kernel: mce: [Hardware Error]: Machine check events logged",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: Deferred error, no action required.",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: CPU:2 (19:1:1) MC18_STATUS[Over|-|MiscV|AddrV|-|-|SyndV|UECC|Deferred|-|-]: 0xdc2030000000011b",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: Error Addr: 0x0000000042abe5c0",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: PPIN: 0x02b632715e54c018",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: IPID: 0x0000009600550f00, Syndrome: 0xef60df690b800011",
        "Mar 21 20:16:44 cmp1314 kernel: [Hardware Error]: Unified Memory Controller Ext. Error Code: 0, DRAM ECC error."
]

@pytest.fixture
def dmesg_logs_no_mce():
    return [
        "[Wed Nov  5 15:07:18 2025] ACPI: Interpreter enabled",
        "[Wed Nov  5 15:07:18 2025] ACPI: PM: (supports S0 S5)",
        "[Wed Nov  5 15:07:18 2025] ACPI: Using IOAPIC for interrupt routing",
        "[Wed Nov  5 15:07:18 2025] HEST: Enabling Firmware First mode for corrected errors.",
        "[Wed Nov  5 15:07:18 2025] mce: [Firmware Bug]: Ignoring request to disable invalid MCA bank 12.",
        "[Wed Nov  5 15:07:18 2025] mce: [Firmware Bug]: Ignoring request to disable invalid MCA bank 13.",
        "[Wed Nov  5 15:07:18 2025] mce: [Firmware Bug]: Ignoring request to disable invalid MCA bank 14.",
        "[Wed Nov  5 15:07:18 2025] HEST: Table parsing has been initialized.",
        "[Wed Nov  5 15:07:18 2025] GHES: APEI firmware first mode is enabled by APEI bit and WHEA _OSC.",
        "[Wed Nov  5 15:07:18 2025] PCI: Using host bridge windows from ACPI; if necessary, use \"pci=nocrs\" and report a bug",
        "[Wed Nov  5 15:07:18 2025] PCI: Ignoring E820 reservations for host bridge windows",
        "[Wed Nov  5 15:07:18 2025] ACPI: Enabled 8 GPEs in block 00 to 7F",
        "[Wed Nov  5 15:07:18 2025] ACPI: \\_SB_.PCI0.XDCI.USBC: New power resource",
        "[Wed Nov  5 15:07:18 2025] ACPI: \\_SB_.PCI0.SAT0.VOL0.V0PR: New power resource",
        "[Wed Nov  5 15:07:18 2025] ACPI: \\_SB_.PCI0.SAT0.VOL1.V1PR: New power resource",
        "[Wed Nov  5 15:07:18 2025] ACPI: \\_SB_.PCI0.SAT0.VOL2.V2PR: New power resource",
        "[Wed Nov  5 15:07:18 2025] ACPI: \\_SB_.PCI0.CNVW.WRST: New power resource"
]
    
@pytest.fixture
def dmesg_logs_blk():
    return [
        "[Wed Mar 29 21:44:09 2023] blk_update_request: I/O error, dev sdt, sector 3188923608 op 0x1:(WRITE) flags 0x8800 phys_seg 4 prio class 0",
        "[Wed Mar 29 21:44:09 2023] sd 0:0:19:0: [sdt] tag#1472 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:09 2023] sd 0:0:19:0: [sdt] tag#1472 CDB: Write(16) 8a 00 00 00 00 00 be 14 91 c8 00 00 00 38 00 00",
        "[Wed Mar 29 21:44:10 2023] blk_update_request: I/O error, dev sdt, sector 3189019080 op 0x1:(WRITE) flags 0x8800 phys_seg 7 prio class 0",
        "[Wed Mar 29 21:44:10 2023] sd 0:0:19:0: [sdt] tag#1528 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:10 2023] sd 0:0:19:0: [sdt] tag#1528 CDB: Write(16) 8a 00 00 00 00 00 d0 14 69 d0 00 00 00 30 00 00",
        "[Wed Mar 29 21:44:10 2023] blk_update_request: I/O error, dev sdt, sector 3490998736 op 0x1:(WRITE) flags 0x8800 phys_seg 6 prio class 0",
        "[Wed Mar 29 21:44:10 2023] sd 0:0:19:0: [sdt] tag#1526 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:10 2023] sd 0:0:19:0: [sdt] tag#1526 CDB: Write(16) 8a 00 00 00 00 00 d0 1e 16 58 00 00 00 28 00 00",
        "[Wed Mar 29 21:44:10 2023] blk_update_request: I/O error, dev sdt, sector 3491632728 op 0x1:(WRITE) flags 0x8800 phys_seg 5 prio class 0",
        "[Wed Mar 29 21:44:10 2023] sd 0:0:19:0: [sdt] tag#1524 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:11 2023] sd 0:0:19:0: [sdt] tag#1524 CDB: Write(16) 8a 00 00 00 00 00 d6 0d 3c 00 00 00 00 60 00 00",
        "[Wed Mar 29 21:44:11 2023] blk_update_request: I/O error, dev sdt, sector 3591191552 op 0x1:(WRITE) flags 0x8800 phys_seg 12 prio class 0",
        "[Wed Mar 29 21:44:21 2023] mpt3sas_cm0: log_info(0x31111000): originator(PL), code(0x11), sub_code(0x1000)",
        "[Wed Mar 29 21:44:22 2023] sd 0:0:19:0: [sdt] tag#1527 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:23 2023] blk_update_request: I/O error, dev sdt, sector 3189024768 op 0x1:(WRITE) flags 0x8800 phys_seg 16 prio class 0",
        "[Wed Mar 29 21:44:23 2023] sd 0:0:19:0: [sdt] tag#1526 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:23 2023] blk_update_request: I/O error, dev sdt, sector 3189026560 op 0x1:(WRITE) flags 0x8800 phys_seg 48 prio class 0",
        "[Wed Mar 29 21:44:23 2023] sd 0:0:19:0: [sdt] tag#1525 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:23 2023] blk_update_request: I/O error, dev sdt, sector 3189074816 op 0x1:(WRITE) flags 0x8800 phys_seg 12 prio class 0",
        "[Wed Mar 29 21:44:26 2023] sd 0:0:19:0: [sdt] tag#1516 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:26 2023] blk_update_request: I/O error, dev sdt, sector 5637968768 op 0x1:(WRITE) flags 0xc800 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:26 2023] sd 0:0:19:0: [sdt] tag#1515 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:26 2023] blk_update_request: I/O error, dev sdt, sector 5637969792 op 0x1:(WRITE) flags 0xc800 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:26 2023] sd 0:0:19:0: [sdt] tag#1514 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:26 2023] blk_update_request: I/O error, dev sdt, sector 5637970816 op 0x1:(WRITE) flags 0xc800 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:27 2023] sd 0:0:19:0: [sdt] tag#1513 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:27 2023] blk_update_request: I/O error, dev sdt, sector 3189049600 op 0x1:(WRITE) flags 0x8800 phys_seg 32 prio class 0",
        "[Wed Mar 29 21:44:29 2023] sd 0:0:19:0: [sdt] tag#1535 FAILED Result: hostbyte=DID_SOFT_ERROR driverbyte=DRIVER_OK",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 3189027968 op 0x1:(WRITE) flags 0x8800 phys_seg 16 prio class 0",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 3189056256 op 0x1:(WRITE) flags 0xc800 phys_seg 64 prio class 0",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 4414382392 op 0x0:(READ) flags 0x0 phys_seg 105 prio class 0",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 5637973888 op 0x1:(WRITE) flags 0x8800 phys_seg 106 prio class 0",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 4414383232 op 0x0:(READ) flags 0x0 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:29 2023] blk_update_request: I/O error, dev sdt, sector 5637972864 op 0x1:(WRITE) flags 0xc800 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:30 2023] blk_update_request: I/O error, dev sdt, sector 5637971840 op 0x1:(WRITE) flags 0xc800 phys_seg 128 prio class 0",
        "[Wed Mar 29 21:44:31 2023] blk_update_request: I/O error, dev sdt, sector 4414384384 op 0x0:(READ) flags 0x0 phys_seg 5 prio class 0",
        "[Wed Mar 29 21:44:31 2023] blk_update_request: I/O error, dev sdt, sector 3189057792 op 0x1:(WRITE) flags 0x8800 phys_seg 15 prio class 0",
        "[Wed Mar 29 21:44:32 2023] blk_update_request: I/O error, dev sdt, sector 2048 op 0x0:(READ) flags 0x80700 phys_seg 4 prio class 0",
        "[Wed Mar 29 21:45:12 2023] blk_update_request: I/O error, dev sdt, sector 2048 op 0x0:(READ) flags 0x0 phys_seg 1 prio class 0",
]  
    
@pytest.fixture
def dmesg_logs_ce():
    return [
        "Aug 03 03:37:35 cmp1049 kernel: EDAC MC7: 0 CE memory read error on CPU_SrcID#3_MC#1_Chan#2_DIMM#0 (channel:2 slot:0 page:0xbf5610e offset:0x1c0 grain:32 syndrome:0x0 -  err_code:0x0000:0x009f socket:3 imc:1 rank:0 bg:1 ba:0 row:0x1fc85 c",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: PROCESSOR 0:0x50654 TIME 1691033855 SOCKET 0 APIC 0x2",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: MISC 0x0",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: ADDR 0xbf5610e1c0",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: TSC 0x0",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: CPU 1: Machine Check Event: 0x0 Bank 255: 0x940000000000009f",
        "Aug 03 03:37:35 cmp1049 kernel: EDAC skx MC7: HANDLING MCE MEMORY ERROR",
        "Aug 03 03:37:35 cmp1049 kernel: mce: [Hardware Error]: Machine check events logged",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   DIMM location: P3_Node1_Channel2_Dimm0 P4-DIMMF1",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   error_type: 2, single-bit ECC",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   node: 7 card: 2 module: 0 rank: 0 device: 0 column: 776",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   physical_address_mask: 0x00003fffffffffc0",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   physical_address: 0x000000bf5610e1c0",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   error_status: 0x0000000000000000",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:   section_type: memory error",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:  fru_text: P4-DIMMF1 24F6B0F1",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]:  Error 0, type: corrected",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]: event severity: corrected",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]: It has been corrected by h/w and requires no further action",
        "Aug 03 03:37:35 cmp1049 kernel: {2}[Hardware Error]: Hardware error from APEI Generic Hardware Error Source: 0"
] 
     
@pytest.fixture
def dmesg_logs_empty():
    return []


@pytest.fixture
def dmesg_logs_exception():
    return UtilException("dmesg failed")


@pytest.fixture
def expected_metrics():
    """
    Возвращает функцию-фикстуру для генерации метрик.
    Usage:
        metrics = expected_metrics({
            "mce": 0,
            "gpu": 6,
            "io": 0,
            "fail": 4,
            "blk": 0
        })
    """

    def _gen(counts: dict, metric_type: str = "gauge") -> list[str]:
        lines = []
        for key, value in counts.items():
            lines.append(
                f"# HELP dmesg_{key}_errors_count Number of dmesg messages matching {key} errors"
            )
            lines.append(f"# TYPE dmesg_{key}_errors_count {metric_type}")
            lines.append(f"dmesg_{key}_errors_count {value}")
        return lines

    return _gen
