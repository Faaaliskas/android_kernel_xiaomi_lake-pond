#!/usr/bin/env python3
"""Pack one or more compiled .dtb/.dtbo blobs into an Android dt_table image."""
import struct
import sys

DT_TABLE_MAGIC = 0xD7B7AB1E
HEADER_SIZE = 32
ENTRY_SIZE = 32


def pack_dt_table(out_path: str, dtb_paths: list[str], page_size: int = 2048) -> None:
    entries = [open(p, "rb").read() for p in dtb_paths]
    entries_offset = HEADER_SIZE
    data_offset = entries_offset + ENTRY_SIZE * len(entries)
    total_size = data_offset + sum(len(d) for d in entries)

    hdr = struct.pack(
        ">8I",
        DT_TABLE_MAGIC,
        total_size,
        HEADER_SIZE,
        ENTRY_SIZE,
        len(entries),
        entries_offset,
        page_size,
        0,
    )
    tbl = bytearray()
    cur_off = data_offset
    for d in entries:
        tbl += struct.pack(">8I", len(d), cur_off, 0, 0, 0, 0, 0, 0)
        cur_off += len(d)

    with open(out_path, "wb") as f:
        f.write(hdr)
        f.write(tbl)
        for d in entries:
            f.write(d)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(f"Usage: {sys.argv[0]} <out.img> <in1.dtb> [in2.dtb ...]")
    pack_dt_table(sys.argv[1], sys.argv[2:])
