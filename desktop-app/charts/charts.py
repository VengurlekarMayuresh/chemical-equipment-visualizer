from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

# Set global font to Segoe UI to match Windows/Web feel
plt.rcParams['font.family'] = 'Segoe UI'
plt.rcParams['font.size'] = 10

class BarChart(FigureCanvas):
    def __init__(self, data, title):
        fig = Figure(figsize=(5, 4), facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)

        labels = list(data.keys())
        values = list(data.values())
        
        # Web Blue: #3B82F6
        bars = self.axes.bar(labels, values, color='#3B82F6', zorder=3, width=0.6)
        
        self.axes.set_title(title, color='#111827', fontsize=14, fontweight='bold', pad=20, loc='left')
        
        self.clean_axes(self.axes)
        
        # Adjust layout to match padding
        fig.tight_layout(pad=2)

    def clean_axes(self, ax):
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['bottom'].set_color('#E5E7EB')
        
        ax.tick_params(axis='x', colors='#6B7280', length=0, labelsize=11)
        ax.tick_params(axis='y', colors='#6B7280', length=0, labelsize=11)
        
        # Horizontal grid only, like Recharts default
        ax.grid(axis='y', color='#F3F4F6', linestyle='-', linewidth=1, zorder=0)

class TypeWiseAverageChart(FigureCanvas):
    def __init__(self, data):
        fig = Figure(figsize=(6, 4), facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        
        self.data = data  # Store for hover
        types = list(data.keys())
        metrics = ["flowrate", "pressure", "temperature"]
        # Web Colors: Flowrate (Blue), Pressure (Amber), Temperature (Red)
        colors = ["#3B82F6", "#F59E0B", "#EF4444"] 
        
        x = range(len(types))
        width = 0.2
        
        self.bar_containers = []
        for i, metric in enumerate(metrics):
            values = [data[t][metric]["avg"] for t in types]
            bars = self.axes.bar([pos + i*width for pos in x], values, width, label=metric.capitalize(), color=colors[i], zorder=3)
            self.bar_containers.append({'bars': bars, 'metric': metric, 'types': types})
            
        self.axes.set_xticks([pos + width for pos in x])
        self.axes.set_xticklabels(types)
        
        # Legend styling to match Recharts (top right, circles/rects)
        self.axes.legend(frameon=False, loc='upper right', fontsize=10, bbox_to_anchor=(1, 1.1))
        
        self.axes.set_title("Type-wise Average Metrics", color='#111827', fontsize=16, fontweight='bold', pad=20, loc='left')
        
        self.clean_axes(self.axes)
        fig.tight_layout(pad=2)
        
        # Add hover annotation
        self.annot = self.axes.annotate("", xy=(0,0), xytext=(10,10),
                                        textcoords="offset points",
                                        bbox=dict(boxstyle="round,pad=0.5", fc="#1F2937", alpha=0.9, ec="none"),
                                        color="white",
                                        fontsize=10,
                                        fontweight='500',
                                        visible=False,
                                        zorder=100)
        
        self.mpl_connect('motion_notify_event', self.on_hover)
    
    def on_hover(self, event):
        """Show tooltip on hover"""
        if event.inaxes == self.axes:
            for container in self.bar_containers:
                for i, bar in enumerate(container['bars']):
                    if bar.contains(event)[0]:
                        # Get type and metric info
                        eq_type = container['types'][i]
                        metric = container['metric']
                        value = self.data[eq_type][metric]["avg"]
                        count = self.data[eq_type][metric]["count"]
                        
                        # Show annotation
                        x, y = bar.get_x() + bar.get_width()/2, bar.get_height()
                        self.annot.xy = (x, y)
                        text = f"{eq_type}\n{metric.capitalize()}: {value:.2f}\n(n={count})"
                        self.annot.set_text(text)
                        self.annot.set_visible(True)
                        self.draw_idle()
                        return
        
        # Hide if not hovering
        if self.annot.get_visible():
            self.annot.set_visible(False)
            self.draw_idle()

    def clean_axes(self, ax):
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['bottom'].set_color('#E5E7EB')
        
        ax.tick_params(axis='x', colors='#6B7280', length=0, labelsize=11)
        ax.tick_params(axis='y', colors='#6B7280', length=0, labelsize=11)
        
        ax.grid(axis='y', color='#F3F4F6', linestyle='-', linewidth=1, zorder=0)

class DynamicComparisonChart(FigureCanvas):
    def __init__(self, equipment_data):
        fig = Figure(figsize=(6, 4), facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        
        flow = [e['flowrate'] for e in equipment_data]
        pressure = [e['pressure'] for e in equipment_data]
        types = [e['type'] for e in equipment_data]
        
        unique_types = list(set(types))
        
        # Web Palette
        palette = ["#3B82F6", "#F59E0B", "#EF4444", "#10B981", "#8B5CF6"] 
        type_colors = {t: palette[i % len(palette)] for i, t in enumerate(unique_types)}
        
        colors = [type_colors[t] for t in types]
        
        # Scatter with some transparency and white edge
        scatter = self.axes.scatter(flow, pressure, c=colors, alpha=0.8, edgecolors='white', linewidth=1.5, s=100, zorder=3)
        
        from matplotlib.lines import Line2D
        handles = [Line2D([0], [0], marker='o', color='w', markerfacecolor=c, label=t, markersize=10) 
                  for t, c in type_colors.items()]
        
        self.axes.legend(handles=handles, frameon=False, loc='upper right', fontsize=10, bbox_to_anchor=(1, 1.1))
        
        self.axes.set_xlabel("Flowrate", color='#4B5563', fontsize=12, labelpad=10)
        self.axes.set_ylabel("Pressure", color='#4B5563', fontsize=12, labelpad=10)
        self.axes.set_title("Equipment Performance Comparison", color='#111827', fontsize=16, fontweight='bold', pad=20, loc='left')
        
        self.clean_axes(self.axes)
        fig.tight_layout(pad=2)

    def clean_axes(self, ax):
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#E5E7EB')
        ax.spines['bottom'].set_color('#E5E7EB')
        
        ax.tick_params(axis='x', colors='#6B7280', labelsize=11)
        ax.tick_params(axis='y', colors='#6B7280', labelsize=11)
        
        ax.grid(True, color='#F3F4F6', linestyle='--', linewidth=1, zorder=0)


class MetricBarChart(FigureCanvas):
    """Bar chart for displaying specific metric across equipment"""
    def __init__(self, equipment_list, metric):
        fig = Figure(figsize=(6, 4), facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        
        # Equipment colors
        colors = ["#2563EB", "#16A34A", "#DC2626", "#7C3AED", "#0EA5E9", "#D97706"]
        
        self.names = [e.get('name', f"Unit {i}") for i, e in enumerate(equipment_list)]
        self.values = [e.get(metric, 0) for e in equipment_list]
        
        bar_colors = [colors[i % len(colors)] for i in range(len(self.names))]
        
        # Create bars with numeric x-axis instead of labels
        x_positions = list(range(len(self.names)))
        self.bars = self.axes.bar(x_positions, self.values, color=bar_colors, zorder=3, width=0.6)
        
        self.axes.set_title(metric.upper(), color='#111827', fontsize=14, fontweight='bold', pad=20, loc='left')
        
        # Hide x-axis labels completely
        self.axes.set_xticks([])
        self.axes.tick_params(axis='x', colors='#6B7280', length=0, labelsize=0)
        self.axes.tick_params(axis='y', colors='#6B7280', length=0, labelsize=11)
        
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)
        self.axes.spines['left'].set_visible(False)
        self.axes.spines['bottom'].set_color('#E5E7EB')
        
        self.axes.grid(axis='y', color='#F3F4F6', linestyle='-', linewidth=1, zorder=0)
        
        fig.tight_layout(pad=2)
        
        # Add hover functionality
        self.annot = self.axes.annotate("", xy=(0,0), xytext=(10,10),
                                        textcoords="offset points",
                                        bbox=dict(boxstyle="round,pad=0.5", fc="#1F2937", alpha=0.9, ec="none"),
                                        color="white",
                                        fontsize=10,
                                        fontweight='500',
                                        visible=False,
                                        zorder=100)
        
        # Connect hover event
        self.mpl_connect('motion_notify_event', self.on_hover)
    
    def on_hover(self, event):
        """Show tooltip on hover"""
        if event.inaxes == self.axes:
            for i, bar in enumerate(self.bars):
                if bar.contains(event)[0]:
                    # Show annotation
                    x, y = bar.get_x() + bar.get_width()/2, bar.get_height()
                    self.annot.xy = (x, y)
                    text = f"{self.names[i]}\n{self.values[i]:.2f}"
                    self.annot.set_text(text)
                    self.annot.set_visible(True)
                    self.draw_idle()
                    return
        
        # Hide annotation if not hovering over any bar
        if self.annot.get_visible():
            self.annot.set_visible(False)
            self.draw_idle()


class MetricScatterChart(FigureCanvas):
    """Scatter plot showing metric distribution with outlier detection"""
    def __init__(self, equipment_list, metric, title="Metric Scatter"):
        fig = Figure(figsize=(6, 3.5), facecolor='white')
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        
        if not equipment_list:
            return
        
        self.values = [e.get(metric, 0) for e in equipment_list]
        self.names = [e.get('name', f"Unit {i}") for i, e in enumerate(equipment_list)]
        
        # Calculate outliers using IQR
        import numpy as np
        sorted_vals = sorted(self.values)
        q1 = np.percentile(sorted_vals, 25)
        q3 = np.percentile(sorted_vals, 75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        
        # Separate normal and outlier points
        self.normal_indices = []
        self.normal_values = []
        self.outlier_indices = []
        self.outlier_values = []
        
        for i, val in enumerate(self.values):
            if val < lower or val > upper:
                self.outlier_indices.append(i)
                self.outlier_values.append(val)
            else:
                self.normal_indices.append(i)
                self.normal_values.append(val)
        
        # Plot normal points in blue
        self.normal_scatter = None
        if self.normal_values:
            self.normal_scatter = self.axes.scatter(self.normal_indices, self.normal_values, c='#3B82F6', s=60, alpha=0.8, 
                            edgecolors='white', linewidth=1.5, zorder=3, label='Normal')
        
        # Plot outliers in red
        self.outlier_scatter = None
        if self.outlier_values:
            self.outlier_scatter = self.axes.scatter(self.outlier_indices, self.outlier_values, c='#EF4444', s=80, alpha=0.8, 
                            edgecolors='white', linewidth=1.5, zorder=3, label='Outliers')
        
        self.axes.set_xlabel("Equipment Index", color='#4B5563', fontsize=11, labelpad=10)
        self.axes.set_ylabel(metric.upper(), color='#4B5563', fontsize=11, labelpad=10)
        self.axes.set_title(title, color='#111827', fontsize=13, fontweight='bold', pad=15, loc='left')
        
        if self.normal_values or self.outlier_values:
            self.axes.legend(frameon=False, loc='upper right', fontsize=9)
        
        self.axes.spines['top'].set_visible(False)
        self.axes.spines['right'].set_visible(False)
        self.axes.spines['left'].set_color('#E5E7EB')
        self.axes.spines['bottom'].set_color('#E5E7EB')
        
        self.axes.tick_params(axis='x', colors='#6B7280', labelsize=10)
        self.axes.tick_params(axis='y', colors='#6B7280', labelsize=10)
        
        self.axes.grid(True, color='#F3F4F6', linestyle='--', linewidth=1, alpha=0.7, zorder=0)
        
        fig.tight_layout(pad=2)
        
        # Add hover annotation
        self.annot = self.axes.annotate("", xy=(0,0), xytext=(10,10),
                                        textcoords="offset points",
                                        bbox=dict(boxstyle="round,pad=0.5", fc="#1F2937", alpha=0.9, ec="none"),
                                        color="white",
                                        fontsize=10,
                                        fontweight='500',
                                        visible=False,
                                        zorder=100)
        
        self.mpl_connect('motion_notify_event', self.on_hover)
    
    def on_hover(self, event):
        """Show tooltip on hover"""
        if event.inaxes == self.axes:
            # Check normal points
            if self.normal_scatter:
                cont, ind = self.normal_scatter.contains(event)
                if cont:
                    idx = ind["ind"][0]
                    actual_idx = self.normal_indices[idx]
                    self.annot.xy = (actual_idx, self.normal_values[idx])
                    text = f"{self.names[actual_idx]}\n{self.normal_values[idx]:.2f}"
                    self.annot.set_text(text)
                    self.annot.set_visible(True)
                    self.draw_idle()
                    return
            
            # Check outlier points
            if self.outlier_scatter:
                cont, ind = self.outlier_scatter.contains(event)
                if cont:
                    idx = ind["ind"][0]
                    actual_idx = self.outlier_indices[idx]
                    self.annot.xy = (actual_idx, self.outlier_values[idx])
                    text = f"{self.names[actual_idx]}\n{self.outlier_values[idx]:.2f}\n⚠️ Outlier"
                    self.annot.set_text(text)
                    self.annot.set_visible(True)
                    self.draw_idle()
                    return
        
        # Hide if not hovering
        if self.annot.get_visible():
            self.annot.set_visible(False)
            self.draw_idle()