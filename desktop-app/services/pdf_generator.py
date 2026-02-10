"""
PDF Report Generator for Equipment Analysis
Converts analysis data into a structured PDF report
(Unified version for Desktop and Web - Using LongTable for performance)
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, LongTable
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from io import BytesIO
import os

class PDFReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._add_custom_styles()
    
    def _add_custom_styles(self):
        """Add custom paragraph styles"""
        # Check if styles already exist before adding
        if 'ReportTitle' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='ReportTitle',
                parent=self.styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1e40af'),
                spaceAfter=12,
                alignment=TA_CENTER
            ))
        
        if 'TypeHeading' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='TypeHeading',
                parent=self.styles['Heading2'],
                fontSize=16,
                textColor=colors.HexColor('#1e40af'),
                spaceAfter=12
            ))
        
        if 'MetricHeading' not in self.styles:
            self.styles.add(ParagraphStyle(
                name='MetricHeading',
                parent=self.styles['Heading3'],
                fontSize=12,
                textColor=colors.black,
                spaceAfter=6,
                backColor=colors.HexColor('#f3f4f6')
            ))
    
    def generate_pdf(self, report_data, output_path=None):
        """
        Generate PDF from analysis report data
        
        Args:
            report_data: List of dicts with structure:
                [{
                    'type': 'Equipment Type',
                    'analyses': [
                        {
                            'metric': 'flowrate',
                            'stats': {'min': X, 'max': Y, 'avg': Z},
                            'ranges': [{'label': '...', 'count': N}, ...],
                            'outliers': [...],
                            'thresholds': {'lower': X, 'upper': Y},
                            'count': N
                        },
                        ...
                    ]
                }, ...]
            output_path: Optional file path to save PDF
        
        Returns:
            BytesIO object containing PDF or file path
        """
        
        if output_path:
            doc = SimpleDocTemplate(output_path, pagesize=letter)
        else:
            buffer = BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=letter)
        
        story = []
        
        # Title Page
        story.append(Spacer(1, 0.5 * inch))
        title = Paragraph("Performance Analysis Report", self.styles['ReportTitle'])
        story.append(title)
        story.append(Spacer(1, 0.3 * inch))
        
        date_text = Paragraph(f"Generated: {self._get_timestamp()}", self.styles['Normal'])
        story.append(date_text)
        story.append(PageBreak())
        
        # Process each equipment type
        for report_item in report_data:
            equipment_type = report_item.get('type', 'Unknown')
            analyses = report_item.get('analyses', [])
            
            # Equipment Type Header
            story.append(Paragraph(
                f"Equipment Type: <b>{equipment_type}</b>",
                self.styles['TypeHeading']
            ))
            story.append(Spacer(1, 0.2 * inch))
            
            # Process each metric
            for analysis in analyses:
                if not analysis:
                    continue
                
                metric = analysis.get('metric', 'unknown')
                stats = analysis.get('stats', {})
                ranges = analysis.get('ranges', [])
                outliers = analysis.get('outliers', [])
                thresholds = analysis.get('thresholds', {})
                count = analysis.get('count', 0)
                
                # Metric Title
                story.append(Paragraph(
                    f"Metric: {metric.replace('_', ' ').upper()}",
                    self.styles['MetricHeading']
                ))
                story.append(Spacer(1, 0.1 * inch))
                
                # Stats Table - PROFESSIONAL STYLING
                stats_data = [
                    ['Minimum', 'Average', 'Maximum', 'Total Count'],
                    [
                        f"{stats.get('min', 0):.2f}",
                        f"{stats.get('avg', 0)}",
                        f"{stats.get('max', 0):.2f}",
                        str(count)
                    ]
                ]
                
                # Use LongTable for better performance
                stats_table = LongTable(stats_data, colWidths=[1.5*inch, 1.5*inch, 1.5*inch, 1.5*inch])
                stats_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e5e7eb')), # Light Gray Header
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('TOPPADDING', (0, 0), (-1, 0), 12),
                    
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey), # Thinner inner grid
                    ('BOX', (0, 0), (-1, -1), 1, colors.black),   # Thicker outer border
                    
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')]) # Formatting
                ]))
                story.append(stats_table)
                story.append(Spacer(1, 0.2 * inch))
                
                # Range Distribution Table
                if ranges:
                    range_data = [['Range Distribution', 'Count']]
                    for r in ranges:
                        range_data.append([r.get('label', ''), str(r.get('count', 0))])
                    
                    range_table = LongTable(range_data, colWidths=[4*inch, 1.5*inch])
                    range_table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#dbeafe')), # Light Blue Header
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
                        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
                        ('ALIGN', (1, 0), (1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('TOPPADDING', (0, 0), (-1, 0), 12),
                        
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#1e3a8a')),
                        
                        ('FONTSIZE', (0, 1), (-1, -1), 10),
                        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#eff6ff')]) # Alternating Blue
                    ]))
                    story.append(range_table)
                    story.append(Spacer(1, 0.2 * inch))
                
                # Outliers Section
                outlier_text = f"<b>Outliers</b> (Threshold: {thresholds.get('lower', 0):.2f} – {thresholds.get('upper', 0):.2f})"
                story.append(Paragraph(outlier_text, self.styles['Normal']))
                story.append(Spacer(1, 0.1 * inch))

                total_outliers = len(outliers) if outliers else 0

                if total_outliers > 0:
                    outlier_data = [['Equipment Name', 'Recorded Value']]
                    for outlier in outliers:
                        try:
                            value = float(outlier.get(metric, 0))
                        except Exception:
                            value = outlier.get(metric, 0)
                            
                        name = outlier.get('name', 'Unknown')
                        outlier_data.append([name, f"{value:.2f}"])

                    # Split large outlier tables across pages if necessary
                    outlier_table = LongTable(outlier_data, colWidths=[4*inch, 1.5*inch], repeatRows=1)
                    outlier_table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#fee2e2')), # Light Red Header
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#991b1b')),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('ALIGN', (1, 0), (1, -1), 'RIGHT'), # Value right aligned
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('TOPPADDING', (0, 0), (-1, 0), 12),
                        
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#991b1b')),
                        
                        ('FONTSIZE', (0, 1), (-1, -1), 10),
                        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fef2f2')]) # Alternating Red
                    ]))
                    story.append(outlier_table)
                else:
                    story.append(Paragraph("<i>No outliers detected</i>", self.styles['Normal']))
                
                story.append(Spacer(1, 0.4 * inch))
            
            story.append(PageBreak())
        
        # Build PDF
        doc.build(story)
        
        if output_path:
            return output_path
        else:
            buffer.seek(0)
            return buffer
    
    def _get_timestamp(self):
        """Get current timestamp as string"""
        from datetime import datetime
        return datetime.now().strftime("%B %d, %Y at %H:%M")


def generate_pdf_from_analysis(analysis_data):
    """
    Convenience function to generate PDF from analysis data
    
    Args:
        analysis_data: Analysis response from API
    
    Returns:
        BytesIO buffer with PDF content
    """
    generator = PDFReportGenerator()
    
    # Transform data from API response format to report format
    if 'equipment_ordered' not in analysis_data:
        return None
    
    equipment_ordered = analysis_data['equipment_ordered']
    
    # Group by type
    grouped = {}
    for item in equipment_ordered:
        item_type = item.get('type', 'Unknown')
        if item_type not in grouped:
            grouped[item_type] = []
        grouped[item_type].append(item)
    
    # Generate analyses for each type
    report_data = []
    metrics = ['flowrate', 'pressure', 'temperature']
    
    for equipment_type, equipment in grouped.items():
        analyses = []
        
        for metric in metrics:
            analysis = _analyze_dynamic_comparison(equipment, metric, equipment_type)
            if analysis:
                analyses.append(analysis)
        
        report_data.append({
            'type': equipment_type,
            'analyses': analyses
        })
    
    return generator.generate_pdf(report_data)


def _analyze_dynamic_comparison(equipment, metric, equipment_type):
    """
    Analyze equipment data for a specific metric
    (Python equivalent of web frontend's analyzeDynamicComparison)
    """
    if not equipment:
        return None
    
    values = [float(e.get(metric, 0)) for e in equipment if metric in e]
    
    if not values:
        return None
    
    min_val = min(values)
    max_val = max(values)
    avg_val = sum(values) / len(values)
    
    # Range bucketing
    bucket_count = 4
    range_size = (max_val - min_val) / bucket_count if max_val != min_val else 1
    
    ranges = []
    for i in range(bucket_count):
        start = min_val + i * range_size
        end = max_val if i == bucket_count - 1 else start + range_size
        
        # Count items in this range
        if i == bucket_count - 1:
            # Last bucket includes max
            count = sum(1 for e in equipment if start <= e.get(metric, 0) <= end)
        else:
            count = sum(1 for e in equipment if start <= e.get(metric, 0) < end)
        
        ranges.append({
            'label': f"{start:.1f} – {end:.1f}",
            'count': count
        })
    
    # Outlier detection (IQR method)
    import numpy as np
    sorted_values = sorted(values)
    q1 = np.percentile(sorted_values, 25)
    q3 = np.percentile(sorted_values, 75)
    iqr = q3 - q1
    
    lower_threshold = q1 - 1.5 * iqr
    upper_threshold = q3 + 1.5 * iqr
    
    outliers = [
        e for e in equipment
        if e.get(metric, 0) < lower_threshold or e.get(metric, 0) > upper_threshold
    ]
    
    return {
        'metric': metric,
        'stats': {
            'min': min_val,
            'max': max_val,
            'avg': f"{avg_val:.2f}"
        },
        'ranges': ranges,
        'outliers': outliers,
        'thresholds': {
            'lower': lower_threshold,
            'upper': upper_threshold
        },
        'count': len(equipment),
        'type': equipment_type
    }
