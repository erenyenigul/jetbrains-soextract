"""
TYPE DEFINITIONS FOR ELF FILES
NOT AN EXHAUSTIVE LIST
"""
import ctypes

ELFCLASSNONE = 0 
ELFCLASS32 = 1
ELFCLASS64 = 2 

ET_NONE		= 0		
ET_REL		= 1		
ET_EXEC		= 2		
ET_DYN		= 3		
ET_CORE		= 4		
ET_NUM		= 5		
ET_LOOS		= 0xfe00		
ET_HIOS		= 0xfeff		
ET_LOPROC	= 0xff00		
ET_HIPROC	= 0xffff		

EM_NONE		 = 0	
EM_M32		 = 1	
EM_SPARC	 = 2	
EM_386		 = 3	
EM_68K		 = 4	
EM_88K		 = 5	
EM_IAMCU	 = 6	
EM_860		 = 7	
EM_MIPS		 = 8	
EM_S370		 = 9	
EM_MIPS_RS3_LE	= 10	
				
EM_PARISC	= 15	
				
EM_VPP500	= 17	
EM_SPARC32PLUS	= 18	
EM_960		= 19	
EM_PPC		= 20	
EM_PPC64	= 21	
EM_S390		= 22	
EM_SPU		= 23	
				
EM_V800		= 36	
EM_FR20		= 37	
EM_RH32		= 38	
EM_RCE		= 39	
EM_ARM		= 40	
EM_FAKE_ALPHA	= 41	
EM_SH		= 42	
EM_SPARCV9	= 43	
EM_TRICORE	= 44	
EM_ARC		= 45	
EM_H8_300	= 46	
EM_H8_300H	= 47	
EM_H8S		= 48	
EM_H8_500	= 49	
EM_IA_64	= 50	
EM_MIPS_X	= 51	
EM_COLDFIRE	= 52	
EM_68HC12	= 53	
EM_MMA		= 54	
EM_PCP		= 55	
EM_NCPU		= 56	
EM_NDR1		= 57	
EM_STARCORE	= 58	
EM_ME16		= 59	
EM_ST100	= 60	
EM_TINYJ	= 61	
EM_X86_64	= 62	
EM_PDSP		= 63	
EM_PDP10	= 64	
EM_PDP11	= 65	
EM_FX66		= 66	
EM_ST9PLUS	= 67	
EM_ST7		= 68	
EM_68HC16	= 69	
EM_68HC11	= 70	
EM_68HC08	= 71	
EM_68HC05	= 72	
EM_SVX		= 73	
EM_ST19		= 74	
EM_VAX		= 75	
EM_CRIS		= 76	
EM_JAVELIN	= 77	
EM_FIREPATH	= 78	
EM_ZSP		= 79	
EM_MMIX		= 80	
EM_HUANY	= 81	
EM_PRISM	= 82	
EM_AVR		= 83	
EM_FR30		= 84	
EM_D10V		= 85	
EM_D30V		= 86	
EM_V850		= 87	
EM_M32R		= 88	
EM_MN10300	= 89	
EM_MN10200	= 90	
EM_PJ		= 91	
EM_OPENRISC	= 92	
EM_ARC_COMPACT	= 93	
EM_XTENSA	= 94	
EM_VIDEOCORE	= 95	
EM_TMM_GPP	= 96	
EM_NS32K	= 97	
EM_TPC		= 98	
EM_SNP1K	= 99	
EM_ST200	= 100	
EM_IP2K		= 101	
EM_MAX		= 102	
EM_CR		= 103	
EM_F2MC16	= 104	
EM_MSP430	= 105	
EM_BLACKFIN	= 106	
EM_SE_C33	= 107	
EM_SEP		= 108	
EM_ARCA		= 109	
EM_UNICORE	= 110	
EM_EXCESS	= 111	
EM_DXP		= 112	
EM_ALTERA_NIOS2 = 113	
EM_CRX		= 114	
EM_XGATE	= 115	
EM_C166		= 116	
EM_M16C		= 117	
EM_DSPIC30F	= 118	
EM_CE		= 119	
EM_M32C		= 120	
				
EM_TSK3000	= 131	
EM_RS08		= 132	
EM_SHARC	= 133	
EM_ECOG2	= 134	
EM_SCORE7	= 135	
EM_DSP24	= 136	
EM_VIDEOCORE3	= 137	
EM_LATTICEMICO32 = 138	
EM_SE_C17	= 139	
EM_TI_C6000	= 140	
EM_TI_C2000	= 141	
EM_TI_C5500	= 142	
EM_TI_ARP32	= 143	
EM_TI_PRU	= 144	
				
EM_MMDSP_PLUS	=160	
EM_CYPRESS_M8C	=161	
EM_R32C		= 162	
EM_TRIMEDIA	= 163	
EM_QDSP6	= 164	
EM_8051		= 165	
EM_STXP7X	= 166	
EM_NDS32	= 167	
EM_ECOG1X	= 168	
EM_MAXQ30	= 169	
EM_XIMO16	= 170	
EM_MANIK	= 171	
EM_CRAYNV2	= 172	
EM_RX		= 173	
EM_METAG	= 174	
EM_MCST_ELBRUS	= 175	
EM_ECOG16	= 176	
EM_CR16		= 177	
EM_ETPU		= 178	
EM_SLE9X	= 179	
EM_L10M		= 180	
EM_K10M		= 181	
EM_AARCH64	= 183	
EM_AVR32	= 185	
EM_STM8		= 186	
EM_TILE64	= 187	
EM_TILEPRO	= 188	

EM_ALPHA =	0x9026

SHT_SYMTAB = 2
SHT_DYNSYM = 11
STT_FUNC = 2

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

Elf32_Addr  = ctypes.c_uint32
Elf32_Half  = ctypes.c_uint16
Elf32_Off   = ctypes.c_uint32
Elf32_Sword = ctypes.c_int32
Elf32_Word  = ctypes.c_uint32
Elf32_Lword = ctypes.c_uint64
Elf32_Hashelt = ctypes.c_uint32
Elf32_Size  = ctypes.c_uint32
Elf32_Ssize = ctypes.c_int32

Elf64_Addr  = ctypes.c_uint64
Elf64_Half  = ctypes.c_uint16
Elf64_Off   = ctypes.c_uint64
Elf64_Sword = ctypes.c_int32
Elf64_Sxword= ctypes.c_int64
Elf64_Word  = ctypes.c_uint32
Elf64_Lword = ctypes.c_uint64
Elf64_Xword = ctypes.c_uint64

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