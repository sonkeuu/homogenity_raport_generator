# from datetime import date
from openpyxl import Workbook, load_workbook
# from openpyxl.styles import Font, PatternFill
import sys
# import shutil
# import pylibjpeg
import os
# import pydicom
import numpy as np
from zmienne import my, mx, nx, ny, ex, ey, sx, sy, wx, wy, ile, roznica, points, lista_roi, images_list
from image import Image
# from roi import Roi

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        relative_path
    )

def images_picker(catalogue,cutted):
    n = 0
    print("")
    files = [f for f in os.listdir(catalogue) if f.lower().endswith(".dcm")]
    files.sort()
    print("Ilosc plikow:", len(files))
    files = files[cutted:-cutted]
    print("Analizowane pliki:", len(files))

    if len(files) == 0:
        return []

    indexes = np.linspace(0, len(files) - 1, ile, dtype=int)
    picked_files = [files[i] for i in indexes]

    for file in picked_files:
        n = n + 1

    print("Wybrane pliki:", n)

    return picked_files


# def start(catalogue,excel_name,r,cutted, images=None):
#     page_name = "pomiary"
#     reference_name = resource_path("ref.xlsx")
#
#     if not os.path.exists(reference_name):
#         raise FileNotFoundError(
#             f"Nie znaleziono pliku ref.xlsx:\n\n{reference_name}"
#         )
#
#     wb = load_workbook(reference_name)
#     ws = wb[page_name]
#     # rzad = 1
#     r0 = 5
#     c0 = 2
#
#     if images is None:
#         images_list.clear()
#
#     picked_files = images_picker(catalogue,cutted)
#
#     for number, name in enumerate(picked_files, start=1):
#
#         path = os.path.join(catalogue, name)
#
#         image = Image(
#             path=path,
#             number=number,
#             points=points,
#             radius=r
#         )
#         image.create_roi(points)
#         image.analyse_roi()
#         image.calculate()
#         images_list.append(image)
#
#         if number == 16:
#             c0 += 4
#             r0 = 5
#
#             ws.cell(row=r0 - 1, column=c0).value = "slice"
#             ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
#             ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"
#
#         ws.cell(row=r0,column=c0).value = image.number
#
#         for roi in image.rois_list:
#
#             ws.cell(row=r0,column=c0 + 1).value = roi.number
#             ws.cell(row=r0,column=c0 + 2).value = roi.mean
#
#             if image.number == 1:
#                 ws.cell(row=r0,column=c0 - 1).value = roi.location
#
#             r0 += 1
#
#     spacing_x = images_list[0].spacing_x
#     spacing_y = images_list[0].spacing_y
#     pole_px = np.pi * r ** 2
#     skala = 3 / 10
#     pole_cm = pole_px * skala ** 2
#
#     c0 += 4
#     r0 = 7
#
#     ws.cell(row=r0 - 1, column=c0).value = "slice"
#     ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
#     ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"
#
#     ws.cell(row=r0 - 1, column=c0 + 1).value = "Mean"
#     ws.cell(row=r0 - 1, column=c0 + 2).value = "Min"
#     ws.cell(row=r0 - 1, column=c0 + 3).value = "Max"
#     ws.cell(row=r0 - 1, column=c0 + 4).value = "U"
#     ws.cell(row=r0 - 3, column=c0).value = "SLICE"
#
#     meanMean= []
#     meanMin = []
#     meanMax = []
#
#     for image in images_list:
#         ws.cell(row=r0,column=c0).value = image.number
#         ws.cell(row=r0,column=c0 + 1).value = image.im_mean
#         ws.cell(row=r0,column=c0 + 2).value = image.im_min
#         ws.cell(row=r0,column=c0 + 3).value = image.im_max
#         ws.cell(row=r0,column=c0 + 4).value = image.uval
#
#         r0 += 1
#
#         meanMin.append(image.im_min)
#         meanMax.append(image.im_max)
#         meanMean.append(image.im_mean)
#
#     phantomMean = round(sum(meanMean) / len(meanMean),3)
#     phantomMin = round(min(meanMin),3)
#     phantomMax = round(max(meanMax),3)
#
#     phantomU = round((phantomMax - phantomMin) /(phantomMax + phantomMin) * 100,2)
#
#     r0 += 6
#
#     ws.cell(row=r0 - 3,column=c0).value = "FANTOM"
#     ws.cell(row=r0 - 1,column=c0 + 1).value = "Mean"
#     ws.cell(row=r0 - 1,column=c0 + 2).value = "Min"
#     ws.cell(row=r0 - 1,column=c0 + 3).value = "Max"
#     ws.cell(row=r0 - 1,column=c0 + 4).value = "U"
#     ws.cell(row=r0,column=c0 + 1).value = phantomMean
#     ws.cell(row=r0,column=c0 + 2).value = phantomMin
#     ws.cell(row=r0,column=c0 + 3).value = phantomMax
#     ws.cell(row=r0,column=c0 + 4).value = phantomU
#
#     wb.save(excel_name)
#
#     print("")
#     print("Wyniki zostały zapisane w pliku:", excel_name)

def start(catalogue, excel_name, diameter_cm, cutted, images=None):
    skala = 3.2
    diameter_px = diameter_cm * skala
    radius_px = diameter_px/2
    page_name = "pomiary"
    reference_name = resource_path("ref.xlsx")

    if not os.path.exists(reference_name):
        raise FileNotFoundError(
            f"Nie znaleziono pliku ref.xlsx:\n\n{reference_name}"
        )

    wb = load_workbook(reference_name)
    ws = wb[page_name]

    r0 = 5
    c0 = 2

    if images is None:
        print("images is none")
        images_list.clear()

        picked_files = images_picker(catalogue, cutted)

        for number, name in enumerate(picked_files, start=1):
            path = os.path.join(catalogue, name)

            image = Image(
                path=path,
                number=number,
                points=points,
                diameter_cm=diameter_cm
            )

            image.create_roi(points)
            image.analyse_roi()
            image.calculate()

            images_list.append(image)

        images_to_process = images_list.copy()

    else:
        print("images is NOT none")

        for image in images:
            print(image.rois_list[2].diameter_cm)
            image.analyse_roi()
            image.calculate()

        images_to_process = images.copy()

    if not images_to_process:
        print("BŁĄD: lista images jest pusta!")
        return

    ws.cell(row=r0 - 1, column=c0).value = "slice"
    ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"

    for image in images_to_process:

        if image.number == 16:
            c0 += 4
            r0 = 5

            ws.cell(row=r0 - 1, column=c0).value = "slice"
            ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
            ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"

        ws.cell(row=r0, column=c0).value = image.number

        for roi in image.rois_list:

            ws.cell(row=r0, column=c0 + 1).value = roi.number
            ws.cell(row=r0, column=c0 + 2).value = roi.mean

            if image.number == 1:
                ws.cell(row=r0, column=c0 - 1).value = roi.location

            r0 += 1

    spacing_x = images_to_process[0].spacing_x
    spacing_y = images_to_process[0].spacing_y

    pole_px = np.pi * (radius_px ** 2)
    pole_cm = pole_px / (skala ** 2)

    c0 += 4
    r0 = 7

    ws.cell(row=r0 - 1, column=c0 + 1).value = "Mean"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "Min"
    ws.cell(row=r0 - 1, column=c0 + 3).value = "Max"
    ws.cell(row=r0 - 1, column=c0 + 4).value = "U"
    ws.cell(row=r0 - 3, column=c0).value = "SLICE"

    meanMean = []
    meanMin = []
    meanMax = []

    for image in images_to_process:

        ws.cell(row=r0, column=c0).value = image.number
        ws.cell(row=r0, column=c0 + 1).value = image.im_mean
        ws.cell(row=r0, column=c0 + 2).value = image.im_min
        ws.cell(row=r0, column=c0 + 3).value = image.im_max
        ws.cell(row=r0, column=c0 + 4).value = image.uval

        r0 += 1

        meanMin.append(image.im_min)
        meanMax.append(image.im_max)
        meanMean.append(image.im_mean)

    phantomMean = round(sum(meanMean) / len(meanMean), 3)
    phantomMin = round(min(meanMin), 3)
    phantomMax = round(max(meanMax), 3)

    phantomU = round((phantomMax - phantomMin) /(phantomMax + phantomMin) * 100,2)

    r0 += 6

    ws.cell(row=r0 - 3, column=c0).value = "FANTOM"
    ws.cell(row=r0 - 1, column=c0 + 1).value = "Mean"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "Min"
    ws.cell(row=r0 - 1, column=c0 + 3).value = "Max"
    ws.cell(row=r0 - 1, column=c0 + 4).value = "U"

    ws.cell(row=r0, column=c0 + 1).value = phantomMean
    ws.cell(row=r0, column=c0 + 2).value = phantomMin
    ws.cell(row=r0, column=c0 + 3).value = phantomMax
    ws.cell(row=r0, column=c0 + 4).value = phantomU

    wb.save(excel_name)

    # images_list.clear()
    # images_list.extend(images_to_process)

    print("")
    print("Wyniki zostały zapisane w pliku:", excel_name)