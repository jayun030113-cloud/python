from pathlib import Path
import json, sqlite3, pickle, struct
from xml.etree import ElementTree as ET

folder = Path(__file__).parent

print("=== TXT ===")
print((folder / "tiles_hex_matrix.txt").read_text(encoding="utf-8").splitlines()[8])

print("\n=== JSON ===")
data = json.loads((folder / "tiles.json").read_text(encoding="utf-8"))
print(data["image"])
print("pixel[0][0]:", data["pixels_matrix"][0][0])

print("\n=== XML ===")
root = ET.parse(folder / "tiles.xml").getroot()
print(root.tag, root.attrib)
first_pixel = root.find("./row/pixel")
print("first pixel:", first_pixel.attrib)

print("\n=== SQLite ===")
conn = sqlite3.connect(folder / "tiles.sqlite")
cur = conn.cursor()
print("meta:", cur.execute("SELECT * FROM image_meta").fetchall())
print("first 3 pixels:", cur.execute("SELECT x, y, r, g, b, hex FROM pixels ORDER BY y, x LIMIT 3").fetchall())
conn.close()

print("\n=== Pickle ===")
with open(folder / "tiles.pkl", "rb") as f:
    obj = pickle.load(f)
print(obj.keys())
print("pixel[0][0]:", obj["pixels_matrix"][0][0])

print("\n=== RAW RGB ===")
raw = (folder / "tiles_rgb.raw").read_bytes()
print("raw byte count:", len(raw))
print("expected 16 x 16 x 3:", 16 * 16 * 3)
print("first pixel RGB:", tuple(raw[0:3]))
print("second pixel RGB:", tuple(raw[3:6]))

print("\n=== Custom binary ===")
blob = (folder / "tiles_custom_binary.tilebin").read_bytes()
magic = blob[:4]
width, height = struct.unpack("<HH", blob[4:8])
print("magic:", magic)
print("width, height:", width, height)
print("first pixel after header:", tuple(blob[8:11]))

if (folder / "tiles_array.npy").exists():
    print("\n=== NPY ===")
    import numpy as np
    arr = np.load(folder / "tiles_array.npy")
    print("shape:", arr.shape)
    print("dtype:", arr.dtype)
    print("pixel[0,0]:", arr[0,0].tolist())

if (folder / "tiles.parquet").exists():
    print("\n=== Parquet ===")
    import pyarrow.parquet as pq
    table = pq.read_table(folder / "tiles.parquet")
    print("schema:", table.schema)
    print("first row:", table.slice(0, 1).to_pylist()[0])
