from datetime import date
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
import sys
import shutil
import pylibjpeg
import os
import pydicom
import numpy as np
import tkinter as tk
from tkinter import filedialog


# ----------------------------------------------
# definicje
# ----------------------------------------------

def analiza_roi(obraz, x0, y0, r):
    y, x = np.ogrid[:obraz.shape[0], :obraz.shape[1]]
    maska = (x - x0) ** 2 + (y - y0) ** 2 <= r ** 2
    roi = obraz[maska]
    return round(roi.min(), 3), round(roi.max(), 3), round(roi.mean(), 3)

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        relative_path
    )

def start_programu(katalog,nazwa_excela,r,progress_callback=None):

    # ---------------------------------------------
    # zmienne
    # ---------------------------------------------
    dzisiaj = date.today().strftime("%m.%Y")

    nazwa_arkusza = "pomiary"
    nazwa_wczytanie = resource_path("ref.xlsx")

    n = 0
    ile = 30
    odciete = 11
    #r = 5
    roznica = 21

    mx = 128
    my = 128

    # N
    nx = 128
    ny = my - roznica

    # E
    ex = mx + roznica
    ey = 128

    # W
    wx = mx - roznica
    wy = 128

    # S
    sx = 128
    sy = my + roznica

    punkty = {
        "środek": (mx, my),
        "prawo": (ex, ey),
        "dół": (sx, sy),
        "lewo": (wx, wy),
        "góra": (nx, ny)
    }

    pole = np.pi * r ** 2

    if not os.path.exists(nazwa_wczytanie):
        raise FileNotFoundError(
            f"Nie znaleziono pliku ref.xlsx:\n\n{nazwa_wczytanie}"
        )

    wb = load_workbook(nazwa_wczytanie)
    ws = wb[nazwa_arkusza]

    rzad = 1
    r0 = 5
    c0 = 2
    lista = []

    # ---------------------------------------------

    #root = tk.Tk()
    #root.withdraw()

    # print("Plik",plik,"został otwarty.")
    # ds = pydicom.dcmread(plik)

    print("r =",r)

    pliki = [f for f in os.listdir(katalog) if f.lower().endswith(".dcm")]
    pliki.sort()
    print("Ilosc plikow:", len(pliki))
    pliki = pliki[odciete:-odciete]
    print("Analizowane pliki:", len(pliki))

    indeksy = np.linspace(0, len(pliki) - 1, ile, dtype=int)
    wybrane = [pliki[i] for i in indeksy]

    for plik in wybrane:
        # print("Wybrano:",plik)
        n = n + 1

    print("Wybrane pliki:", n)

    # ws["B4"] = "slice"
    # ws["C4"] = "ROI"
    # ws["D4"] = "MEAN [Bq/ml]"

    # ws["F4"] = "slice"
    # ws["G4"] = "ROI"
    # ws["H4"] = "MEAN [Bq/ml]"

    ws.cell(row=r0 - 1, column=c0).value = "slice"
    ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"

    for nazwa in wybrane:
        sciezka = os.path.join(katalog, nazwa)
        # print("Otwarto:",nazwa)
        ds = pydicom.dcmread(sciezka)
        obraz = ds.pixel_array.astype(np.float32)
        slope = float(ds.get("RescaleSlope", 1))
        intercept = float(ds.get("RescaleIntercept", 0))
        obrazb = obraz * slope + intercept

        if rzad == 16:
            c0 = c0 + 4
            r0 = 5
            ws.cell(row=r0 - 1, column=c0).value = "slice"
            ws.cell(row=r0 - 1, column=c0 + 1).value = "ROI"
            ws.cell(row=r0 - 1, column=c0 + 2).value = "MEAN [Bq/ml]"

        ws.cell(row=r0, column=c0).value = rzad
        rzad = rzad + 1
        a = 1
        mean_sr = []

        for nazwa_roi, (x0, y0) in punkty.items():
            minimum, maximum, mean = analiza_roi(obrazb, x0, y0, r)
            ws.cell(row=r0, column=c0 + 1).value = a
            ws.cell(row=r0, column=c0 + 2).value = round(mean, 3)
            a = a + 1
            r0 = r0 + 1
            # print("----",nazwa_roi,"----")
            # print("Min:",min)
            # print("Max:",max)
            # print("Mean:",mean)
            mean_sr.append(mean)
            if rzad == 2:
                ws.cell(row=r0 - 1, column=c0 - 1).value = nazwa_roi

        mins = min(mean_sr)
        maxs = max(mean_sr)
        meansr = round(sum(mean_sr) / len(mean_sr), 3)
        wartosci = [round(float(mins), 2), round(float(maxs), 2), round(float(meansr), 2)]
        lista.append(wartosci)

    spacing_y = float(ds.PixelSpacing[0])
    spacing_x = float(ds.PixelSpacing[1])

    # pole_mm = np.pi * (r*spacing_x) * (r*spacing_y)
    pole_px = np.pi * r ** 2
    skala = 3 / 10

    pole_cm = pole_px * skala ** 2

    # print(pole_cm)

    c0 = c0 + 4
    r0 = 7
    b = 1

    ws.cell(row=r0 - 1, column=c0 + 1).value = "Mean"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "Min"
    ws.cell(row=r0 - 1, column=c0 + 3).value = "Max"
    ws.cell(row=r0 - 1, column=c0 + 4).value = "U"

    ws.cell(row=r0 - 3, column=c0).value = "SLICE"

    sredniaMean = []
    sredniaMin = []
    sredniaMax = []
    sredniaU = []

    for element in lista:
        ws.cell(row=r0, column=c0).value = b
        ws.cell(row=r0, column=c0 + 1).value = element[2]  # mean
        ws.cell(row=r0, column=c0 + 2).value = element[0]  # min
        ws.cell(row=r0, column=c0 + 3).value = element[1]  # max
        U = round((element[1] - element[0]) / (element[1] + element[0]) * 100, 1)
        ws.cell(row=r0, column=c0 + 4).value = U
        r0 = r0 + 1
        b = b + 1
        sredniaMin.append(element[0])
        sredniaMax.append(element[1])
        sredniaMean.append(element[2])
    # sredniaU.append(U)

    SMean = round(sum(sredniaMean) / len(sredniaMean), 3)
    MMin = round(min(sredniaMin), 3)
    MMax = round(max(sredniaMax), 3)
    # SU = round(sum(sredniaU) / len(sredniaU),1)
    SU = round((MMax - MMin) / (MMax + MMin) * 100, 1)

    # print(SMax)

    r0 = r0 + 6

    ws.cell(row=r0 - 3, column=c0).value = "FANTOM"

    ws.cell(row=r0 - 1, column=c0 + 1).value = "Mean"
    ws.cell(row=r0 - 1, column=c0 + 2).value = "Min"
    ws.cell(row=r0 - 1, column=c0 + 3).value = "Max"
    ws.cell(row=r0 - 1, column=c0 + 4).value = "U"

    ws.cell(row=r0, column=c0 + 1).value = SMean
    ws.cell(row=r0, column=c0 + 2).value = MMin
    ws.cell(row=r0, column=c0 + 3).value = MMax
    ws.cell(row=r0, column=c0 + 4).value = SU

    wb.save(nazwa_excela)

    print("Wyniki zostały zapisane w pliku:", nazwa_excela)




