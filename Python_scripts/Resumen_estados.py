# Resumen Estados Script
# This script processes PDF files from a specified folder, extracts relevant financial information,
# and consolidates the data into an Excel file.

import os
import re
from itertools import combinations

import pandas as pd
from pdfminer.high_level import extract_text

CARPETA = r"C:\\Users\\nitem\\BAC Historical"
SALIDA = "bac_consolidado.xlsx"

MESES = {
    "ENE": "01",
    "FEB": "02",
    "MAR": "03",
    "ABR": "04",
    "MAY": "05",
    "JUN": "06",
    "JUL": "07",
    "AGO": "08",
    "SET": "09",
    "SEP": "09",
    "OCT": "10",
    "NOV": "11",
    "DIC": "12",
}


def extraer_ano(texto):
    # Extract ANY date-like token anywhere in the PDF
    matches = re.findall(r"\b(\d{2})/([A-ZÁÉÍÓÚÑ]{3})/(\d{2})\b", texto)
    if not matches:
        return None
    # Corte date is ALWAYS the last date in the PDF
    return "20" + matches[-1][2]


def procesar_pdf(ruta):
    texto = extract_text(ruta)
    ano = extraer_ano(texto)
    if not ano:
        print("⚠ No se encontró año en:", ruta)
        return []

    lineas = [l.strip() for l in texto.split("\n") if l.strip()]

    # -------------------------
    # 1. REFERENCES BLOCK
    # -------------------------
    i_ref = lineas.index("NO. REFERENCIA") + 1
    ref_index = i_ref
    refs = []
    while ref_index < len(lineas) and lineas[ref_index].isdecimal():
        refs.append(lineas[ref_index])
        ref_index += 1

    # -------------------------
    # 2. DATES BLOCK
    # -------------------------
    i_fecha = lineas.index("FECHA") + 1
    fechas = []
    j = i_fecha
    while j < len(lineas) and re.match(r"[A-Z]{3}/\d{2}", lineas[j]):
        fechas.append(lineas[j])
        j += 1

    # -------------------------
    # 3. CONCEPTS BLOCK
    # Concepts appear AFTER the FECHA block and BEFORE CERTAIN WORDS
    # -------------------------
    i_concepto = lineas.index("FECHA") + 1
    f_concepto = lineas.index("SERVICIO AL CLIENTE") - 1
    conceptos = lineas[i_concepto:f_concepto]
    conceptos = [
        c
        for c in conceptos
        if c
        not in ("CONCEPTO", "DÉBITOS", "CRÉDITOS", "SALDO AL CORTE", "ÚLTIMA LÍNEA")
        and c not in fechas
        and c[0].isdecimal() == False
        and c[0] != "."
    ]

    # -----------------------------
    # 4. Locate CUADRO RESUMEN block
    # -----------------------------
    resumen_start = None
    resumen_end = None

    for i, line in enumerate(lineas):
        if "CUADRO RESUMEN" in line:
            resumen_start = i
        if "Estado de Cuenta:" in line and resumen_start is not None:
            resumen_end = i
            break

    if resumen_start is None or resumen_end is None:
        raise ValueError("Could not locate CUADRO RESUMEN block.")

    resumen_block = lineas[resumen_start:resumen_end]

    # -----------------------------
    # 5. Extract debit/credit counts + saldos
    # -----------------------------
    debit_qty = None
    credit_qty = None

    found_saldo_anterior = False
    found_saldo_fecha = False
    numeric_candidates = []

    for i, line in enumerate(resumen_block):
        # Debit/Credit quantities (two TOTAL lines)
        if line.upper() == "TOTAL" and i + 1 < len(resumen_block):
            nxt = resumen_block[i + 1]
            if nxt.isdigit():
                if debit_qty is None:
                    debit_qty = int(nxt)
                elif credit_qty is None:
                    credit_qty = int(nxt)

        # Detect labels
        if "SALDO ANTERIOR" in line.upper():
            found_saldo_anterior = True
        if "SALDO A LA FECHA" in line.upper():
            found_saldo_fecha = True

        # After both labels appear, collect numeric values
        if found_saldo_anterior and found_saldo_fecha and re.match(r"^\d{1,3}(?:,\d{3})*\.\d{2}$", line):
            numeric_candidates.append(float(line.replace(",", "")))

    if debit_qty is None or credit_qty is None:
        raise ValueError("Could not determine debit/credit quantities.")

    if len(numeric_candidates) < 2:
        raise ValueError("Could not extract saldo anterior and saldo a la fecha.")

    saldo_anterior = numeric_candidates[0]
    saldo_fecha = numeric_candidates[1]

    # -----------------------------
    # 6. Extract ONLY transaction table (structural detection)
    # -----------------------------
    # Find table start and end (FECHA and SERVICIO AL CLIENTE)
    table_start = None
    for i, line in enumerate(lineas):
        if line.upper() == "FECHA":
            table_start = i
            break

    if table_start is None:
        raise ValueError("Could not locate transaction table start (CONCEPTO).")

    table_end = None
    for i, line in enumerate(lineas):
        if line.upper() == "SERVICIO AL CLIENTE":
            table_end = i - 1
            break

    if table_end is None:
        raise ValueError(
            "Could not locate transaction table end (SERVICIO AL CLIENTE)."
        )

    # Structural patterns
    amount_pattern = re.compile(r"^\d{1,3}(?:,\d{1,3})*\.\d{2}$|^\.\d{2}$")
    # reference_pattern = re.compile(r"^\d{9}$")
    # date_pattern = re.compile(r"^[A-Z]{3}/\d{2}$")  # e.g., FEB/28

    table_block = lineas[table_start:table_end]

    # -----------------------------
    # 7. Extract amounts ONLY from table block
    # -----------------------------
    amounts = []
    for line in table_block:
        if amount_pattern.match(line):
            if line.startswith("."):
                amounts.append(float("0" + line))
            else:
                amounts.append(float(line.replace(",", "")))

    if len(amounts) != debit_qty + credit_qty:
        raise ValueError(
            f"Transaction amount mismatch: found {len(amounts)}, expected {debit_qty + credit_qty}"
        )
    # -----------------------------
    # 8. Classify amounts using accounting equation
    # -----------------------------
    creditos = []
    debitos = []
    indices = range(len(amounts))

    for debit_indices in combinations(indices, debit_qty):
        debit_indices = set(debit_indices)

        debits = sum(amounts[i] for i in debit_indices)
        credits = sum(amounts[i] for i in indices if i not in debit_indices)

        if abs((saldo_anterior - debits + credits) - saldo_fecha) < 0.01:
            result = []
            for i, amt in enumerate(amounts):
                kind = "DEBITO" if i in debit_indices else "CREDITO"
                if kind == "DEBITO":
                    debitos.append(amt)
                else:
                    creditos.append(amt)
                result.append((amt, kind))

    # -------------------------
    # 9. PAD ALL LISTS TO MATCH NUMBER OF REFERENCES
    # -------------------------
    n = len(refs)

    fechas += ["ENE/01"] * (n - len(fechas))
    conceptos += [""] * (n - len(conceptos))
    debitos += ["0"] * (n - len(debitos))
    creditos += ["0"] * (n - len(creditos))

    # -------------------------
    # 10. BUILD ROWS
    # -------------------------
    registros = []

    deb_i = 0
    cre_i = 0
    cuenta = "C" + lineas[1].strip("Cuenta IBAN:")

    for i in range(n):
        ref = refs[i]
        fecha_raw = fechas[i]
        concepto = conceptos[i]

        mes = MESES.get(fecha_raw[:3].upper(), "01")
        dia = fecha_raw[4:]
        fecha = f"{ano}-{mes}-{dia}"

        deb = 0.0
        cre = 0.0
        c = concepto.upper()

        if deb_i < len(debitos) and (
            "PAGO" in c or "SINPE" in c or "RETIRO" in c or "COBRO" in c
        ):
            deb = float(debitos[deb_i])
            deb_i += 1
            registros.append(
                {
                    "cuenta": cuenta,
                    "referencia": ref,
                    "fecha": fecha,
                    "concepto": concepto,
                    "debito": deb,
                    "credito": 0,
                }
            )
        elif cre_i < len(creditos):
            cre = float(creditos[cre_i])
            cre_i += 1
            registros.append(
                {
                    "cuenta": cuenta,
                    "referencia": ref,
                    "fecha": fecha,
                    "concepto": concepto,
                    "debito": 0,
                    "credito": cre,
                }
            )

    return registros


# -------------------------
# PROCESS ALL PDFs
# -------------------------
todas = []

for archivo in os.listdir(CARPETA):
    if archivo.lower().endswith(".pdf"):
        ruta = os.path.join(CARPETA, archivo)
        print("Procesando:", ruta)
        todas.extend(procesar_pdf(ruta))

df = pd.DataFrame(todas)
df.to_excel(SALIDA, index=False)

print("\nArchivo generado:", SALIDA)
