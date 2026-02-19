from fuzzywuzzy import fuzz

import Levenshtein

from docx import Document
from docx.shared import Inches

def extract_text_from_docx(filename):
    """Извлекает текст из .docx файла"""
    doc = Document(filename)
    return '\n'.join([paragraph.text for paragraph in doc.paragraphs])

import logging
import time
logging.basicConfig(
    level=logging.INFO,
    filename="time.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)



def levenstein(str_1,str_2):
    n , m = len(str_1),len(str_2)
    if n > m:
        str_1, str_2 = str_2, str_1
        n, m = m, n
    current_row = range(n + 1)
    for i in range(1 , m + 1):
        previous_row , current_row = current_row, [i] + [0] * n
        for j in range(1, n + 1):
            add, delete, change = previous_row[j] + 1, current_row[j - 1] + 1, previous_row[j - 1]
            if str_1[j - 1] != str_2[i - 1]:
                change += 1
            current_row[j] = min(add, delete, change)

    return current_row[n]

text1 = extract_text_from_docx('Текст1.docx')
text2 = extract_text_from_docx('Текст2.docx')
strt = time.time()

print(levenstein(text1, text2))

end = time.time()
logging.info(f'Время выполнения:{end - strt}')

strt = time.time()

print(fuzz.ratio(text1, text2))

end = time.time()
logging.info(f'Время выполнения:{end - strt}')

strt = time.time()

print(Levenshtein.distance(text1, text2))

end = time.time()
logging.info(f'Время выполнения:{end - strt}')

