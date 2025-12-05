from pathlib import Path
import subprocess
from typing import List

def get_readelf_exports(so_path: Path) -> List[str]:
    exports: List[str] = []
   
    cmd = ["readelf", "-W", "-s", str(so_path)]
    
    try:
        output = subprocess.check_output(cmd, text=True).splitlines()
    except FileNotFoundError:
        print("Error: 'readelf' not found. Please install binutils.")

    for line in output:
        parts = line.split()
        if len(parts) < 8:
            continue

        try:
            sym_size = int(parts[2])
            sym_type = parts[3]
            sym_bind = parts[4]
            sym_ndx = parts[6]
            sym_name = parts[7]

            if sym_type not in ['FUNC']:
                continue

            if sym_bind not in ['GLOBAL']:
                continue

            if sym_ndx == 'UND':
                continue

            if sym_size <= 0:
                continue
            
            clean_name = sym_name.split('@')[0]
            exports.append(clean_name)

        except (ValueError, IndexError):
            continue

    return exports