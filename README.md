# Pixel Tile Multi-Format Lab

이 폴더는 같은 16 x 16 RGB 픽셀 타일 데이터를 여러 파일 형식으로 표현한 실습 자료입니다.

## 공통 데이터

- width: 16
- height: 16
- mode: RGB
- pixel count: 256
- one pixel: x, y, r, g, b, hex
- raw RGB bytes: 16 x 16 x 3 = 768 bytes

## 파일별 의미

### tiles_hex_matrix.txt
사람이 읽기 쉬운 텍스트 표현입니다.
각 픽셀을 `#RRGGBB` 색상 코드로 나타냅니다.

### tiles.json
객체와 배열로 표현합니다.
`pixels_matrix`는 2차원 배열이고, `pixels_flat`은 표처럼 펼친 배열입니다.

### tiles.xml
태그 트리로 표현합니다.
`<image>` 안에 `<row>`가 있고, 그 안에 `<pixel>` 태그가 있습니다.

### tiles.sqlite
관계형 데이터베이스로 표현합니다.
`image_meta` 테이블과 `pixels` 테이블이 있습니다.

### tiles.xlsx
엑셀 파일로 표현합니다.
`Pixel Table`, `Hex Matrix`, `Summary` 시트가 있습니다.
`Hex Matrix` 시트에서는 셀 하나가 픽셀 타일 하나입니다.

### tiles.pkl
파이썬 객체를 바이너리로 저장한 것입니다.
파이썬의 dict/list 구조가 강하게 보존됩니다.

### tiles.parquet
컬럼 기반 표 형식입니다.
x, y, r, g, b, hex 열을 컬럼 단위로 저장합니다.
생성 여부: False

### tiles_array.npy
NumPy 배열 형식입니다.
형태는 `(16, 16, 3)`입니다.
생성 여부: True

### tiles_rgb.raw
헤더 없는 순수 RGB 바이트입니다.
가로/세로/채널 정보를 파일 자체는 모릅니다.

### tiles_custom_binary.tilebin
직접 만든 작은 바이너리 형식입니다.
앞 8바이트는 헤더입니다.

- 0~3 byte: `TILE`
- 4~5 byte: width
- 6~7 byte: height
- 8 byte 이후: RGB 픽셀 바이트

## 실행 방법

```bash
pip install pillow numpy pyarrow
python read_all_tile_formats.py
```

일부 패키지가 없어도 기본 형식 TXT, JSON, XML, SQLite, Pickle, RAW, Custom Binary는 읽을 수 있습니다.

## 핵심 질문

같은 픽셀 데이터라도 파일 형식에 따라 다음이 달라집니다.

1. 사람이 읽기 쉬운가?
2. 2차원 구조가 보존되는가?
3. 타입 정보가 보존되는가?
4. 압축되는가?
5. 다른 프로그램과 호환되는가?
6. 픽셀 데이터만 있는가, 메타데이터도 있는가?
