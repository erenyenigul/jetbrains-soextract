import logging
from pathlib import Path
from typing import List, NamedTuple, Set, Type
from soextract.elf.constant import ET_DYN, ELFCLASS32, ELFCLASS64, SHN_UNDEF, SHT_SYMTAB, SHT_DYNSYM, STB_LOCAL, STT_FUNC
from soextract.elf.struct import Elf32_Ehdr, Elf64_Ehdr, Elf32_Shdr, Elf64_Shdr, Elf32_Sym, Elf64_Sym
from soextract.logger import logger

class ELFStructSet(NamedTuple):
    Ehdr: Type
    Shdr: Type
    Sym: Type

ELF32StructSet = ELFStructSet(Ehdr=Elf32_Ehdr, Shdr=Elf32_Shdr, Sym=Elf32_Sym)
ELF64StructSet = ELFStructSet(Ehdr=Elf64_Ehdr, Shdr=Elf64_Shdr, Sym=Elf64_Sym)

def extract_functions(data: bytes) -> List[str]:
    
    assert data[16] == ET_DYN, "The provided file is not a shared object (.so) file."

    ei_class = data[4]

    if ei_class == ELFCLASS32:
        structs = ELF32StructSet
    elif ei_class == ELFCLASS64:
        structs = ELF64StructSet
    else:
        raise ValueError("Unsupported ELF class: not 32-bit or 64-bit.")

    ehdr = structs.Ehdr.from_buffer_copy(data)

    logger.debug(f"e_shoff={ehdr.e_shoff}, e_shentsize={ehdr.e_shentsize}, e_shnum={ehdr.e_shnum}, e_shstrndx={ehdr.e_shstrndx}")

    assert ehdr.e_shoff != 0, "Section header offset should not be zero. The file has no section header table."

    shstr_hdr_offset = ehdr.e_shoff + ehdr.e_shstrndx * ehdr.e_shentsize
    
    shstr_hdr = structs.Shdr.from_buffer_copy(data, shstr_hdr_offset)
    
    shstr_off = shstr_hdr.sh_offset
    shstr_size = shstr_hdr.sh_size

    shstr = data[shstr_off : shstr_off + shstr_size]

    symbol_tables = []

    for i in range(ehdr.e_shnum):
        off = ehdr.e_shoff + i * ehdr.e_shentsize
        
        sh = structs.Shdr.from_buffer_copy(data, off)

        end = shstr.find(b"\x00", sh.sh_name)

        assert end != -1, f"Failed to find null-terminator for section name at offset {sh.sh_name} in section header string table."

        secname = shstr[sh.sh_name:end].decode()
        
        logger.debug(f"Section {i}: name={secname}, type={sh.sh_type}, off={sh.sh_offset}, size={sh.sh_size}, link={sh.sh_link}, entsize={sh.sh_entsize}")

        if sh.sh_type in (SHT_SYMTAB, SHT_DYNSYM):
            strtab_hdr = ehdr.e_shoff + sh.sh_link * ehdr.e_shentsize
            
            strtab_sec = structs.Shdr.from_buffer_copy(data, strtab_hdr)

            strtab_off = strtab_sec.sh_offset
            strtab_size = strtab_sec.sh_size
            strtab = data[strtab_off : strtab_off + strtab_size]

            symbol_tables.append((sh.sh_offset, sh.sh_size, sh.sh_entsize, strtab))

    assert symbol_tables, "No symbol table sections found in the .so file."

    funcs : Set[str] = set()

    for sym_off, sym_size, ent_size, strtab in symbol_tables:
        for pos in range(sym_off, sym_off + sym_size, ent_size):

            sym = structs.Sym.from_buffer_copy(data, pos)
            st_type = sym.st_info & 0xF
            st_bind = sym.st_info >> 4
            
            if st_type == STT_FUNC and sym.st_name != 0 and sym.st_shndx != SHN_UNDEF and st_bind != STB_LOCAL:
                end = strtab.find(b"\x00", sym.st_name)
                
                if end != -1:
                    funcs.add(strtab[sym.st_name:end].decode())
                else:
                    logger.warning(f"Failed to find null-terminator for symbol name at offset {sym.st_name} in string table.")

    return list(funcs)