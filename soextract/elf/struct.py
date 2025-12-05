from soextract.elf.constant import (
    Elf32_Addr,
    Elf32_Half,
    Elf32_Off,
    Elf32_Word,
    Elf64_Addr,
    Elf64_Half,
    Elf64_Off,
    Elf64_Word,
    Elf32_Word,
    Elf64_Xword,
)
import ctypes

"""
32-bit struct:

#define EI_NIDENT (16)

typedef struct
{
  unsigned char	e_ident[EI_NIDENT];	/* Magic number and other info */
  Elf32_Half	e_type;			/* Object file type */
  Elf32_Half	e_machine;		/* Architecture */
  Elf32_Word	e_version;		/* Object file version */
  Elf32_Addr	e_entry;		/* Entry point virtual address */
  Elf32_Off	e_phoff;		/* Program header table file offset */
  Elf32_Off	e_shoff;		/* Section header table file offset */
  Elf32_Word	e_flags;		/* Processor-specific flags */
  Elf32_Half	e_ehsize;		/* ELF header size in bytes */
  Elf32_Half	e_phentsize;		/* Program header table entry size */
  Elf32_Half	e_phnum;		/* Program header table entry count */
  Elf32_Half	e_shentsize;		/* Section header table entry size */
  Elf32_Half	e_shnum;		/* Section header table entry count */
  Elf32_Half	e_shstrndx;		/* Section header string table index */
} Elf32_Ehdr;
64-bit struct:

typedef struct
{
  unsigned char	e_ident[EI_NIDENT];	/* Magic number and other info */
  Elf64_Half	e_type;			/* Object file type */
  Elf64_Half	e_machine;		/* Architecture */
  Elf64_Word	e_version;		/* Object file version */
  Elf64_Addr	e_entry;		/* Entry point virtual address */
  Elf64_Off	e_phoff;		/* Program header table file offset */
  Elf64_Off	e_shoff;		/* Section header table file offset */
  Elf64_Word	e_flags;		/* Processor-specific flags */
  Elf64_Half	e_ehsize;		/* ELF header size in bytes */
  Elf64_Half	e_phentsize;		/* Program header table entry size */
  Elf64_Half	e_phnum;		/* Program header table entry count */
  Elf64_Half	e_shentsize;		/* Section header table entry size */
  Elf64_Half	e_shnum;		/* Section header table entry count */
  Elf64_Half	e_shstrndx;		/* Section header string table index */
} Elf64_Ehdr;
"""

class Elf32_Ehdr(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("e_ident",     ctypes.c_ubyte * 16),
        ("e_type",      ctypes.c_uint16),
        ("e_machine",   ctypes.c_uint16),
        ("e_version",   ctypes.c_uint32),
        ("e_entry",     ctypes.c_uint32),
        ("e_phoff",     ctypes.c_uint32),
        ("e_shoff",     ctypes.c_uint32),
        ("e_flags",     ctypes.c_uint32),
        ("e_ehsize",    ctypes.c_uint16),
        ("e_phentsize", ctypes.c_uint16),
        ("e_phnum",     ctypes.c_uint16),
        ("e_shentsize", ctypes.c_uint16),
        ("e_shnum",     ctypes.c_uint16),
        ("e_shstrndx",  ctypes.c_uint16),
    ]

class Elf64_Ehdr(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("e_ident",     ctypes.c_ubyte * 16),
        ("e_type",      ctypes.c_uint16),
        ("e_machine",   ctypes.c_uint16),
        ("e_version",   ctypes.c_uint32),
        ("e_entry",     ctypes.c_uint64),
        ("e_phoff",     ctypes.c_uint64),
        ("e_shoff",     ctypes.c_uint64),
        ("e_flags",     ctypes.c_uint32),
        ("e_ehsize",    ctypes.c_uint16),
        ("e_phentsize", ctypes.c_uint16),
        ("e_phnum",     ctypes.c_uint16),
        ("e_shentsize", ctypes.c_uint16),
        ("e_shnum",     ctypes.c_uint16),
        ("e_shstrndx",  ctypes.c_uint16),
    ]

"""
Taken from https://web.mit.edu/freebsd/head/sys/sys/elf32.h

typedef uint32_t	Elf32_Addr;
typedef uint16_t	Elf32_Half;
typedef uint32_t	Elf32_Off;
typedef int32_t		Elf32_Sword;
typedef uint32_t	Elf32_Word;
typedef uint64_t	Elf32_Lword;

typedef Elf32_Word	Elf32_Hashelt;

/* Non-standard class-dependent datatype used for abstraction. */
typedef Elf32_Word	Elf32_Size;
typedef Elf32_Sword	Elf32_Ssize;

typedef uint64_t	Elf64_Addr;
typedef uint16_t	Elf64_Half;
typedef uint64_t	Elf64_Off;
typedef int32_t		Elf64_Sword;
typedef int64_t		Elf64_Sxword;
typedef uint32_t	Elf64_Word;
typedef uint64_t	Elf64_Lword;
typedef uint64_t	Elf64_Xword;
"""

"""
typedef struct
{
  Elf32_Word	sh_name;		/* Section name (string tbl index) */
  Elf32_Word	sh_type;		/* Section type */
  Elf32_Word	sh_flags;		/* Section flags */
  Elf32_Addr	sh_addr;		/* Section virtual addr at execution */
  Elf32_Off	sh_offset;		/* Section file offset */
  Elf32_Word	sh_size;		/* Section size in bytes */
  Elf32_Word	sh_link;		/* Link to another section */
  Elf32_Word	sh_info;		/* Additional section information */
  Elf32_Word	sh_addralign;		/* Section alignment */
  Elf32_Word	sh_entsize;		/* Entry size if section holds table */
} Elf32_Shdr;
64-bit struct:

typedef struct
{
  Elf64_Word	sh_name;		/* Section name (string tbl index) */
  Elf64_Word	sh_type;		/* Section type */
  Elf64_Xword	sh_flags;		/* Section flags */
  Elf64_Addr	sh_addr;		/* Section virtual addr at execution */
  Elf64_Off	sh_offset;		/* Section file offset */
  Elf64_Xword	sh_size;		/* Section size in bytes */
  Elf64_Word	sh_link;		/* Link to another section */
  Elf64_Word	sh_info;		/* Additional section information */
  Elf64_Xword	sh_addralign;		/* Section alignment */
  Elf64_Xword	sh_entsize;		/* Entry size if section holds table */
} Elf64_Shdr;
"""

class Elf32_Shdr(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("sh_name",     Elf32_Word),
        ("sh_type",     Elf32_Word),
        ("sh_flags",    Elf32_Word),
        ("sh_addr",     Elf32_Addr),
        ("sh_offset",   Elf32_Off),
        ("sh_size",     Elf32_Word),
        ("sh_link",     Elf32_Word),
        ("sh_info",     Elf32_Word),
        ("sh_addralign",Elf32_Word),
        ("sh_entsize",  Elf32_Word),
    ]

class Elf64_Shdr(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("sh_name",     Elf64_Word),
        ("sh_type",     Elf64_Word),
        ("sh_flags",    Elf64_Xword),
        ("sh_addr",     Elf64_Addr),
        ("sh_offset",   Elf64_Off),
        ("sh_size",     Elf64_Xword),
        ("sh_link",     Elf64_Word),
        ("sh_info",     Elf64_Word),
        ("sh_addralign",Elf64_Xword),
        ("sh_entsize",  Elf64_Xword),
    ]

"""
32-bit struct:

typedef struct
{
  Elf32_Word	st_name;		/* Symbol name (string tbl index) */
  Elf32_Addr	st_value;		/* Symbol value */
  Elf32_Word	st_size;		/* Symbol size */
  unsigned char	st_info;		/* Symbol type and binding */
  unsigned char	st_other;		/* Symbol visibility */
  Elf32_Section	st_shndx;		/* Section index */
} Elf32_Sym;
64-bit struct:

typedef struct
{
  Elf64_Word	st_name;		/* Symbol name (string tbl index) */
  unsigned char	st_info;		/* Symbol type and binding */
  unsigned char st_other;		/* Symbol visibility */
  Elf64_Section	st_shndx;		/* Section index */
  Elf64_Addr	st_value;		/* Symbol value */
  Elf64_Xword	st_size;		/* Symbol size */
} Elf64_Sym;
"""

class Elf32_Sym(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("st_name",     Elf32_Word),
        ("st_value",    Elf32_Addr),
        ("st_size",     Elf32_Word),
        ("st_info",     ctypes.c_ubyte),
        ("st_other",    ctypes.c_ubyte),
        ("st_shndx",    Elf32_Half),
    ]

class Elf64_Sym(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ("st_name",     Elf64_Word),
        ("st_info",     ctypes.c_ubyte),
        ("st_other",    ctypes.c_ubyte),
        ("st_shndx",    Elf64_Half),
        ("st_value",    Elf64_Addr),
        ("st_size",     Elf64_Xword),
    ]