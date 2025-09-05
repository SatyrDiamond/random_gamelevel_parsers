
from objects.data_bytes import bytereader
from objects import gumboy_msf
import glob

paths = glob.glob('Data\\Levels\\*.MAP', recursive=True)

byr_map = bytereader.bytereader()
for path in paths:
	byr_map.load_file(path)
	gumboy_msf.msf_header(byr_map, path)