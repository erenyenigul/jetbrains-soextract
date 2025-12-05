import logging
from pathlib import Path
from soextract.elf import ET_DYN, ELFCLASS32, ELFCLASS64, SHT_SYMTAB, SHT_DYNSYM, STT_FUNC, Elf32_Ehdr, Elf64_Ehdr, Elf32_Shdr, Elf64_Shdr
from soextract.logger import logger
import struct

def run_tool(path: Path, verbose: bool = False):
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)

    with open(path, "rb") as f:
        data = f.read()

    assert data[16] == ET_DYN, "The provided file is not a shared object (.so) file."

    ei_class = data[4]

    if ei_class == ELFCLASS32:
        ehdr = Elf32_Ehdr.from_buffer_copy(data)
    elif ei_class == ELFCLASS64:
        ehdr = Elf64_Ehdr.from_buffer_copy(data)
    else:
        raise ValueError("Unsupported ELF class: not 32-bit or 64-bit.")
    
    logger.debug(f"e_shoff={ehdr.e_shoff}, e_shentsize={ehdr.e_shentsize}, e_shnum={ehdr.e_shnum}, e_shstrndx={ehdr.e_shstrndx}")

    shstr_hdr = ehdr.e_shoff + ehdr.e_shstrndx * ehdr.e_shentsize
    fields = struct.unpack_from(sh_fmt, data, shstr_hdr)
    
    shstr_off = fields[4]
    shstr_size = fields[5]

    shstr = data[shstr_off : shstr_off + shstr_size]

    symbol_tables = []

    for i in range(e_shnum):
        off = e_shoff + i * e_shentsize
        sh = struct.unpack_from(sh_fmt, data, off)

        sh_name = sh[0]
        sh_type = sh[1]
        sh_off  = sh[4]
        sh_size = sh[5]
        sh_link = sh[6]
        sh_entsize = sh[8]

        end = shstr.find(b"\x00", sh_name)
        secname = shstr[sh_name:end].decode()
        
        logger.debug(f"Section {i}: name={secname}, type={sh_type}, off={sh_off}, size={sh_size}, link={sh_link}, entsize={sh_entsize}")

        if sh_type in (SHT_SYMTAB, SHT_DYNSYM):
            # Use sh_link to find the correct string table section
            strtab_hdr = e_shoff + sh_link * e_shentsize
            strtab_sec = struct.unpack_from(sh_fmt, data, strtab_hdr)

            strtab_off = strtab_sec[4]
            strtab_size = strtab_sec[5]
            strtab = data[strtab_off : strtab_off + strtab_size]

            symbol_tables.append((sh_off, sh_size, sh_entsize, strtab))

    if not symbol_tables:
        raise RuntimeError("No symbol tables found")

    # === Parse symbols ===
    funcs = []

    for sym_off, sym_size, ent_size, strtab in symbol_tables:
        for pos in range(sym_off, sym_off + sym_size, ent_size):

            if ei_class == ELFCLASS64:
                st_name, st_info = struct.unpack_from("<IB", data, pos)
            elif ei_class == ELFCLASS32:
                st_name = struct.unpack_from("<I", data, pos)[0]
                st_info = struct.unpack_from("<B", data, pos + 12)[0]

            st_type = st_info & 0xF

            if st_type == STT_FUNC and st_name != 0:
                end = strtab.find(b"\x00", st_name)
                if end != -1:
                    funcs.append(strtab[st_name:end].decode())

    print(funcs)
    return funcs
