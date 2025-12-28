# pdf_to_book

Programm to split given .pdf book scans in format:
If starts with single page:
    scan1: page1
    scan2: page2, page3
    ...

if starts from double:
    scan1: page1, page2
    scan2: page3, page4
    ...

into the format sutable for printing in small booklets. Booklets then can be printed and sewn together
Format example (BOOKLET_SIZE_PAGES = 8):
    scan1: page8, page1
    scan2: page2, page7
    scan3: page6, page3
    scan4: page4, page5

Assumptions made:

1. Output is two vertical pages, resulting in horizontal output page
2. W / H ratio of output page is less then of A4 format, but pages are vertical (1 < W / H < 1.412)
3. Vertical pages (W < H) in input pdf are single pages, horizontal pages (W > H) are double pages

## Setup

Only tested on Windows 10

### poppler

- [Download](https://github.com/oschwartz10612/poppler-windows/releases/) and unpack
- Add poppler to PATH

### pip deps

- pdf2image (poppler wrapper)
- fpdf2
- opencv-python
    - PIL
