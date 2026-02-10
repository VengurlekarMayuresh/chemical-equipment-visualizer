from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, 
    QRadioButton, QButtonGroup, QFrame, QGridLayout, QScrollArea
)
from PyQt5.QtCore import Qt
from ui.styles import COLORS
from charts.charts import MetricBarChart, MetricScatterChart
from services.analysis_utils import analyze_dynamic_comparison


class StatBadge(QFrame):
    """Small stat display card (Min/Avg/Max)"""
    def __init__(self, label, value, color):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: #F8FAFC;
                border: 1px solid #E2E8F0;
                border-radius: 12px;
                padding: 12px;
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(4)
        
        lbl = QLabel(label)
        lbl.setStyleSheet("""
            color: #94A3B8; 
            font-size: 10px; 
            font-weight: 700;
            text-transform: uppercase;
            background: transparent;
            border: none;
        """)
        layout.addWidget(lbl)
        
        val = QLabel(f"{value:.2f}" if isinstance(value, float) else str(value))
        val.setStyleSheet(f"""
            color: {color};
            font-size: 18px;
            font-weight: 700;
            background: transparent;
            border: none;
        """)
        layout.addWidget(val)


class RangeBar(QWidget):
    """Distribution range bar"""
    def __init__(self, label, count, percentage):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        
        # Label row
        label_row = QHBoxLayout()
        label_row.setContentsMargins(0, 0, 0, 0)
        
        range_label = QLabel(label)
        range_label.setStyleSheet("color: #475569; font-size: 12px; font-weight: 500; background: transparent; border: none;")
        label_row.addWidget(range_label)
        
        label_row.addStretch()
        
        count_label = QLabel(f"{count} units")
        count_label.setStyleSheet("color: #475569; font-size: 12px; font-weight: 500; background: transparent; border: none;")
        label_row.addWidget(count_label)
        
        layout.addLayout(label_row)
        
        # Progress bar
        bar_container = QFrame()
        bar_container.setFixedHeight(6)
        bar_container.setStyleSheet("background-color: #E2E8F0; border-radius: 3px; border: none;")
        
        bar_fill = QFrame(bar_container)
        bar_fill.setStyleSheet("background-color: #818CF8; border-radius: 3px; border: none;")
        bar_fill.setFixedHeight(6)
        bar_fill.setFixedWidth(int(bar_container.width() * percentage / 100))
        bar_fill.setGeometry(0, 0, int(200 * percentage / 100), 6)
        
        layout.addWidget(bar_container)


class DynamicAnalysisWidget(QFrame):
    """
    Full dynamic analysis widget replicating DynamicComparisonChart.jsx
    """
    def __init__(self, equipment_data):
        super().__init__()
        
        self.equipment_data = equipment_data  # List of all equipment dicts
        self.types = list(set(e.get('type', 'Unknown') for e in equipment_data))
        
        self.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 12px;
                border: 1px solid #E5E7EB;
            }}
        """)
        
        # Add shadow
        from PyQt5.QtWidgets import QGraphicsDropShadowEffect
        from PyQt5.QtGui import QColor
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 20))
        self.setGraphicsEffect(shadow)
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(24)
        
        # Title
        title = QLabel("Dynamic Equipment Comparison")
        title.setStyleSheet(f"color: {COLORS['primary']}; font-size: 18px; font-weight: 600; border: none; background: transparent;")
        main_layout.addWidget(title)
        
        # Controls Row
        controls = QHBoxLayout()
        controls.setSpacing(16)
        
        # Type Selector
        self.type_combo = QComboBox()
        self.type_combo.addItems(self.types)
        self.type_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #D1D5DB;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 14px;
                background: white;
                min-width: 150px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox:hover {
                border-color: #9CA3AF;
            }
        """)
        self.type_combo.currentTextChanged.connect(self.update_charts)
        controls.addWidget(QLabel("Type:"))
        controls.addWidget(self.type_combo)
        
        controls.addSpacing(20)
        
        # Metric Selector (Radio Buttons)
        self.metric_group = QButtonGroup()
        metrics = ['flowrate', 'pressure', 'temperature']
        
        for i, metric in enumerate(metrics):
            radio = QRadioButton(metric.upper())
            radio.setStyleSheet("""
                QRadioButton {
                    font-size: 14px;
                    spacing: 8px;
                }
                QRadioButton::indicator {
                    width: 16px;
                    height: 16px;
                }
            """)
            radio.setProperty('metric', metric)
            self.metric_group.addButton(radio, i)
            controls.addWidget(radio)
            if i == 0:
                radio.setChecked(True)
        
        self.metric_group.buttonClicked.connect(self.update_charts)
        
        controls.addStretch()
        main_layout.addLayout(controls)
        
        # Charts Container (will be populated dynamically)
        self.charts_container = QWidget()
        self.charts_layout = QVBoxLayout(self.charts_container)
        self.charts_layout.setContentsMargins(0, 0, 0, 0)
        self.charts_layout.setSpacing(16)
        main_layout.addWidget(self.charts_container)
        
        # Analysis Container
        self.analysis_container = QFrame()
        self.analysis_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #E2E8F0;
                border-radius: 16px;
            }
        """)
        self.analysis_layout = QVBoxLayout(self.analysis_container)
        self.analysis_layout.setContentsMargins(20, 20, 20, 20)
        self.analysis_layout.setSpacing(20)
        main_layout.addWidget(self.analysis_container)
        
        # Initial load
        self.update_charts()
    
    def get_selected_metric(self):
        """Get currently selected metric from radio buttons"""
        checked = self.metric_group.checkedButton()
        if checked:
            return checked.property('metric')
        return 'flowrate'
    
    def get_filtered_equipment(self):
        """Get equipment filtered by selected type"""
        selected_type = self.type_combo.currentText()
        return [e for e in self.equipment_data if e.get('type') == selected_type]
    
    def update_charts(self):
        """Update all visualizations based on current selections"""
        # Clear existing charts
        while self.charts_layout.count():
            item = self.charts_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Get current selections
        filtered = self.get_filtered_equipment()
        metric = self.get_selected_metric()
        
        if not filtered:
            return
        
        # 1. Bar Chart
        bar_chart = MetricBarChart(filtered, metric)
        self.charts_layout.addWidget(bar_chart)
        
        # 2. Scatter Plot
        scatter_title = f"{self.type_combo.currentText()} – {metric.upper()} Scatter"
        scatter_chart = MetricScatterChart(filtered, metric, scatter_title)
        self.charts_layout.addWidget(scatter_chart)
        
        # 3. Update Analysis
        self.update_analysis(filtered, metric)
    
    def update_analysis(self, equipment_list, metric):
        """Update analysis summary section"""
        # Clear existing
        while self.analysis_layout.count():
            item = self.analysis_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        
        # Run analysis
        analysis = analyze_dynamic_comparison(equipment_list, metric, self.type_combo.currentText())
        
        if not analysis:
            return
        
        # Header
        header = QFrame()
        header.setStyleSheet("background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 12px;")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(12, 12, 12, 12)
        
        header_title = QLabel("Analysis Summary")
        header_title.setStyleSheet("color: #1E293B; font-size: 13px; font-weight: 700; background: transparent; border: none;")
        header_layout.addWidget(header_title)
        
        header_subtitle = QLabel(f"{analysis['count']} {analysis['type']}s analysed • {analysis['metric'].upper()}")
        header_subtitle.setStyleSheet("color: #64748B; font-size: 11px; font-weight: 500; background: transparent; border: none;")
        header_layout.addWidget(header_subtitle)
        
        self.analysis_layout.addWidget(header)
        
        # Stats Grid
        stats_grid = QHBoxLayout()
        stats_grid.setSpacing(12)
        
        stats_grid.addWidget(StatBadge("MIN", analysis['stats']['min'], "#3B82F6"))
        stats_grid.addWidget(StatBadge("AVG", analysis['stats']['avg'], "#6366F1"))
        stats_grid.addWidget(StatBadge("MAX", analysis['stats']['max'], "#EF4444"))
        
        self.analysis_layout.addLayout(stats_grid)
        
        # Range Distribution
        range_title = QLabel("Range Distribution")
        range_title.setStyleSheet("color: #334155; font-size: 12px; font-weight: 700; background: transparent; border: none;")
        self.analysis_layout.addWidget(range_title)
        
        for r in analysis['ranges']:
            percentage = (r['count'] / analysis['count']) * 100 if analysis['count'] > 0 else 0
            self.analysis_layout.addWidget(RangeBar(r['label'], r['count'], percentage))
        
        # Outliers
        outlier_section = QFrame()
        outlier_section.setStyleSheet("border-top: 1px solid #E2E8F0; padding-top: 16px; background: transparent;")
        outlier_layout = QVBoxLayout(outlier_section)
        outlier_layout.setContentsMargins(0, 16, 0, 0)
        outlier_layout.setSpacing(12)
        
        outlier_header = QHBoxLayout()
        outlier_label = QLabel("Outlier Detection")
        outlier_label.setStyleSheet("color: #334155; font-size: 12px; font-weight: 700; background: transparent; border: none;")
        outlier_header.addWidget(outlier_label)
        
        outlier_header.addStretch()
        
        threshold_label = QLabel(f"IQR: {analysis['thresholds']['lower']:.1f} - {analysis['thresholds']['upper']:.1f}")
        threshold_label.setStyleSheet("color: #64748B; font-size: 10px; font-family: monospace; background: #F1F5F9; padding: 4px 8px; border-radius: 4px; border: none;")
        outlier_header.addWidget(threshold_label)
        
        outlier_layout.addLayout(outlier_header)
        
        if not analysis['outliers']:
            no_outliers = QFrame()
            no_outliers.setStyleSheet("""
                background-color: #ECFDF5;
                border: 1px solid #A7F3D0;
                border-radius: 8px;
                padding: 12px;
            """)
            no_outliers_layout = QHBoxLayout(no_outliers)
            no_outliers_layout.setContentsMargins(12, 12, 12, 12)
            
            check_label = QLabel("✓")
            check_label.setStyleSheet("color: #059669; font-size: 14px; font-weight: 700; background: transparent; border: none;")
            no_outliers_layout.addWidget(check_label)
            
            msg = QLabel("All equipment operating within expected parameters.")
            msg.setStyleSheet("color: #059669; font-size: 12px; background: transparent; border: none;")
            no_outliers_layout.addWidget(msg)
            
            outlier_layout.addWidget(no_outliers)
        else:
            for outlier in analysis['outliers']:
                outlier_item = QFrame()
                outlier_item.setStyleSheet("""
                    background-color: #FEF2F2;
                    border: 1px solid #FECACA;
                    border-radius: 8px;
                    padding: 10px;
                """)
                outlier_item_layout = QHBoxLayout(outlier_item)
                outlier_item_layout.setContentsMargins(10, 10, 10, 10)
                
                name = QLabel(outlier.get('name', 'Unknown'))
                name.setStyleSheet("color: #991B1B; font-size: 12px; font-weight: 600; background: transparent; border: none;")
                outlier_item_layout.addWidget(name)
                
                outlier_item_layout.addStretch()
                
                value = QLabel(f"{outlier.get(metric, 0)}")
                value.setStyleSheet("color: #DC2626; font-size: 12px; font-weight: 700; font-family: monospace; background: white; padding: 4px 8px; border-radius: 4px; border: none;")
                outlier_item_layout.addWidget(value)
                
                outlier_layout.addWidget(outlier_item)
        
        self.analysis_layout.addWidget(outlier_section)
