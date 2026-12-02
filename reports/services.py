import io
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def export_trips_excel(queryset, report_title="TAQIII MOVERS - Operations Report") -> io.BytesIO:
    wb = Workbook()
    ws = wb.active
    ws.title = "Operations Report"

    ws.merge_cells('A1:H1')
    ws['A1'] = report_title.upper()
    ws['A1'].font = Font(name='Calibri', size=14, bold=True, color='FFFFFF')
    ws['A1'].fill = PatternFill(start_color='101B35', end_color='101B35', fill_type='solid')
    ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 30

    headers = ['Trip ID', 'Route', 'Bus Reg #', 'Company', 'Driver', 'Departure', 'Est. Arrival', 'Status']
    ws.append(headers)

    gold_fill = PatternFill(start_color='D4AF37', end_color='D4AF37', fill_type='solid')
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=2, column=col_idx)
        cell.font = Font(bold=True, color='101B35')
        cell.fill = gold_fill

    for trip in queryset:
        ws.append([
            trip.trip_code,
            trip.route.name,
            trip.bus.registration_number,
            trip.bus.company.name,
            trip.driver.full_name,
            trip.departure_datetime.strftime('%Y-%m-%d %H:%M'),
            trip.estimated_arrival_datetime.strftime('%Y-%m-%d %H:%M'),
            trip.get_status_display(),
        ])

    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = 20

    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    return buffer


def export_trips_pdf(queryset, report_title="TAQIII MOVERS - Official Operations Report") -> io.BytesIO:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4), topMargin=24, bottomMargin=24)
    styles = getSampleStyleSheet()
    elements = []

    title_style = styles['Title']
    title_style.textColor = colors.HexColor('#101B35')
    elements.append(Paragraph(report_title, title_style))
    elements.append(Spacer(1, 12))

    data = [['Trip ID', 'Route', 'Bus Reg #', 'Driver', 'Departure', 'Est. Arrival', 'Status']]
    for t in queryset:
        data.append([
            t.trip_code,
            t.route.name,
            t.bus.registration_number,
            t.driver.full_name,
            t.departure_datetime.strftime('%d %b %Y %H:%M'),
            t.estimated_arrival_datetime.strftime('%d %b %Y %H:%M'),
            t.get_status_display(),
        ])

    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#101B35')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#D4AF37')),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F4F6FA')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(table)
    doc.build(elements)
    buffer.seek(0)
    return buffer
