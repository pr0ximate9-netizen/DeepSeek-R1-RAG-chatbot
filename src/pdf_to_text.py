import pymupdf
import os

#1. PDF 파일 열기
pdf_file_path = 'data\과정기반 작물모형을 이용한 웹 기반 밀 재배관리 의사결정 지원시스템 설계 및 구축.pdf'
doc = pymupdf.open(pdf_file_path)

#2. 텍스트 추출
# 2. 텍스트 추출
header_height = 80
footer_height = 80

full_text = ''

for page in doc:
    rect = page.rect

    # 영역 설정
    header_rect = pymupdf.Rect(
        0,
        0,
        rect.width,
        header_height
    )

    footer_rect = pymupdf.Rect(
        0,
        rect.height - footer_height,
        rect.width,
        rect.height
    )

    body_rect = pymupdf.Rect(
        0,
        header_height,
        rect.width,
        rect.height - footer_height
    )

    # 텍스트 추출
    header = page.get_text(clip=header_rect)
    footer = page.get_text(clip=footer_rect)
    text = page.get_text(clip=body_rect)

    full_text += text + '\n----------------------\n'
    
    
#3. 추출한 텍스트 파일이름 설정

pdf_file_name = os.path.basename(pdf_file_path)
pdf_file_name = os.path.splitext(pdf_file_name)[0] # 확장자 제거

#4. 추출한 텍스트 파일로 저장
txt_file_path = f"data/{pdf_file_name}_with_preprocessing.txt"
with open(txt_file_path, "w", encoding="utf-8") as f:
    f.write(full_text)

