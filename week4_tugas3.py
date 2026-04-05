# Nama    : Aditias Zulmatoriq
# NIM     : F1D02310031
# Kelas   : D


import sys
import re
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QDateEdit, QRadioButton, 
                             QPushButton, QStackedWidget, QButtonGroup, 
                             QTextEdit, QFrame, QSizePolicy)
from PyQt6.QtCore import pyqtSignal, Qt, QDate
from PyQt6.QtGui import QFont, QIcon

class MultiStepForm(QWidget):
    step_changed = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tugas 3: Form Multi-Step")
        self.resize(600, 500)
        self.setStyleSheet("background-color: #F8F9FA; font-family: Arial, sans-serif; color: black;")
        
        self.current_step = 0
        self.total_steps = 4
        
        self.init_ui()
        
        self.step_changed.connect(self.update_progress_ui)
        
        self.update_progress_ui(self.current_step)
        self.validate_current_step()

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        title_label = QLabel("Form Registrasi")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: black; padding-bottom: 10px;")
        main_layout.addWidget(title_label)

        self.progress_layout = QHBoxLayout()
        self.progress_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.step_icons = []
        self.step_labels = []
        self.lines = []

        steps_text = ["Data Pribadi", "Kontak", "Akun"]
        
        for i in range(3):
            step_vbox = QVBoxLayout()
            step_vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            icon = QLabel(str(i+1))
            icon.setFixedSize(30, 30)
            icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon.setProperty("step", "inactive")
            
            text = QLabel(steps_text[i])
            text.setStyleSheet("font-size: 10px; color: #666;")
            text.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            step_vbox.addWidget(icon, alignment=Qt.AlignmentFlag.AlignCenter)
            step_vbox.addWidget(text, alignment=Qt.AlignmentFlag.AlignCenter)
            
            self.step_icons.append(icon)
            self.step_labels.append(text)
            self.progress_layout.addLayout(step_vbox)
            
            if i < 2:
                line = QFrame()
                line.setFrameShape(QFrame.Shape.HLine)
                line.setFrameShadow(QFrame.Shadow.Plain)
                line.setFixedHeight(3)
                line.setFixedWidth(100)
                line.setStyleSheet("background-color: #E0E0E0; margin-top: -15px;")
                self.lines.append(line)
                self.progress_layout.addWidget(line)

        main_layout.addLayout(self.progress_layout)

        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setStyleSheet("""
            QStackedWidget > QWidget { background-color: white; border-radius: 8px; color: black; }
            
            QLineEdit, QDateEdit, QTextEdit { 
                padding: 8px; border: 1px solid #CCC; border-radius: 4px; background: #FFF; color: black;
            }
            
            QLabel { color: black; }
            
            QRadioButton { 
                color: black; 
                spacing: 8px;
            }
            QRadioButton::indicator {
                width: 14px;
                height: 14px;
                border-radius: 8px;
                border: 2px solid #CCC;
                background-color: white;
            }
            QRadioButton::indicator:checked {
                border: 4px solid #0088CC; 
                background-color: white;
            }
            QRadioButton::indicator:hover {
                border: 2px solid #0088CC; 
            }
        """)
        
        self.setup_step1()
        self.setup_step2()
        self.setup_step3()
        self.setup_review_page()
        
        main_layout.addWidget(self.stacked_widget)

        nav_layout = QHBoxLayout()
        
        self.btn_back = QPushButton("← Kembali")
        self.btn_back.setStyleSheet("""
            QPushButton { background-color: #FFF; border: 1px solid #CCC; padding: 8px 15px; border-radius: 4px; color: black;}
            QPushButton:hover { background-color: #F0F0F0; }
        """)
        self.btn_back.clicked.connect(self.prev_step)
        
        self.footer_text = QLabel("Step 1 dari 3 - Lengkapi semua field untuk melanjutkan")
        self.footer_text.setStyleSheet("color: #888; font-size: 11px;")
        
        self.btn_next = QPushButton("Lanjut →")
        self.btn_next.setStyleSheet("""
            QPushButton { background-color: #0088CC; color: white; padding: 8px 15px; border-radius: 4px; font-weight: bold;}
            QPushButton:disabled { background-color: #A0C8E0; color: #F0F0F0; }
            QPushButton:hover:!disabled { background-color: #0077B3; }
        """)
        self.btn_next.clicked.connect(self.next_step)

        nav_layout.addWidget(self.btn_back)
        nav_layout.addStretch()
        nav_layout.addWidget(self.footer_text)
        nav_layout.addStretch()
        nav_layout.addWidget(self.btn_next)
        
        main_layout.addLayout(nav_layout)
        self.setLayout(main_layout)

    def setup_step1(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title = QLabel("Step 1: Data Pribadi")
        title.setStyleSheet("font-weight: bold; font-size: 14px; color: black;")
        layout.addWidget(title)
        
        layout.addWidget(QLabel("Nama Lengkap"))
        self.input_nama = QLineEdit()
        self.input_nama.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_nama)
        
        layout.addWidget(QLabel("Tanggal Lahir"))
        self.input_tgl = QDateEdit()
        self.input_tgl.setCalendarPopup(True)
        self.input_tgl.setDate(QDate.currentDate())
        self.input_tgl.dateChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_tgl)
        
        layout.addWidget(QLabel("Jenis Kelamin"))
        self.radio_group = QButtonGroup(self)
        gender_layout = QHBoxLayout()
        self.radio_l = QRadioButton("Laki-laki")
        self.radio_p = QRadioButton("Perempuan")
        self.radio_l.toggled.connect(self.validate_current_step)
        self.radio_p.toggled.connect(self.validate_current_step)
        self.radio_group.addButton(self.radio_l)
        self.radio_group.addButton(self.radio_p)
        gender_layout.addWidget(self.radio_l)
        gender_layout.addWidget(self.radio_p)
        gender_layout.addStretch()
        layout.addLayout(gender_layout)
        
        layout.addStretch()
        self.stacked_widget.addWidget(page)

    def setup_step2(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title = QLabel("Step 2: Informasi Kontak")
        title.setStyleSheet("font-weight: bold; font-size: 14px; color: black;")
        layout.addWidget(title)
        
        layout.addWidget(QLabel("Email"))
        self.input_email = QLineEdit()
        self.input_email.setPlaceholderText("budi@email.com")
        self.input_email.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_email)
        
        layout.addWidget(QLabel("Telepon"))
        self.input_telp = QLineEdit()
        self.input_telp.setPlaceholderText("081234567890")
        self.input_telp.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_telp)
        
        self.telp_helper = QLabel("⚠ Nomor minimal 10 digit (hanya angka)")
        self.telp_helper.setStyleSheet("color: #FFA500; font-size: 10px;")
        layout.addWidget(self.telp_helper)
        
        layout.addWidget(QLabel("Alamat Lengkap"))
        self.input_alamat = QTextEdit()
        self.input_alamat.setFixedHeight(60)
        self.input_alamat.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_alamat)
        
        layout.addStretch()
        self.stacked_widget.addWidget(page)

    def setup_step3(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title = QLabel("Step 3: Keamanan Akun")
        title.setStyleSheet("font-weight: bold; font-size: 14px; color: black;")
        layout.addWidget(title)
        
        layout.addWidget(QLabel("Username"))
        self.input_user = QLineEdit()
        self.input_user.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_user)
        
        layout.addWidget(QLabel("Password"))
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_pass.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_pass)
        
        layout.addWidget(QLabel("Konfirmasi Password"))
        self.input_conf_pass = QLineEdit()
        self.input_conf_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.input_conf_pass.textChanged.connect(self.validate_current_step)
        layout.addWidget(self.input_conf_pass)
        
        layout.addStretch()
        self.stacked_widget.addWidget(page)
        
    def setup_review_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title = QLabel("Review Data Registrasi")
        title.setStyleSheet("font-weight: bold; font-size: 14px; color: black;")
        layout.addWidget(title)
        
        self.review_text = QTextEdit()
        self.review_text.setReadOnly(True)
        self.review_text.setStyleSheet("background-color: #F8F9FA; font-family: monospace; color: black;")
        layout.addWidget(self.review_text)
        
        self.stacked_widget.addWidget(page)

    def next_step(self):
        if self.current_step < self.total_steps - 1:
            self.current_step += 1
            self.stacked_widget.setCurrentIndex(self.current_step)
            self.step_changed.emit(self.current_step)
            
            if self.current_step == 3:
                self.load_review_data()

    def prev_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.stacked_widget.setCurrentIndex(self.current_step)
            self.step_changed.emit(self.current_step)

    def update_progress_ui(self, step):
        style_active = "background-color: #0088CC; color: white; border-radius: 15px; font-weight: bold;"
        style_done = "background-color: #28A745; color: white; border-radius: 15px; font-weight: bold;"
        style_inactive = "background-color: #E0E0E0; color: #666; border-radius: 15px;"
        
        for i in range(3):
            if i < step:
                self.step_icons[i].setStyleSheet(style_done)
                self.step_icons[i].setText("✓")
                self.step_labels[i].setStyleSheet("font-size: 10px; color: #28A745; font-weight: bold;")
                if i < 2: self.lines[i].setStyleSheet("background-color: #28A745;")
            elif i == step:
                self.step_icons[i].setStyleSheet(style_active)
                self.step_icons[i].setText(str(i+1))
                self.step_labels[i].setStyleSheet("font-size: 10px; color: #0088CC; font-weight: bold;")
                if i < 2: self.lines[i].setStyleSheet("background-color: #E0E0E0;")
            else:
                self.step_icons[i].setStyleSheet(style_inactive)
                self.step_icons[i].setText(str(i+1))
                self.step_labels[i].setStyleSheet("font-size: 10px; color: #666;")
                if i < 2: self.lines[i].setStyleSheet("background-color: #E0E0E0;")

        self.btn_back.setVisible(step > 0)
        
        if step < 3:
            self.btn_next.setText("Lanjut →")
            self.footer_text.setText(f"Step {step+1} dari 3 - Lengkapi semua field untuk melanjutkan")
            self.progress_layout.parentWidget().setVisible(True)
        else:
            self.btn_next.setText("Submit Data")
            self.footer_text.setText("Pastikan data sudah benar sebelum submit.")
            
        self.validate_current_step()

    def set_valid_style(self, widget, is_valid):
        if is_valid:
            widget.setStyleSheet("border: 1px solid #28A745; background-color: #F8FFF8; color: black;")
        else:
            widget.setStyleSheet("border: 1px solid #DC3545; background-color: #FFF8F8; color: black;")

    def validate_current_step(self):
        is_valid = False
        
        if self.current_step == 0:
            nama_valid = len(self.input_nama.text().strip()) > 2
            self.set_valid_style(self.input_nama, nama_valid)
            
            tgl_valid = self.input_tgl.date() < QDate.currentDate()
            self.set_valid_style(self.input_tgl, tgl_valid)
            
            jk_valid = self.radio_l.isChecked() or self.radio_p.isChecked()
            
            is_valid = nama_valid and tgl_valid and jk_valid

        elif self.current_step == 1:
            email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            email_valid = bool(re.match(email_pattern, self.input_email.text()))
            self.set_valid_style(self.input_email, email_valid)
            
            telp_valid = self.input_telp.text().isdigit() and len(self.input_telp.text()) >= 10
            self.set_valid_style(self.input_telp, telp_valid)
            if telp_valid:
                self.telp_helper.setStyleSheet("color: #28A745; font-size: 10px;")
            else:
                self.telp_helper.setStyleSheet("color: #DC3545; font-size: 10px;")
            
            alamat_valid = len(self.input_alamat.toPlainText().strip()) > 5
            self.set_valid_style(self.input_alamat, alamat_valid)
            
            is_valid = email_valid and telp_valid and alamat_valid

        elif self.current_step == 2:
            user_valid = len(self.input_user.text().strip()) > 4
            self.set_valid_style(self.input_user, user_valid)
            
            pass_valid = len(self.input_pass.text()) >= 6
            self.set_valid_style(self.input_pass, pass_valid)
            
            conf_valid = (self.input_conf_pass.text() == self.input_pass.text()) and pass_valid
            self.set_valid_style(self.input_conf_pass, conf_valid)
            
            is_valid = user_valid and pass_valid and conf_valid
            
        elif self.current_step == 3:
            is_valid = True

        self.btn_next.setEnabled(is_valid)

    def load_review_data(self):
        jk = "Laki-laki" if self.radio_l.isChecked() else "Perempuan"
        data = f"""
        ==================================
              DATA REGISTRASI ANDA
        ==================================
        
        [Data Pribadi]
        Nama          : {self.input_nama.text()}
        Tanggal Lahir : {self.input_tgl.date().toString('dd MMMM yyyy')}
        Jenis Kelamin : {jk}
        
        [Kontak]
        Email         : {self.input_email.text()}
        Telepon       : {self.input_telp.text()}
        Alamat        : {self.input_alamat.toPlainText()}
        
        [Akun]
        Username      : {self.input_user.text()}
        Password      : ********
        ==================================
        """
        self.review_text.setPlainText(data)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MultiStepForm()
    window.show()
    sys.exit(app.exec())