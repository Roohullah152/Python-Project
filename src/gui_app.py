"""
StudentPerformanceApp — Main GUI Application
Tkinter-based GUI for the Student Performance Analysis project.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import sys
import threading

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import pandas as pd

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.data_loader import DataLoader
from src.data_preprocessor import DataPreprocessor
from src.data_visualizer import DataVisualizer
from src.statistical_analyzer import StatisticalAnalyzer


class StudentPerformanceApp:
    """Main GUI Application for Student Performance Analysis."""

    def __init__(self, root):
        """
        Initialize the application.

        Args:
            root (tk.Tk): The root Tkinter window.
        """
        self._root = root
        self._root.title("Student Performance Analysis")
        self._root.geometry("1200x800")
        self._root.minsize(1000, 700)

        self._loader = DataLoader()
        self._preprocessor = None
        self._visualizer = None
        self._analyzer = None

        self._current_figure = None
        self._canvas_widget = None
        self._toolbar = None

        self._setup_styles()
        self._build_menu()
        self._build_layout()
        self._update_status("Welcome! Click 'Load Dataset' to begin.")

    # ── Properties ──

    @property
    def is_data_loaded(self):
        """Check if data is loaded and preprocessed."""
        return self._preprocessor is not None

    # ── Style Setup ──

    def _setup_styles(self):
        """Configure ttk styles."""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Title.TLabel', font=('Helvetica', 16, 'bold'),
                        foreground='#2E4057')
        style.configure('Header.TLabel', font=('Helvetica', 12, 'bold'),
                        foreground='#2E4057')
        style.configure('Status.TLabel', font=('Helvetica', 10),
                        foreground='#666')
        style.configure('Action.TButton', font=('Helvetica', 10), padding=8)

    # ── Menu Bar ──

    def _build_menu(self):
        """Build the top menu bar."""
        menubar = tk.Menu(self._root)
        self._root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Load Dataset", command=self._load_dataset)
        file_menu.add_command(label="Export Processed CSV",
                              command=self._export_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self._root.quit)
        menubar.add_cascade(label="File", menu=file_menu)

        analysis_menu = tk.Menu(menubar, tearoff=0)
        analysis_menu.add_command(label="View Summary",
                                   command=self._show_summary)
        analysis_menu.add_command(label="Statistical Analysis",
                                   command=self._show_statistics)
        analysis_menu.add_command(label="Preprocessing Log",
                                   command=self._show_preprocessing_log)
        menubar.add_cascade(label="Analysis", menu=analysis_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self._show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

    # ── Main Layout ──

    def _build_layout(self):
        """Build the main application layout."""
        # Top frame — title and controls
        top_frame = ttk.Frame(self._root, padding=10)
        top_frame.pack(fill=tk.X)

        ttk.Label(top_frame, text="Student Performance Analysis",
                  style='Title.TLabel').pack(side=tk.LEFT)

        # Control buttons on the right
        btn_frame = ttk.Frame(top_frame)
        btn_frame.pack(side=tk.RIGHT)

        ttk.Button(btn_frame, text="Load Dataset", style='Action.TButton',
                   command=self._load_dataset).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Export CSV", style='Action.TButton',
                   command=self._export_csv).pack(side=tk.LEFT, padx=5)

        # Main content — left sidebar + right chart area
        main_frame = ttk.Frame(self._root, padding=5)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Left sidebar
        self._sidebar = ttk.Frame(main_frame, width=280, padding=10)
        self._sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self._sidebar.pack_propagate(False)

        self._build_sidebar()

        # Right content area
        self._content_frame = ttk.Frame(main_frame, padding=10)
        self._content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self._build_content_area()

        # Bottom status bar
        status_frame = ttk.Frame(self._root, padding=5)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self._status_var = tk.StringVar()
        ttk.Label(status_frame, textvariable=self._status_var,
                  style='Status.TLabel').pack(side=tk.LEFT)

    def _build_sidebar(self):
        """Build the left sidebar with visualization and filter options."""
        # Visualization selection
        ttk.Label(self._sidebar, text="Visualizations",
                  style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))

        self._viz_options = [
            ("Average Scores by Gender", "bar_gender"),
            ("Score Distributions", "histogram"),
            ("Education Level Distribution", "pie_education"),
            ("Math vs Reading Scatter", "scatter_math_reading"),
            ("Scores by Education Level", "line_education"),
            ("Scores by Lunch Type", "boxplot_lunch"),
            ("Correlation Heatmap", "heatmap"),
            ("Test Prep Impact", "bar_test_prep"),
            ("Grade Distribution", "bar_grades"),
            ("Scores by Ethnicity", "scatter_ethnicity"),
        ]

        self._viz_listbox = tk.Listbox(
            self._sidebar, height=10, font=('Helvetica', 10),
            selectmode=tk.SINGLE, activestyle='dotbox'
        )
        for display_name, _ in self._viz_options:
            self._viz_listbox.insert(tk.END, display_name)
        self._viz_listbox.pack(fill=tk.X, pady=5)

        ttk.Button(self._sidebar, text="Show Visualization",
                   command=self._show_selected_viz).pack(fill=tk.X, pady=5)

        ttk.Separator(self._sidebar, orient=tk.HORIZONTAL).pack(
            fill=tk.X, pady=10
        )

        # Filter section
        ttk.Label(self._sidebar, text="Filter / Search",
                  style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))

        ttk.Label(self._sidebar, text="Filter by:").pack(anchor=tk.W)
        self._filter_col_var = tk.StringVar()
        self._filter_col_combo = ttk.Combobox(
            self._sidebar, textvariable=self._filter_col_var, state='readonly'
        )
        self._filter_col_combo.pack(fill=tk.X, pady=2)
        self._filter_col_combo.bind("<<ComboboxSelected>>",
                                     self._on_filter_col_changed)

        ttk.Label(self._sidebar, text="Value:").pack(anchor=tk.W)
        self._filter_val_var = tk.StringVar()
        self._filter_val_combo = ttk.Combobox(
            self._sidebar, textvariable=self._filter_val_var, state='readonly'
        )
        self._filter_val_combo.pack(fill=tk.X, pady=2)

        filter_btn_frame = ttk.Frame(self._sidebar)
        filter_btn_frame.pack(fill=tk.X, pady=5)
        ttk.Button(filter_btn_frame, text="Apply Filter",
                   command=self._apply_filter).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=2)
        ttk.Button(filter_btn_frame, text="Reset",
                   command=self._reset_filter).pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=2)

        ttk.Separator(self._sidebar, orient=tk.HORIZONTAL).pack(
            fill=tk.X, pady=10
        )

        # Quick actions
        ttk.Label(self._sidebar, text="Quick Actions",
                  style='Header.TLabel').pack(anchor=tk.W, pady=(0, 5))
        ttk.Button(self._sidebar, text="Dataset Summary",
                   command=self._show_summary).pack(fill=tk.X, pady=2)
        ttk.Button(self._sidebar, text="Statistical Analysis",
                   command=self._show_statistics).pack(fill=tk.X, pady=2)
        ttk.Button(self._sidebar, text="View Data Table",
                   command=self._show_data_table).pack(fill=tk.X, pady=2)

    def _build_content_area(self):
        """Build the right content/chart display area."""
        self._notebook = ttk.Notebook(self._content_frame)
        self._notebook.pack(fill=tk.BOTH, expand=True)

        # Chart tab
        self._chart_tab = ttk.Frame(self._notebook)
        self._notebook.add(self._chart_tab, text="Chart")

        self._chart_container = ttk.Frame(self._chart_tab)
        self._chart_container.pack(fill=tk.BOTH, expand=True)

        # Text tab (for summaries/statistics)
        self._text_tab = ttk.Frame(self._notebook)
        self._notebook.add(self._text_tab, text="Text Output")

        self._text_output = scrolledtext.ScrolledText(
            self._text_tab, wrap=tk.WORD, font=('Courier', 10)
        )
        self._text_output.pack(fill=tk.BOTH, expand=True)

        # Data table tab
        self._table_tab = ttk.Frame(self._notebook)
        self._notebook.add(self._table_tab, text="Data Table")

    # ── Data Loading ──

    def _load_dataset(self):
        """Open file dialog and load a CSV dataset."""
        default_dir = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            'data'
        )
        filepath = filedialog.askopenfilename(
            title="Select CSV Dataset",
            initialdir=default_dir if os.path.isdir(default_dir) else '.',
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if not filepath:
            return

        try:
            self._update_status("Loading dataset...")
            self._loader.load(filepath)

            self._update_status("Preprocessing data...")
            self._preprocessor = DataPreprocessor(self._loader.dataframe)
            self._preprocessor.run_full_preprocessing()

            self._visualizer = DataVisualizer(
                self._preprocessor.dataframe,
                output_dir=os.path.join(
                    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'plots'
                )
            )
            self._analyzer = StatisticalAnalyzer(self._preprocessor.dataframe)

            # Populate filter columns
            cols = list(self._preprocessor.dataframe.columns)
            self._filter_col_combo['values'] = cols

            self._update_status(
                f"Dataset loaded: {os.path.basename(filepath)} "
                f"({self._preprocessor.dataframe.shape[0]} rows, "
                f"{self._preprocessor.dataframe.shape[1]} columns)"
            )
            self._show_summary()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load dataset:\n{e}")
            self._update_status("Error loading dataset.")

    # ── Visualization ──

    def _show_selected_viz(self):
        """Show the visualization selected in the listbox."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        selection = self._viz_listbox.curselection()
        if not selection:
            messagebox.showinfo("Info", "Please select a visualization from the list.")
            return

        idx = selection[0]
        _, viz_key = self._viz_options[idx]
        self._update_status(f"Generating visualization: {self._viz_options[idx][0]}...")

        viz_map = {
            "bar_gender": self._visualizer.bar_chart_avg_scores_by_gender,
            "histogram": self._visualizer.histogram_score_distribution,
            "pie_education": self._visualizer.pie_chart_education_levels,
            "scatter_math_reading": self._visualizer.scatter_plot_math_vs_reading,
            "line_education": self._visualizer.line_chart_avg_scores_by_education,
            "boxplot_lunch": self._visualizer.boxplot_scores_by_lunch,
            "heatmap": self._visualizer.heatmap_correlation,
            "bar_test_prep": self._visualizer.bar_chart_test_prep_impact,
            "bar_grades": self._visualizer.bar_chart_grade_distribution,
            "scatter_ethnicity": self._visualizer.scatter_total_vs_ethnicity,
        }

        try:
            fig = viz_map[viz_key]()
            self._display_figure(fig)
            self._notebook.select(self._chart_tab)
            self._update_status(f"Showing: {self._viz_options[idx][0]}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate visualization:\n{e}")

    def _display_figure(self, fig):
        """Display a matplotlib figure in the chart tab."""
        # Clear previous chart
        for widget in self._chart_container.winfo_children():
            widget.destroy()

        if self._current_figure:
            plt.close(self._current_figure)

        self._current_figure = fig
        canvas = FigureCanvasTkAgg(fig, master=self._chart_container)
        canvas.draw()

        toolbar = NavigationToolbar2Tk(canvas, self._chart_container)
        toolbar.update()

        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    # ── Text Outputs ──

    def _show_summary(self):
        """Show dataset summary in the text tab."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        summary = self._loader.get_info_summary()
        summary += "\n\n--- Preprocessing Log ---\n"
        summary += self._preprocessor.get_preprocessing_summary()
        summary += "\n\n--- First 10 Rows ---\n"
        summary += self._preprocessor.dataframe.head(10).to_string()

        self._display_text(summary)
        self._notebook.select(self._text_tab)

    def _show_statistics(self):
        """Show statistical analysis in the text tab."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        text = self._analyzer.get_full_summary_text()
        self._display_text(text)
        self._notebook.select(self._text_tab)

    def _show_preprocessing_log(self):
        """Show preprocessing steps log."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        text = self._preprocessor.get_preprocessing_summary()
        self._display_text(text)
        self._notebook.select(self._text_tab)

    def _display_text(self, text):
        """Display text in the text output area."""
        self._text_output.config(state=tk.NORMAL)
        self._text_output.delete('1.0', tk.END)
        self._text_output.insert(tk.END, text)
        self._text_output.config(state=tk.DISABLED)

    # ── Data Table ──

    def _show_data_table(self):
        """Show dataset in a table view."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        # Clear existing table
        for widget in self._table_tab.winfo_children():
            widget.destroy()

        df = self._preprocessor.dataframe

        # Create treeview with scrollbars
        tree_frame = ttk.Frame(self._table_tab)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        y_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        x_scroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)

        tree = ttk.Treeview(
            tree_frame, columns=list(df.columns), show='headings',
            yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set
        )

        y_scroll.config(command=tree.yview)
        x_scroll.config(command=tree.xview)

        for col in df.columns:
            tree.heading(col, text=col)
            tree.column(col, width=100, minwidth=60)

        # Only show first 500 rows for performance
        display_df = df.head(500)
        for _, row in display_df.iterrows():
            tree.insert('', tk.END, values=list(row))

        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        self._notebook.select(self._table_tab)
        self._update_status(f"Showing {len(display_df)} of {len(df)} rows")

    # ── Filter / Search ──

    def _on_filter_col_changed(self, event=None):
        """Update filter value options when column changes."""
        if not self.is_data_loaded:
            return

        col = self._filter_col_var.get()
        if col:
            unique_vals = sorted(
                self._preprocessor.dataframe[col].dropna().unique().astype(str)
            )
            self._filter_val_combo['values'] = unique_vals

    def _apply_filter(self):
        """Apply the selected filter to the dataset."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        col = self._filter_col_var.get()
        val = self._filter_val_var.get()

        if not col or not val:
            messagebox.showinfo("Info", "Select both a column and a value to filter.")
            return

        try:
            df = self._preprocessor.dataframe
            # Try numeric comparison first
            try:
                val_numeric = float(val)
                filtered = df[df[col] == val_numeric]
            except ValueError:
                filtered = df[df[col].astype(str) == val]

            if len(filtered) == 0:
                messagebox.showinfo("Info", "No matching records found.")
                return

            self._visualizer = DataVisualizer(
                filtered,
                output_dir=os.path.join(
                    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    'plots'
                )
            )
            self._analyzer = StatisticalAnalyzer(filtered)
            self._update_status(
                f"Filter applied: {col} = {val} ({len(filtered)} records)"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Filter failed: {e}")

    def _reset_filter(self):
        """Reset filters and restore full dataset."""
        if not self.is_data_loaded:
            return

        self._visualizer = DataVisualizer(
            self._preprocessor.dataframe,
            output_dir=os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                'plots'
            )
        )
        self._analyzer = StatisticalAnalyzer(self._preprocessor.dataframe)
        self._filter_col_var.set('')
        self._filter_val_var.set('')
        self._update_status("Filters reset. Showing full dataset.")

    # ── Export ──

    def _export_csv(self):
        """Export the processed dataset to a CSV file."""
        if not self.is_data_loaded:
            messagebox.showwarning("Warning", "Please load a dataset first.")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            title="Export Processed Data"
        )
        if filepath:
            try:
                self._preprocessor.dataframe.to_csv(filepath, index=False)
                messagebox.showinfo("Success",
                                     f"Data exported to:\n{filepath}")
                self._update_status(f"Exported to {os.path.basename(filepath)}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed: {e}")

    # ── Help / About ──

    def _show_about(self):
        """Show the about dialog."""
        messagebox.showinfo(
            "About",
            "Student Performance Analysis\n\n"
            "A Python application for analyzing student exam performance.\n\n"
            "Technologies: Python, Pandas, NumPy, Matplotlib, Tkinter\n\n"
            "Course: Programming for AI (Python)\n"
            "Semester Project — Spring 2026"
        )

    # ── Utility ──

    def _update_status(self, message):
        """Update the status bar text."""
        self._status_var.set(message)
        self._root.update_idletasks()


def main():
    """Run the application."""
    root = tk.Tk()
    app = StudentPerformanceApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
