"""Main GUI window for WhatsApp & Telegram Contact Parser"""
import sys
import os
import subprocess
import csv
from datetime import datetime
from typing import List
import pandas as pd
from PyQt6 import QtWidgets, uic
from PyQt6.QtCore import Qt
from fake_useragent import UserAgent, FakeUserAgentError

from .worker import AsyncWorker, WorkerSignals
from .styles import MODERN_STYLE


class MainWindow(QtWidgets.QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super(MainWindow, self).__init__()
        self.load_ui()
        self.setup_ui()
        self.apply_modern_style()
        
    def load_ui(self):
        """Load UI from design.ui file"""
        try:
            if getattr(sys, 'frozen', False):
                application_path = sys._MEIPASS
            else:
                application_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            
            ui_path = os.path.join(application_path, 'design.ui')
            uic.loadUi(ui_path, self)
            self.log_message("UI loaded successfully")
        except Exception as e:
            print(f"Error loading UI: {e}")
            sys.exit(1)
    
    def setup_ui(self):
        """Initialize UI components and signals"""
        # Input method switching
        self.radio_file.toggled.connect(self.switch_input_method)
        self.radio_paste.toggled.connect(self.switch_input_method)
        
        # File browsing
        self.button_browse.clicked.connect(self.browse_file)
        
        # Paste area
        self.textEdit_paste.textChanged.connect(self.update_domain_count)
        self.button_clear_paste.clicked.connect(lambda: self.textEdit_paste.clear())
        
        # Settings
        self.checkbox_useragent.stateChanged.connect(self.toggle_useragent)
        self.checkbox_proxy.stateChanged.connect(self.toggle_proxy)
        self.lineedit_proxy.textChanged.connect(self.update_proxy_address)
        self.button_update_useragent.clicked.connect(self.update_useragent)
        
        # Main actions
        self.button_start.clicked.connect(self.start_processing)
        self.button_stop.clicked.connect(self.stop_processing)
        
        # Results actions
        self.button_export.clicked.connect(self.export_results)
        self.button_clear_results.clicked.connect(self.clear_results)
        
        # Logs actions
        self.button_clear_logs.clicked.connect(lambda: self.textEdit_logs.clear())
        self.button_save_logs.clicked.connect(self.save_logs)
        
        # Setup drag and drop
        self.frame_drop.setAcceptDrops(True)
        self.frame_drop.dragEnterEvent = self.dragEnterEvent
        self.frame_drop.dropEvent = self.dropEvent
        
        # Initialize values
        self.current_useragent = None
        self.use_proxy = False
        self.proxy_address = None
        self.update_useragent()
        
        self.results = []
        self.worker = None
        
        # Set initial state
        self.switch_input_method()
    
    def apply_modern_style(self):
        """Apply modern adaptive styling"""
        self.setStyleSheet(MODERN_STYLE)
    
    def log_message(self, message: str):
        """Add message to log"""
        self.textEdit_logs.append(message)
        self.textEdit_logs.ensureCursorVisible()
    
    # === Input Methods ===
    
    def switch_input_method(self):
        """Switch between file and paste input"""
        if self.radio_file.isChecked():
            self.stackedWidget_input.setCurrentIndex(0)
        else:
            self.stackedWidget_input.setCurrentIndex(1)
    
    def browse_file(self):
        """Open file dialog to select input file"""
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self,
            "Select Domains File",
            "",
            "All Supported (*.txt *.csv *.xlsx);;Text Files (*.txt);;CSV Files (*.csv);;Excel Files (*.xlsx)"
        )
        if file_path:
            self.label_file.setText(file_path)
            self.log_message(f"📁 Selected file: {file_path}")
    
    def dragEnterEvent(self, event):
        """Handle drag enter event"""
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
    
    def dropEvent(self, event):
        """Handle file drop event"""
        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if file_path.lower().endswith(('.txt', '.csv', '.xlsx')):
                self.label_file.setText(file_path)
                self.log_message(f"📁 Dropped file: {file_path}")
                self.radio_file.setChecked(True)
                break
    
    def update_domain_count(self):
        """Update domain count from paste area"""
        text = self.textEdit_paste.toPlainText()
        count = len([line for line in text.split('\n') if line.strip()])
        self.label_paste_info.setText(f"Domains: {count}")
    
    # === Settings ===
    
    def update_useragent(self):
        """Update current User-Agent"""
        try:
            if self.checkbox_useragent.isChecked():
                ua = UserAgent()
                self.current_useragent = ua.random
                self.log_message("🔄 User-Agent updated to random")
            else:
                self.current_useragent = (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/114.0.0.0 Safari/537.36"
                )
                self.log_message("🔒 Using fixed User-Agent")
            self.label_useragent.setText(f"Current: {self.current_useragent[:80]}...")
        except FakeUserAgentError as e:
            self.log_message(f"⚠ Error generating User-Agent: {e}")
            self.current_useragent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            self.label_useragent.setText(f"Current: {self.current_useragent[:80]}...")
    
    def toggle_useragent(self, state):
        """Toggle Fake User-Agent"""
        if state == Qt.CheckState.Checked.value:
            self.log_message("✓ Fake User-Agent enabled")
        else:
            self.log_message("✗ Fake User-Agent disabled")
        self.update_useragent()
    
    def toggle_proxy(self, state):
        """Toggle Proxy usage"""
        if state == Qt.CheckState.Checked.value:
            self.use_proxy = True
            self.log_message("✓ Proxy enabled")
        else:
            self.use_proxy = False
            self.log_message("✗ Proxy disabled")
    
    def update_proxy_address(self, text):
        """Update proxy address"""
        self.proxy_address = text.strip() if text.strip() else None
        if self.proxy_address:
            self.log_message(f"🌐 Proxy set to: {self.proxy_address}")
        else:
            self.log_message("🌐 Proxy address cleared")
    
    # === Domain Loading ===
    
    def get_domains_from_file(self, file_path: str) -> List[str]:
        """Load domains from various file formats"""
        domains = []
        try:
            if file_path.lower().endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    domains = [line.strip() for line in f if line.strip()]
            
            elif file_path.lower().endswith('.csv'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    reader = csv.reader(f)
                    for row in reader:
                        if row and row[0].strip():
                            domains.append(row[0].strip())
            
            elif file_path.lower().endswith('.xlsx'):
                df = pd.read_excel(file_path)
                if not df.empty:
                    domains = df.iloc[:, 0].astype(str).tolist()
                    domains = [d.strip() for d in domains if d.strip() and d.strip().lower() != 'nan']
            
            self.log_message(f"✓ Loaded {len(domains)} domains from file")
        except Exception as e:
            self.log_message(f"✗ Error reading file: {e}")
        
        return domains
    
    def get_domains_from_paste(self) -> List[str]:
        """Get domains from paste area"""
        text = self.textEdit_paste.toPlainText()
        domains = [line.strip() for line in text.split('\n') if line.strip()]
        self.log_message(f"✓ Using {len(domains)} domains from paste area")
        return domains
    
    def get_domains(self) -> List[str]:
        """Get domains based on selected input method"""
        if self.radio_file.isChecked():
            file_path = self.label_file.text()
            if file_path == "No file selected" or not os.path.isfile(file_path):
                self.log_message("✗ No file selected")
                return []
            return self.get_domains_from_file(file_path)
        else:
            return self.get_domains_from_paste()
    
    # === Processing ===
    
    def start_processing(self):
        """Start processing domains"""
        domains = self.get_domains()
        if not domains:
            QtWidgets.QMessageBox.warning(self, "No Domains", "Please provide domains to parse (file or paste)")
            return
        
        self.log_message(f"🚀 Starting processing of {len(domains)} domains...")
        self.progressBar.setValue(0)
        self.progressBar.setFormat("%p% - Processing...")
        self.button_start.setEnabled(False)
        self.button_stop.setEnabled(True)
        self.label_status.setText("Status: Processing...")
        
        # Switch to Results tab
        self.tabWidget.setCurrentIndex(2)
        
        self.results = []
        self.table_results.setRowCount(0)
        num_threads = self.spinbox_threads.value()
        
        signals = WorkerSignals()
        signals.log.connect(self.log_message)
        signals.result.connect(self.collect_result)
        signals.progress.connect(self.update_progress)
        signals.status.connect(self.update_status)
        
        settings = {
            'num_threads': num_threads,
            'use_proxy': self.use_proxy,
            'proxy_address': self.proxy_address,
            'useragent': self.current_useragent
        }
        
        self.worker = AsyncWorker(domains, settings, signals)
        self.worker.finished.connect(self.processing_finished)
        self.worker.start()
    
    def stop_processing(self):
        """Stop processing"""
        if self.worker:
            self.log_message("⏹ Stopping processing...")
            self.worker.terminate()
            self.worker.wait()
            self.processing_finished()
    
    def collect_result(self, result: List[str]):
        """Collect processing result"""
        self.results.append(result)
        
        row = self.table_results.rowCount()
        self.table_results.insertRow(row)
        for col, item in enumerate(result):
            table_item = QtWidgets.QTableWidgetItem(str(item))
            table_item.setFlags(table_item.flags() ^ Qt.ItemFlag.ItemIsEditable)
            self.table_results.setItem(row, col, table_item)
        
        # Update results count
        wa_count = sum(1 for r in self.results if r[1] != "Not found" and r[1] != "Error")
        tg_count = sum(1 for r in self.results if r[2] != "Not found" and r[2] != "Error")
        self.label_results_count.setText(f"Total: {len(self.results)} domains | WhatsApp: {wa_count} | Telegram: {tg_count}")
    
    def update_progress(self, value: int):
        """Update progress bar"""
        self.progressBar.setValue(value)
    
    def update_status(self, status: str):
        """Update status label"""
        self.label_status.setText(f"Status: {status}")
    
    def processing_finished(self):
        """Handle processing completion"""
        self.log_message("✓ Processing completed!")
        self.progressBar.setFormat("%p% - Complete")
        self.button_start.setEnabled(True)
        self.button_stop.setEnabled(False)
        self.label_status.setText("Status: Ready")
        
        wa_count = sum(1 for r in self.results if r[1] != "Not found" and r[1] != "Error")
        tg_count = sum(1 for r in self.results if r[2] != "Not found" and r[2] != "Error")
        
        self.log_message(f"📊 Results: {len(self.results)} domains, {wa_count} WhatsApp, {tg_count} Telegram")
        
        QtWidgets.QMessageBox.information(
            self,
            "Processing Complete",
            f"Processed {len(self.results)} domains\n\n"
            f"WhatsApp: {wa_count}\n"
            f"Telegram: {tg_count}\n\n"
            f"You can now export the results."
        )
    
    # === Export ===
    
    def export_results(self):
        """Export results to file"""
        if not self.results:
            QtWidgets.QMessageBox.warning(self, "No Results", "No results to export. Please run parsing first.")
            return
        
        # Determine file extension
        if self.radio_excel.isChecked():
            default_ext = "xlsx"
            file_filter = "Excel Files (*.xlsx)"
        elif self.radio_csv.isChecked():
            default_ext = "csv"
            file_filter = "CSV Files (*.csv)"
        else:
            default_ext = "json"
            file_filter = "JSON Files (*.json)"
        
        save_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Save Results",
            f"parser_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{default_ext}",
            f"{file_filter};;All Files (*)"
        )
        
        if save_path:
            try:
                df = pd.DataFrame(self.results, columns=["Domain", "WhatsApp", "Telegram"])
                
                if save_path.lower().endswith('.xlsx'):
                    df.to_excel(save_path, index=False)
                elif save_path.lower().endswith('.csv'):
                    df.to_csv(save_path, index=False, encoding='utf-8-sig')
                elif save_path.lower().endswith('.json'):
                    df.to_json(save_path, orient='records', indent=2, force_ascii=False)
                else:
                    # Auto-add extension
                    save_path += f'.{default_ext}'
                    if default_ext == 'xlsx':
                        df.to_excel(save_path, index=False)
                    elif default_ext == 'csv':
                        df.to_csv(save_path, index=False, encoding='utf-8-sig')
                    else:
                        df.to_json(save_path, orient='records', indent=2, force_ascii=False)
                
                self.log_message(f"💾 Results exported to: {save_path}")
                
                # Auto-open if enabled
                if self.checkbox_auto_open.isChecked():
                    try:
                        if sys.platform.startswith('darwin'):
                            subprocess.call(('open', save_path))
                        elif os.name == 'nt':
                            os.startfile(save_path)
                        elif os.name == 'posix':
                            subprocess.call(('xdg-open', save_path))
                    except Exception as e:
                        self.log_message(f"⚠ Could not auto-open: {e}")
                
                QtWidgets.QMessageBox.information(self, "Export Successful", f"Results saved to:\n{save_path}")
            
            except Exception as e:
                self.log_message(f"✗ Error exporting: {e}")
                QtWidgets.QMessageBox.critical(self, "Export Error", f"Failed to export:\n{str(e)}")
    
    def clear_results(self):
        """Clear results table"""
        reply = QtWidgets.QMessageBox.question(
            self,
            "Clear Results",
            "Are you sure you want to clear all results?",
            QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
        )
        
        if reply == QtWidgets.QMessageBox.StandardButton.Yes:
            self.results = []
            self.table_results.setRowCount(0)
            self.label_results_count.setText("Total: 0 domains | WhatsApp: 0 | Telegram: 0")
            self.log_message("🗑️ Results cleared")
    
    def save_logs(self):
        """Save logs to file"""
        save_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Save Logs",
            f"parser_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if save_path:
            try:
                with open(save_path, 'w', encoding='utf-8') as f:
                    f.write(self.textEdit_logs.toPlainText())
                self.log_message(f"💾 Logs saved to: {save_path}")
                QtWidgets.QMessageBox.information(self, "Logs Saved", f"Logs saved to:\n{save_path}")
            except Exception as e:
                self.log_message(f"✗ Error saving logs: {e}")
                QtWidgets.QMessageBox.critical(self, "Error", f"Failed to save logs:\n{str(e)}")
    
    def closeEvent(self, event):
        """Handle application close"""
        if self.worker and self.worker.isRunning():
            reply = QtWidgets.QMessageBox.question(
                self,
                "Processing Active",
                "Processing is still active. Do you want to stop and exit?",
                QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
            )
            
            if reply == QtWidgets.QMessageBox.StandardButton.Yes:
                self.worker.terminate()
                self.worker.wait()
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
