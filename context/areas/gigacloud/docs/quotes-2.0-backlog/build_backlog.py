#!/usr/bin/env python3
"""Write the Quotes 2.0 backlog (backlog_data.py, same folder) into its Google Sheet.

Usage:
  GSHEETS_TOKEN=~/Documents/GitHub/AO-Personal-OS/automations/gsheets/.work/token.json \
    python3 build_backlog.py [--dry-run]

Idempotent: all three tabs («Беклог», «Реалізація», «Джерела») are cleared and rewritten
from the data file, so edit backlog_data.py and re-run; never hand-edit the sheet's structure.
Status and «Обговорено» colours come from conditional formatting on those two
columns, so a status changed in the sheet recolours itself.
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path.home() / "Documents/GitHub/AO-Personal-OS"
sys.path.insert(0, str(REPO / "automations/gsheets"))
import gsheets  # noqa: E402

_spec = importlib.util.spec_from_file_location("backlog_data", HERE / "backlog_data.py")
D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(D)

BACKLOG, IMPL, SOURCES = "Беклог", "Реалізація", "Джерела"
FONT = "Arial"
INK, MUTED, RULE, LINK = "#1F2328", "#6B7280", "#D9DDE3", "#1A56B8"
HEADER_BG = "#24324A"
SECTION_BG = {"E": "#DCE6F4", "T": "#E1EFE0", "D": "#FBE8CF", "Z": "#ECECEC"}
STATUS_STYLE = {  # value -> (background, text)
    "Погоджено": ("#D4EAD2", "#1E4D1C"),
    "Рішення озвучено": ("#D5E3F5", "#1D3B66"),
    "Пропозиція": ("#E7DEF6", "#4B2E83"),
    "Підтримано, оцінити": ("#FFF0BF", "#5A4300"),
    "Не вирішено": ("#FAD9B5", "#6A3300"),
    "Вже працює": ("#ECECEC", "#555555"),
    "Відхилено": ("#ECECEC", "#555555"),
    "Замінено": ("#ECECEC", "#555555"),
}
BACKLOG_WIDTHS = [46, 110, 340, 260, 132, 96, 116, 290, 130]
IMPL_WIDTHS = [46, 230, 132, 250, 280, 330, 210]
IMPL_HEADER_BG = "#2F5F5A"
SOURCES_WIDTHS = [92, 420, 250, 250, 90, 100]


def rgb(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2], 16) / 255, "green": int(h[2:4], 16) / 255, "blue": int(h[4:6], 16) / 255}


def fmt(bold=False, size=10, color=INK, bg=None, italic=False, valign="TOP", link=None):
    tf = {"fontFamily": FONT, "fontSize": size, "bold": bold, "italic": italic,
          "foregroundColorStyle": {"rgbColor": rgb(color)}}
    if link:
        tf["link"] = {"uri": link}
        tf["underline"] = True
    f = {"textFormat": tf, "verticalAlignment": valign, "wrapStrategy": "WRAP",
         "padding": {"top": 4, "bottom": 4, "left": 6, "right": 6}}
    if bg:
        f["backgroundColorStyle"] = {"rgbColor": rgb(bg)}
    return f


def cell(text="", runs=None, **kw):
    c = {"userEnteredValue": {"stringValue": text}, "userEnteredFormat": fmt(**kw)}
    if runs:
        c["textFormatRuns"] = runs
    return c


def as_text(v):
    """A list (several open points) becomes one bullet per line."""
    if isinstance(v, list):
        return v[0] if len(v) == 1 else "\n".join("• " + x for x in v)
    return v


def grid(sid, r0, r1, c0, c1):
    return {"sheetId": sid, "startRowIndex": r0, "endRowIndex": r1, "startColumnIndex": c0, "endColumnIndex": c1}


def band(n, text, bg, size=11):
    return [cell(text, bold=True, size=size, bg=bg, valign="MIDDLE")] + [cell(bg=bg) for _ in range(n - 1)]


def reset(sheet, ncols):
    """Requests that wipe a tab: merges, conditional formats, values, formats, row heights."""
    sid = sheet["properties"]["sheetId"]
    gp = sheet["properties"]["gridProperties"]
    rows, cols = gp.get("rowCount", 1000), max(gp.get("columnCount", 26), ncols)
    req = [{"unmergeCells": {"range": grid(sid, 0, rows, 0, cols)}}]
    req += [{"deleteConditionalFormatRule": {"sheetId": sid, "index": i}}
            for i in reversed(range(len(sheet.get("conditionalFormats", []))))]
    req.append({"repeatCell": {"range": grid(sid, 0, rows, 0, cols), "cell": {}, "fields": "*"}})
    req.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": 0, "endIndex": rows},
                                              "properties": {"pixelSize": 21}, "fields": "pixelSize"}})
    return req


def size_and_widths(sid, nrows, widths, frozen):
    req = [{"updateSheetProperties": {
        "properties": {"sheetId": sid, "gridProperties": {"rowCount": nrows, "columnCount": len(widths),
                                                           "frozenRowCount": frozen, "hideGridlines": True}},
        "fields": "gridProperties(rowCount,columnCount,frozenRowCount,hideGridlines)"}}]
    for i, w in enumerate(widths):
        req.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "COLUMNS", "startIndex": i, "endIndex": i + 1},
                                                  "properties": {"pixelSize": w}, "fields": "pixelSize"}})
    return req


def row_height(sid, r, px):
    return {"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": r, "endIndex": r + 1},
                                          "properties": {"pixelSize": px}, "fields": "pixelSize"}}


def backlog_requests(sheet):
    sid = sheet["properties"]["sheetId"]
    n = len(D.HEADERS)
    rows, merged, fixed = [], [], {}
    rows.append([cell(D.TITLE, bold=True, size=15, valign="MIDDLE")] + [cell() for _ in range(n - 1)])
    merged.append(0); fixed[0] = 36
    rows.append([cell(D.SUBTITLE, size=9, color=MUTED)] + [cell() for _ in range(n - 1)])
    merged.append(1); fixed[1] = 88
    rows.append([cell(h, bold=True, color="#FFFFFF", bg=HEADER_BG, valign="MIDDLE") for h in D.HEADERS])
    fixed[2] = 28
    item_rows = []
    for key, title, definition in D.SECTIONS:
        items = [r for r in D.ROWS if r["sec"] == key]
        merged.append(len(rows)); fixed[len(rows)] = 28
        label = f"{title} — {len(items)}"
        band_row = band(n, f"{label}   ·   {definition}", SECTION_BG[key])
        band_row[0]["textFormatRuns"] = [{"startIndex": 0, "format": {"bold": True}},
                                         {"startIndex": len(label), "format": {"bold": False, "italic": True}}]
        rows.append(band_row)
        for r in items:
            item_rows.append(len(rows))
            what = r["name"] + "\n" + r["todo"]
            runs = [{"startIndex": 0, "format": {"bold": True}},
                    {"startIndex": len(r["name"]) + 1, "format": {"bold": False}}]
            rows.append([
                cell(r["id"], bold=True), cell(r["block"]), cell(what, runs=runs), cell(r["why"]),
                cell(r["status"]), cell(r["discussed"]), cell(r["owner"]), cell(as_text(r["open"])),
                cell(r["source"], color=MUTED),
            ])
    nrows = len(rows)
    req = size_and_widths(sid, nrows + 20, BACKLOG_WIDTHS, frozen=3)
    req.append({"updateCells": {"start": {"sheetId": sid, "rowIndex": 0, "columnIndex": 0},
                                "rows": [{"values": r} for r in rows],
                                "fields": "userEnteredValue,userEnteredFormat,textFormatRuns"}})
    req += [{"mergeCells": {"range": grid(sid, r, r + 1, 0, n), "mergeType": "MERGE_ALL"}} for r in merged]
    status_col, disc_col = D.HEADERS.index("Статус"), D.HEADERS.index("Обговорено")
    for r in item_rows:  # dropdown on every item row's status
        req.append({"setDataValidation": {"range": grid(sid, r, r + 1, status_col, status_col + 1), "rule": {
            "condition": {"type": "ONE_OF_LIST", "values": [{"userEnteredValue": s} for s in D.STATUSES]},
            "strict": True, "showCustomUi": True}}})
    body = grid(sid, 3, nrows + 20, status_col, status_col + 1)
    for i, (value, (bg, fg)) in enumerate(STATUS_STYLE.items()):
        req.append({"addConditionalFormatRule": {"index": i, "rule": {"ranges": [body], "booleanRule": {
            "condition": {"type": "TEXT_EQ", "values": [{"userEnteredValue": value}]},
            "format": {"backgroundColorStyle": {"rgbColor": rgb(bg)},
                       "textFormat": {"bold": True, "foregroundColorStyle": {"rgbColor": rgb(fg)}}}}}}})
    req.append({"addConditionalFormatRule": {"index": len(STATUS_STYLE), "rule": {
        "ranges": [grid(sid, 3, nrows + 20, disc_col, disc_col + 1)], "booleanRule": {
            "condition": {"type": "TEXT_EQ", "values": [{"userEnteredValue": "ні"}]},
            "format": {"textFormat": {"italic": True, "foregroundColorStyle": {"rgbColor": rgb(MUTED)}}}}}}})
    line = {"style": "SOLID", "width": 1, "colorStyle": {"rgbColor": rgb(RULE)}}
    req.append({"updateBorders": {"range": grid(sid, 2, nrows, 0, n), "top": line, "bottom": line, "innerHorizontal": line}})
    req.append({"autoResizeDimensions": {"dimensions": {"sheetId": sid, "dimension": "ROWS", "startIndex": 3, "endIndex": nrows}}})
    req += [row_height(sid, r, px) for r, px in fixed.items()]
    return req


def impl_requests(sheet):
    """«Реалізація»: Alex's four implementation columns per backlog row; blank = no data."""
    sid = sheet["properties"]["sheetId"]
    heads = ["№", "Задача", "Статус"] + D.IMPL_HEADERS
    n = len(heads)
    rows, merged, fixed, item_rows = [], [], {}, []
    merged.append(0); fixed[0] = 36
    rows.append([cell("Квоти 2.0 — реалізація", bold=True, size=15, valign="MIDDLE")] + [cell() for _ in range(n - 1)])
    merged.append(1); fixed[1] = 40
    rows.append([cell("Колонки — як у вкладці «Quotes 2.0» Олексія. «Без змін» — там стоїть «Х»; порожньо — даних ще немає. "
                      "Рядки «До обговорення» без даних і закриті тут не показані.", size=9, color=MUTED)] + [cell() for _ in range(n - 1)])
    rows.append([cell(h, bold=True, color="#FFFFFF", bg=(HEADER_BG if i < 3 else IMPL_HEADER_BG), valign="MIDDLE")
                 for i, h in enumerate(heads)])
    fixed[2] = 28
    for key, title, _definition in D.SECTIONS:
        items = [r for r in D.ROWS if r["sec"] == key
                 and (key in ("E", "T") or any(r["impl"][k] for k in D.IMPL_KEYS))]
        if not items:
            continue
        merged.append(len(rows)); fixed[len(rows)] = 28
        rows.append(band(n, title, SECTION_BG[key]))
        for r in items:
            item_rows.append(len(rows))
            rows.append([cell(r["id"], bold=True), cell(r["name"], bold=True), cell(r["status"])]
                        + [cell(r["impl"][k]) for k in D.IMPL_KEYS])
    nrows = len(rows)
    req = size_and_widths(sid, nrows + 10, IMPL_WIDTHS, frozen=3)
    req.append({"updateCells": {"start": {"sheetId": sid, "rowIndex": 0, "columnIndex": 0},
                                "rows": [{"values": r} for r in rows],
                                "fields": "userEnteredValue,userEnteredFormat,textFormatRuns"}})
    req += [{"mergeCells": {"range": grid(sid, r, r + 1, 0, n), "mergeType": "MERGE_ALL"}} for r in merged]
    body = grid(sid, 3, nrows + 10, 2, 3)
    for i, (value, (bg, fg)) in enumerate(STATUS_STYLE.items()):
        req.append({"addConditionalFormatRule": {"index": i, "rule": {"ranges": [body], "booleanRule": {
            "condition": {"type": "TEXT_EQ", "values": [{"userEnteredValue": value}]},
            "format": {"backgroundColorStyle": {"rgbColor": rgb(bg)},
                       "textFormat": {"bold": True, "foregroundColorStyle": {"rgbColor": rgb(fg)}}}}}}})
    req.append({"addConditionalFormatRule": {"index": len(STATUS_STYLE), "rule": {
        "ranges": [grid(sid, 3, nrows + 10, 3, n)], "booleanRule": {
            "condition": {"type": "TEXT_STARTS_WITH", "values": [{"userEnteredValue": "Без змін"}]},
            "format": {"textFormat": {"italic": True, "foregroundColorStyle": {"rgbColor": rgb(MUTED)}}}}}}})
    req.append({"addConditionalFormatRule": {"index": len(STATUS_STYLE) + 1, "rule": {
        "ranges": [grid(sid, 3, nrows + 10, 3, n)], "booleanRule": {
            "condition": {"type": "TEXT_STARTS_WITH", "values": [{"userEnteredValue": "Окремої ціни"}]},
            "format": {"textFormat": {"italic": True, "foregroundColorStyle": {"rgbColor": rgb(MUTED)}}}}}}})
    line = {"style": "SOLID", "width": 1, "colorStyle": {"rgbColor": rgb(RULE)}}
    req.append({"updateBorders": {"range": grid(sid, 2, nrows, 0, n), "top": line, "bottom": line, "innerHorizontal": line}})
    req.append({"autoResizeDimensions": {"dimensions": {"sheetId": sid, "dimension": "ROWS", "startIndex": 3, "endIndex": nrows}}})
    req += [row_height(sid, r, px) for r, px in fixed.items()]
    return req


def sources_requests(sheet):
    sid = sheet["properties"]["sheetId"]
    n = len(SOURCES_WIDTHS)
    rows, merged, fixed = [], [], {}
    merged.append(0); fixed[0] = 30
    rows.append([cell("Дзвінки й документ", bold=True, size=12, valign="MIDDLE")] + [cell() for _ in range(n - 1)])
    rows.append([cell(h, bold=True, color="#FFFFFF", bg=HEADER_BG, valign="MIDDLE") for h in D.CALLS_HEADERS])
    for c in D.CALLS:
        rec = cell(c["rec"][0], color=LINK, link=c["rec"][1]) if c["rec"] else cell("—")
        tr = cell(c["tr"][0], color=LINK, link=c["tr"][1]) if c["tr"] else cell("—")
        rows.append([cell(c["date"]), cell(c["title"]), cell(c["people"]), cell(c["covered"]), rec, tr])
    calls_end = len(rows)
    rows.append([cell() for _ in range(n)])
    merged.append(len(rows)); fixed[len(rows)] = 30
    rows.append([cell("Вимоги документа → рядки беклогу", bold=True, size=12, valign="MIDDLE")] + [cell() for _ in range(n - 1)])
    map_start = len(rows)
    rows.append([cell(h, bold=True, color="#FFFFFF", bg=HEADER_BG, valign="MIDDLE") for h in D.MAP_HEADERS] + [cell(), cell()])
    for doc_id, req_name, st, ids in D.DOC_MAP:
        rows.append([cell(doc_id, bold=True), cell(req_name), cell(st), cell(ids), cell(), cell()])
    map_end = len(rows)
    rows.append([cell() for _ in range(n)])
    merged.append(len(rows)); fixed[len(rows)] = 30
    rows.append([cell("Вкладка «Quotes 2.0» Олексія → рядки беклогу", bold=True, size=12, valign="MIDDLE")]
                + [cell() for _ in range(n - 1)])
    tab_start = len(rows)
    rows.append([cell(h, bold=True, color="#FFFFFF", bg=HEADER_BG, valign="MIDDLE") for h in D.TAB_MAP_HEADERS]
                + [cell() for _ in range(n - 2)])
    for case, ids in D.TAB_MAP:
        rows.append([cell(case), cell(ids)] + [cell() for _ in range(n - 2)])
    nrows = len(rows)
    req = size_and_widths(sid, nrows + 5, SOURCES_WIDTHS, frozen=0)
    req.append({"updateCells": {"start": {"sheetId": sid, "rowIndex": 0, "columnIndex": 0},
                                "rows": [{"values": r} for r in rows],
                                "fields": "userEnteredValue,userEnteredFormat,textFormatRuns"}})
    req += [{"mergeCells": {"range": grid(sid, r, r + 1, 0, n), "mergeType": "MERGE_ALL"}} for r in merged]
    line = {"style": "SOLID", "width": 1, "colorStyle": {"rgbColor": rgb(RULE)}}
    req.append({"updateBorders": {"range": grid(sid, 1, calls_end, 0, n), "top": line, "bottom": line, "innerHorizontal": line}})
    req.append({"updateBorders": {"range": grid(sid, map_start, map_end, 0, 4), "top": line, "bottom": line, "innerHorizontal": line}})
    req.append({"updateBorders": {"range": grid(sid, tab_start, nrows, 0, 2), "top": line, "bottom": line, "innerHorizontal": line}})
    req.append({"autoResizeDimensions": {"dimensions": {"sheetId": sid, "dimension": "ROWS", "startIndex": 1, "endIndex": nrows}}})
    req += [row_height(sid, r, px) for r, px in fixed.items()]
    return req


def main():
    dry = "--dry-run" in sys.argv
    svc = gsheets.service().spreadsheets()
    fields = "sheets(properties(sheetId,title,index,gridProperties),conditionalFormats)"
    meta = svc.get(spreadsheetId=D.SHEET_ID, fields=fields).execute()
    titles = [s["properties"]["title"] for s in meta["sheets"]]
    setup = []
    if BACKLOG not in titles:
        setup.append({"updateSheetProperties": {"properties": {"sheetId": meta["sheets"][0]["properties"]["sheetId"], "title": BACKLOG},
                                                "fields": "title"}})
    if IMPL not in titles:
        setup.append({"addSheet": {"properties": {"title": IMPL, "index": 1}}})
    if SOURCES not in titles:
        setup.append({"addSheet": {"properties": {"title": SOURCES}}})
    if setup and not dry:
        svc.batchUpdate(spreadsheetId=D.SHEET_ID, body={"requests": setup}).execute()
        meta = svc.get(spreadsheetId=D.SHEET_ID, fields=fields).execute()
    by_title = {s["properties"]["title"]: s for s in meta["sheets"]}
    if dry and any(t not in by_title for t in (BACKLOG, IMPL, SOURCES)):
        print(json.dumps({"dry_run": True, "setup": setup}, ensure_ascii=False))
        return
    for title, build, ncols in ((BACKLOG, backlog_requests, len(D.HEADERS)), (IMPL, impl_requests, len(IMPL_WIDTHS)),
                               (SOURCES, sources_requests, len(SOURCES_WIDTHS))):
        sheet = by_title[title]
        reqs = reset(sheet, ncols) + build(sheet)
        if dry:
            print(title, len(reqs), "requests")
            continue
        svc.batchUpdate(spreadsheetId=D.SHEET_ID, body={"requests": reqs}).execute()
        print(f"{title}: {len(reqs)} requests applied")
    counts = {k: sum(1 for r in D.ROWS if r["sec"] == k) for k, _t, _d in D.SECTIONS}
    print(json.dumps({"rows": counts, "url": f"https://docs.google.com/spreadsheets/d/{D.SHEET_ID}/edit"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
