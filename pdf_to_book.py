import os
import time
from pathlib import Path

import pdf2image
import cv2
import PIL
from fpdf import FPDF
import numpy as np


'''
Programm to split given .pdf book scans in format:
If starts with single page:
    scan1: page1
    scan2: page2, page3
    ...

if starts from double:
    scan1: page1, page2
    scan2: page3, page4
    ...

Into the format sutable for printing in small booklets. Booklets then can be printed and sewn together
Format example (BOOKLET_SIZE_PAGES = 8):
    scan1: page1, page8
    scan2: page2, page7
    scan3: page3, page6
    scan4: page4, page5

'''

FILE_PATH = Path('./Thousand_Year_Old_Vampire.pdf')
TEMP_IMG_FOLDER = Path('./temp_img')
STARTS_WITH_SINGLE = True
ENDS_WITH_SINGLE = True
BOOKLET_SIZE_PAGES = 32
IMGS_ARE_CACHED = True

if IMGS_ARE_CACHED:
    image_paths = os.listdir(TEMP_IMG_FOLDER)
else:
    # NOTE: this job cannot be stopped even if you kill the main python process
    time_start = time.perf_counter()
    image_paths = pdf2image.convert_from_path(
        FILE_PATH, dpi=400, output_folder=TEMP_IMG_FOLDER, paths_only=True,
        poppler_path='D:\\dev\\pdf_to_book\\poppler\\Release-25.12.0-0\\poppler-25.12.0\\Library\\bin'
        )
    print(f"PDF processing time: {time.perf_counter() - time_start} seconds")

def cut_cv_image(image: cv2.Mat):
    width = image.shape[1]
    width_cutoff = width // 2
    page1 = image[:, :width_cutoff]
    page2 = image[:, width_cutoff:]
    return (page1, page2)

def join_cv_image(page1: cv2.Mat, page2: cv2.Mat):
    return cv2.hconcat([page1, page2])

def image_cv2pil(image):
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    return PIL.Image.fromarray(image)

pages = []
for image_path in image_paths:
    image = cv2.imread(TEMP_IMG_FOLDER / image_path)
    hetght = image.shape[0]
    width = image.shape[1]
    if hetght < width:
        # Horisontal image - assuming here that it is a double page
        page1, page2 = cut_cv_image(image)
    else:
        page1, page2 = image, None

    pages.append(page1) if page1 is not None else ...
    pages.append(page2) if page2 is not None else ...

pages_count = len(pages)
print(f'Total pages: {pages_count}')
for _ in range(pages_count % 4):
    img = np.ones(pages[0].shape, dtype=np.uint8)
    blank_image = 255 * img
    pages.append(blank_image)
    print('Added blank white page at the end')

pages_count = len(pages)

booklets_count = pages_count // BOOKLET_SIZE_PAGES
last_booklet_size = pages_count % BOOKLET_SIZE_PAGES

alinement = 'left'
booklet_start = 0
for booklet in range(booklets_count + 1):
    booklet_size = BOOKLET_SIZE_PAGES if booklet != booklets_count else last_booklet_size

    pdf = FPDF()
    booklet_end = booklet_start + booklet_size - 1
    for page in range(booklet_start, booklet_start + (booklet_size // 2)):
        # Assuming here that aspect ratio w/h is less than of A4 (less than 297/210)
        first_page_no = page
        second_page_no = booklet_end - (page - booklet_start)

        # Outer double page have pages inverted
        if second_page_no % 2 == 1:
            first_page_no, second_page_no = second_page_no, first_page_no
        double_page = join_cv_image(pages[first_page_no], pages[second_page_no])
        print(f'Pages: {first_page_no} + {second_page_no}, double_page size {double_page.shape}')

        if alinement == 'left':
            x = 0
            alinement = 'right'
        else:
            A4_height = pdf.h
            A4_width = pdf.w
            im_height = double_page.shape[0]
            im_width = double_page.shape[1]
            
            cv2A4_ratio = float(im_height) / float(A4_height)
            x = A4_width - int(float(im_width) / cv2A4_ratio)
            alinement = 'left'

        im_pil = image_cv2pil(double_page)
        pdf.add_page(orientation='landscape', format='a4')
        pdf.image(im_pil, x, 0, 0, pdf.h)
        
    booklet_start += booklet_size
    pdf.output(f'output/booklet_No_{booklet}.pdf')
    print(f'Saved booklet No {booklet} with size {booklet_size}')