import sys

from PIL import Image
from typing import cast
from pathlib import Path

def manipulate_chroma(raw_path: Path, out_path: Path) -> None:
	with Image.open(raw_path).convert('RGBA') as img:
		dim_x, dim_y = img.size
		left, upper = dim_x-1, dim_y-1
		right, lower = 0, 0
		pixels = img.load()
		assert pixels is not None, 'failed to load image pixels'
		max_green = 0
		for col in range(dim_x):
			for row in range(dim_y):
				r0, g0, b0, a0 = cast(tuple[int, ...], pixels[col,row])
				if g0 > max_green:
					max_green = g0
					if max_green == 255: break
				#if:
			#for:
			if max_green == 255: break
		#for:
		for col in range(dim_x):
			for row in range(dim_y):
				r0, g0, b0, a0 = cast(tuple[int, ...], pixels[col,row])
				a1 = max(0, min(255, round(255 * (1 - (g0 / max_green)))))
				v1 = 255 - max(0, min(255, round((r0 + g0 + b0) / 3)))
				pixels[col,row] = (v1, v1, v1, a1)
				if a1 > 0:
					if col < left: left = col
					if col > right: right = col
					if row < upper: upper = row
					if row > lower: lower = row
				#if:
			#for:
		#for:
		with img.crop((left, upper, right, lower)) as out:
			out.save(out_path)
			out.close()
		#with:
		img.close()
	#with:
#def:

if __name__ == '__main__':
	raw_root = Path('./weapons/raw')
	out_root = Path('./weapons/')
	file_count = 0
	for img_path in raw_root.rglob(r'*.png'):
		file_count += 1
		sys.stdout.write(f'\r\033[K{file_count}. {img_path.name}')
		manipulate_chroma(
			img_path,
			out_root / img_path.name,
		)
	#for:
	sys.stdout.write(f'\r\033[KDone processing {file_count} {'file' if file_count == 1 else 'files'}!')
#if: