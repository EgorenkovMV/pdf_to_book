# pdf_to_book

Simple python script to split given .pdf book scans in format:<br />
if starts with single page:<br />
    scan1: page1;<br />
    scan2: page2, page3;<br />
    ...

if starts from double:<br />
    scan1: page1, page2;<br />
    scan2: page3, page4;<br />
    ...

into the format sutable for printing in small booklets. Booklets then can be printed and sewn together<br />
Format example (BOOKLET_SIZE_PAGES = 8):<br />
    scan1: page8, page1;<br />
    scan2: page2, page7;<br />
    scan3: page6, page3;<br />
    scan4: page4, page5;<br />

Assumptions made:

1. Output is two vertical pages, resulting in horizontal output page
2. W / H ratio of output page is less then of A4 format, but pages are vertical (1 < W / H < 1.412)
3. Vertical pages (W < H) in input pdf are single pages, horizontal pages (W > H) are double pages

## Setup

Only tested on Windows 10. 

### poppler

[Download](https://github.com/oschwartz10612/poppler-windows/releases/) and unpack

### pip deps

- pdf2image (poppler wrapper)
- fpdf2 (creates PDFs)
- opencv-python (processes images)
    - PIL
