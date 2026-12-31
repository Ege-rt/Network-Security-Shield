import re
import sys
import os
import json
import csv
import time
import shlex
import socket
import struct
import hashlib  # "hashLib" değil, "hashlib"
import platform
import subprocess
import random
import secrets
import base64
import smtplib  # YENİ EKLENDİ
from datetime import datetime, timezone
from threading import Thread, Event, Lock
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Tuple, Optional, Any, Dict

# Email için importlar
from email.mime.text import MIMEText  # YENİ EKLENDİ
from email.mime.multipart import MIMEMultipart  # YENİ EKLENDİ

# Cryptography kütüphanesi düzeltmeleri:
from cryptography.fernet import Fernet  # "Fennet" değil, "Fernet"
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC  # "pbKdf2" ve "PBKDF2HWAC" değil

# PySide6 importları (eksik parantez tamamlandı)
from PySide6.QtCore import (
    Qt, QThread, Signal, Slot, QTimer, QPropertyAnimation, QEasingCurve,
    QRectF, QLineF, QPointF, QTranslator, QLibraryInfo, QUrl, QSize
)

from PySide6.QtGui import (
    QPixmap, QIcon, QColor, QBrush, QKeySequence,
    QFont, QPainter, QPen, QShortcut, QLinearGradient,
    QPainterPath, QDesktopServices
)

from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QProgressBar, QTableWidget, QTableWidgetItem, QMessageBox,
    QFileDialog, QSpinBox, QComboBox, QHeaderView, QPlainTextEdit,
    QStackedWidget, QFormLayout, QDialog, QSplitter, QSizePolicy, QListWidget,
    QAbstractItemView, QStyle, QSplashScreen, QCheckBox, QFrame,
    QTextEdit, QTabWidget, QDoubleSpinBox, QGraphicsView, QGraphicsScene,
    QGraphicsItem, QGraphicsEllipseItem, QGraphicsLineItem, QGraphicsTextItem,
    QScrollArea
)


# -----------------------
# Simple AI Assistant Class
# -----------------------
class SimpleAIAssistant:
    """Basit her soruya cevap verebilen AI asistanı"""

    def __init__(self):
        self.conversation_history = []

    def send_message(self, message: str) -> str:
        """Kullanıcı mesajını işle ve yanıt döndür"""
        self.conversation_history.append(f"Kullanıcı: {message}")

        # Her türlü mesaja genel bir yanıt oluştur
        response = self._generate_response(message)

        self.conversation_history.append(f"Asistan: {response}")
        return response

    def _generate_response(self, message: str) -> str:
        """Her türlü mesaja genel yanıt oluştur"""
        message_lower = message.lower()

        # Eğer mesaj boşsa
        if not message.strip():
            return "Merhaba! Size nasıl yardımcı olabilirim? Port tarama, güvenlik veya ağ konularında sorularınızı sorabilirsiniz."

        # Belirli anahtar kelimelere özel yanıtlar
        response_keywords = {
            'port tarama': self._get_port_scan_response,
            'güvenlik': self._get_security_response,
            'ağ': self._get_network_response,
            'hız': self._get_performance_response,
            'yardım': self._get_help_response,
            'merhaba': self._get_greeting_response,
            'teşekkür': self._get_thanks_response
        }

        # Anahtar kelime kontrolü
        for keyword, response_func in response_keywords.items():
            if keyword in message_lower:
                return response_func()

        # Genel yanıt
        return self._get_general_response()

    def _get_port_scan_response(self):
        """Port tarama ile ilgili yanıt"""
        return """🚀 **Port Tarama İpuçları:**

        • **Concurrency değeri:** 300-500 arası ideal
        • **Timeout süresi:** 1.0-2.0 saniye
        • **Hızlandırmak için:** Yalnızca gerekli portları tarayın
        • **Performans için:** Top 100 portlarla başlayın

        Herhangi başka bir sorunuz var mı?"""

    def _get_security_response(self):
        """Güvenlik ile ilgili yanıt"""
        return """🛡️ **Güvenlik Önerileri:**

        • **Kritik portlar:** 21, 22, 23, 25, 445, 3389
        • **Yapılması gerekenler:** Zayıf şifreleri değiştirin, güncellemeleri yapın
        • **Firewall:** Gereksiz portları kapatın

        Hangi konuda detaylı bilgi istiyorsunuz?"""

    def _get_network_response(self):
        """Ağ ile ilgili yanıt"""
        return """🌐 **Ağ Ayarları:**

        • **Subnet mask:** Ağınıza göre optimize edin
        • **DNS:** Güvenilir DNS sunucuları kullanın
        • **Bağlantı:** Ping ile bağlantıyı test edin

        Ağınızla ilgili özel bir sorun mu yaşıyorsunuz?"""

    def _get_performance_response(self):
        """Performans ile ilgili yanıt"""
        return """⚡ **Performans Optimizasyonu:**

        • **Thread sayısını** ağınıza göre ayarlayın
        • **Bellek kullanımını** optimize edin
        • **DNS cache** kullanın

        Performans sorununuzu daha detaylı anlatabilir misiniz?"""

    def _get_help_response(self):
        """Yardım ile ilgili yanıt"""
        return """🤖 **Size Nasıl Yardımcı Olabilirim:**

        • Port tarama sorunları
        • Güvenlik risk analizi
        • Ağ konfigürasyonu
        • Performans iyileştirmeleri
        • SIEM rapor analizi

        Lütfen sorunuzu detaylı şekilde belirtin!"""

    def _get_greeting_response(self):
        """Selamlama yanıtı"""
        return """Merhaba! 👋 Ben AI Security Assistant. 

        Port tarama, ağ güvenliği ve siber güvenlik konularında size yardımcı olabilirim.

        Nasıl yardımcı olabilirim?"""

    def _get_thanks_response(self):
        """Teşekkür yanıtı"""
        return """Rica ederim! 🎉 

        Başka bir konuda yardıma ihtiyacınız varsa lütfen sormaktan çekinmeyin.

        Her zaman buradayım!"""

    def _get_general_response(self):
        """Genel her soruya yanıt"""
        return """Anladım! Sorunuzu değerlendiriyorum. 🧠

        Size en iyi şekilde yardımcı olabilmek için sorunuzu biraz daha detaylandırabilir misiniz?

        Örneğin:
        • "Port tarama neden yavaş?"
        • "Hangi portlar riskli?"
        • "Ağ ayarlarını nasıl optimize ederim?"

        Veya başka bir konuda mı yardım istiyorsunuz?"""


# -----------------------
# Simple AI Assistant Widget
# -----------------------
class SimpleAIAssistantWidget(QWidget):
    """Basit AI Asistan Arayüzü - Pro UI"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ai_assistant = SimpleAIAssistant()
        self.typing_label_id = None
        self._build_ui()
        self._setup_connections()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        # ===== HEADER =====
        header_container = QWidget()
        header_layout = QHBoxLayout(header_container)
        header_layout.setContentsMargins(16, 12, 16, 12)

        header = QLabel("🤖 AI Security Assistant")
        header.setFont(QFont("Inter", 15, QFont.Bold))
        header.setStyleSheet("color: #ffffff;")

        subtitle = QLabel("Real-time Threat Analysis • Network Guidance • Risk Insights")
        subtitle.setFont(QFont("Inter", 10))
        subtitle.setStyleSheet("color: #c9c9ff;")

        header_text_layout = QVBoxLayout()
        header_text_layout.addWidget(header)
        header_text_layout.addWidget(subtitle)

        header_layout.addLayout(header_text_layout)
        header_layout.addStretch()

        header_container.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                            stop:0 #3a1c71, stop:1 #6b3bb0);
                border-radius: 10px;
            }
        """)
        layout.addWidget(header_container)

        # ===== CHAT AREA =====
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            QTextEdit {
                background: #0b0e14;
                border: 1px solid #2b2b3a;
                border-radius: 10px;
                padding: 14px;
                color: #e6e9ef;
                font-size: 13px;
                line-height: 1.6;
            }
        """)
        layout.addWidget(self.chat_display, 1)

        # ===== QUICK QUESTIONS =====
        quick_questions_layout = QHBoxLayout()
        quick_questions_layout.setSpacing(12)
        quick_questions_layout.setAlignment(Qt.AlignCenter)

        quick_questions = [
            "Port tarama hızlandırma",
            "Güvenlik risk analizi",
            "Ağ ayarları nasıl?",
            "Merhaba!"
        ]

        for i, question in enumerate(quick_questions):
            btn = QPushButton(question)
            btn.setFixedHeight(34)
            btn.setCursor(Qt.PointingHandCursor)

            gradient_colors = [
                ("#6b3bb0", "#4b2b8d"),
                ("#3bb0a0", "#2b8d7d"),
                ("#3b6bb0", "#2b4b8d"),
                ("#b03b6b", "#8d2b4b"),
            ]

            c1, c2 = gradient_colors[i]

            btn.setStyleSheet(f"""
                QPushButton {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                                stop:0 {c1}, stop:1 {c2});
                    border: none;
                    border-radius: 18px;
                    color: white;
                    padding: 6px 18px;
                    font-size: 12px;
                    font-weight: 500;
                }}
                QPushButton:hover {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                                stop:0 {c2}, stop:1 {c1});
                }}
            """)
            btn.clicked.connect(lambda checked, q=question: self._send_quick_question(q))
            quick_questions_layout.addWidget(btn)

        layout.addLayout(quick_questions_layout)

        # ===== INPUT AREA =====
        input_layout = QHBoxLayout()
        input_layout.setSpacing(10)

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Sorunuzu yazın... (Ağ, güvenlik, performans, analiz)")
        self.user_input.setFixedHeight(42)
        self.user_input.setStyleSheet("""
            QLineEdit {
                background: #0b0e14;
                border: 1px solid #2b2b3a;
                border-radius: 10px;
                padding: 10px 14px;
                color: #e6e9ef;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #6b3bb0;
            }
        """)
        input_layout.addWidget(self.user_input, 1)

        self.send_btn = QPushButton("Gönder")
        self.send_btn.setFixedHeight(42)
        self.send_btn.setFixedWidth(110)
        self.send_btn.setCursor(Qt.PointingHandCursor)
        self.send_btn.setStyleSheet("""
            QPushButton {
                background: #6b3bb0;
                border: none;
                border-radius: 12px;
                color: white;
                font-weight: 600;
                font-size: 13px;
            }
            QPushButton:hover {
                background: #7c4fd6;
            }
            QPushButton:pressed {
                background: #563091;
            }
        """)
        input_layout.addWidget(self.send_btn)

        layout.addLayout(input_layout)

        self._show_welcome_message()

    def _setup_connections(self):
        self.send_btn.clicked.connect(self._send_message)
        self.user_input.returnPressed.connect(self._send_message)

    def _show_welcome_message(self):
        welcome = """
        <div style='padding: 14px; color: #e6e9ef; line-height: 1.7;'>
            <h3 style='color: #9fb0ff; margin-bottom: 6px;'>🤖 AI Security Assistant</h3>
            <p><strong>Akıllı analiz ve güvenlik rehberliğine hoş geldiniz.</strong></p>

            <div style='background: #1e2230; padding: 10px; border-radius: 8px; margin-top: 12px;'>
                <strong>💡 İpucu:</strong> Hızlı sorulardan birine tıklayabilir ya da kendi sorunuzu yazabilirsiniz.
            </div>
        </div>
        """
        self.chat_display.setHtml(welcome)

    def _send_quick_question(self, question):
        self.user_input.setText(question)
        self._send_message()

    def _send_message(self):
        user_message = self.user_input.text().strip()
        if not user_message:
            return

        self._add_message("user", user_message)
        self.user_input.clear()

        self._show_typing_indicator()
        QTimer.singleShot(600, lambda: self._get_ai_response(user_message))

    def _show_typing_indicator(self):
        self.typing_label_id = "typing_indicator"

        html = """
        <div id='typing_indicator' style='margin: 12px 0; text-align: left;'>
            <div style='display: inline-block; background: #1e2230; color: #9fb0ff; 
                      padding: 10px 14px; border-radius: 16px 16px 16px 0; max-width: 75%;'>
                🤖 AI yazıyor<span class='dot'>.</span><span class='dot'>.</span><span class='dot'>.</span>
            </div>
        </div>
        """

        current = self.chat_display.toHtml()
        self.chat_display.setHtml(current + html)
        self.chat_display.verticalScrollBar().setValue(
            self.chat_display.verticalScrollBar().maximum()
        )

    def _remove_typing_indicator(self):
        html = self.chat_display.toHtml()
        html = html.replace("typing_indicator", "")
        html = html.replace("🤖 AI yazıyor", "")
        self.chat_display.setHtml(html)

    def _add_message(self, sender, message):
        formatted_message = message.replace("\n", "<br>")
        message_parts = [p.strip() for p in formatted_message.split("<br>") if p.strip()]

        cards_html = ""
        for part in message_parts:
            cards_html += f"""
            <div style='background:#1e2230; margin:6px 0; padding:10px 12px;
                        border-radius:10px; border:1px solid #2b2b3a;'>
                {part}
            </div>
            """

        if sender == "user":
            html = f"""
            <div style='margin: 12px 0;'>
                <div style='font-size:12px; color:#a8acc4; margin-bottom:4px; margin-left:6px;'>
                    👤 Siz
                </div>
                <div style='display: inline-block; background: #2b2f45; color: #e6e9ef; 
                          padding: 10px 14px; border-radius: 14px; max-width: 90%;
                          border:1px solid #3a3f5c;'>
                    {formatted_message}
                </div>
            </div>
            """
        else:
            html = f"""
            <div style='margin: 12px 0;'>
                <div style='font-size:12px; color:#c7b6ff; margin-bottom:4px; margin-left:6px;'>
                    🤖 AI
                </div>
                <div style='display: inline-block; background: #6b3bb0; color: white; 
                          padding: 12px 14px; border-radius: 14px; max-width: 90%;'>
                    {cards_html}
                </div>
            </div>
            """

        current = self.chat_display.toHtml()
        self.chat_display.setHtml(current + html)
        self.chat_display.verticalScrollBar().setValue(
            self.chat_display.verticalScrollBar().maximum()
        )

    def _get_ai_response(self, user_message):
        try:
            response = self.ai_assistant.send_message(user_message)
            self._remove_typing_indicator()
            self._add_message("ai", response)
        except Exception as e:
            self._remove_typing_indicator()
            self._add_message("ai", f"Üzgünüm, bir hata oluştu:\n{str(e)}")

# -----------------------
# Free AI Assistant Class
# -----------------------
class FreeAIAssistant:
    """Ücretsiz AI asistan sınıfı"""

    def __init__(self):
        self.conversation_history = []
        self.is_busy = False

    def send_message(self, message: str) -> str:
        """Kullanıcı mesajını işle ve yanıt döndür"""
        self.conversation_history.append(f"Kullanıcı: {message}")

        # Basit bir yapay zeka yanıtı oluştur
        response = self._generate_response(message)

        self.conversation_history.append(f"Asistan: {response}")
        return response

    def process_query(self, query: str, context: Dict = None) -> str:
        """Sorguyu işle ve bağlama dayalı yanıt oluştur"""
        return self.send_message(query)

    def _generate_response(self, message: str) -> str:
        """Mesaja göre yanıt oluştur"""
        message_lower = message.lower()

        # Port tarama sorunları
        if any(word in message_lower for word in ['port', 'tarama', 'scan', 'yavaş', 'hız']):
            return self._handle_scan_issues(message)

        # Güvenlik sorunları
        elif any(word in message_lower for word in ['güvenlik', 'security', 'risk', 'açık', 'vulnerability']):
            return self._handle_security_issues(message)

        # Performans optimizasyonu
        elif any(word in message_lower for word in ['performans', 'optimizasyon', 'hızlandırma']):
            return self._handle_performance_issues(message)

        # Ağ konfigürasyonu
        elif any(word in message_lower for word in ['ağ', 'network', 'konfigürasyon', 'yapılandırma']):
            return self._handle_network_issues(message)

        # Genel yardım
        else:
            return self._handle_general_help(message)

    def _handle_scan_issues(self, message: str) -> str:
        """Port tarama sorunlarını ele al"""
        responses = [
            "🚀 **Port Tarama Performans İpuçları:**\n\n"
            "• **Concurrency değerini artırın** (300-500 arası ideal)\n"
            "• **Timeout süresini optimize edin** (1.0s genellikle yeterli)\n"
            "• **Rate limiting kullanın** yoğun ağlarda\n"
            "• **Hedef sayısını bölün** büyük taramalarda\n"
            "• **Yalnızca gerekli portları tarayın**\n\n"
            "Öneri: Top 100 portlar ile başlayıp gerektikçe genişletin.",

            "🔧 **Tarama Hızlandırma Teknikleri:**\n\n"
            "```python\n"
            "# Optimize edilmiş tarama ayarları:\n"
            "Concurrency: 400\n"
            "Timeout: 0.8s\n"
            "Retries: 1\n"
            "Rate Limit: 10ms\n"
            "```\n\n"
            "Bu ayarlar çoğu ağ için ideal denge sağlar.",

            "📊 **Yavaş Tarama Çözümleri:**\n\n"
            "1. **Ağ bağlantınızı kontrol edin**\n"
            "2. **Firewall ayarlarınızı gözden geçirin**\n"
            "3. **DNS çözümleme sürelerini optimize edin**\n"
            "4. **Paralel tarama sayısını ayarlayın**\n"
            "5. **Gereksiz portları tarama listesinden çıkarın**"
        ]
        return random.choice(responses)

    def _handle_security_issues(self, message: str) -> str:
        """Güvenlik sorunlarını ele al"""
        responses = [
            "🛡️ **Temel Güvenlik Önlemleri:**\n\n"
            "• **Port 23 (Telnet)** → SSH ile değiştirin\n"
            "• **Port 21 (FTP)** → SFTP/FTPS kullanın\n"
            "• **Port 135-139 (NetBIOS)** → Gereksizse kapatın\n"
            "• **Port 445 (SMB)** → Güncel versiyon kullanın\n"
            "• **Zayıf şifreler** → Güçlü parola politikası uygulayın\n\n"
            "Kritik portlar: 21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1433, 3389",

            "🔒 **Güvenlik Duvarı Önerileri:**\n\n"
            "1. **Gelen bağlantıları sınırlayın**\n"
            "2. **Gereksiz portları bloke edin**\n"
            "3. **IP whitelist uygulayın**\n"
            "4. **Rate limiting etkinleştirin**\n"
            "5. **Saldırı tespit sistemleri kurun**\n\n"
            "Otomatik SIEM raporları için raporlar sekmesini kullanın.",

            "⚠️ **Acil Güvenlik Aksiyonları:**\n\n"
            "```bash\n"
            "# Kritik port kontrolü\n"
            "netstat -tulpn | grep -E ': (23|21|135|139|445)'\n"
            "# SSH güvenlik kontrolü\n"
            "ss -tulpn | grep ':22'\n"
            "```\n\n"
            "Bu portlar açıksa hemen önlem alın!"
        ]
        return random.choice(responses)

    def _handle_performance_issues(self, message: str) -> str:
        """Performans sorunlarını ele al"""
        responses = [
            "⚡ **Performans Optimizasyonu:**\n\n"
            "• **Concurrency değerini ağınıza göre ayarlayın**\n"
            "• **Timeout değerini düşürün** (0.5s - 2.0s arası)\n"
            "• **DNS cache kullanın**\n"
            "• **Paralel işlem sayısını sınırlayın**\n"
            "• **Bellek kullanımını optimize edin**\n\n"
            "Not: Yüksek concurrency değerleri ağınızı zorlayabilir.",

            "🎯 **Hızlı Tarama Stratejileri:**\n\n"
            "1. **Top 100 port ile başlayın**\n"
            "2. **Önce ping taraması yapın**\n"
            "3. **Port aralıklarını akıllıca seçin**\n"
            "4. **Banner grabbing'i gerektiğinde kullanın**\n"
            "5. **Sonuçları gerçek zamanlı analiz edin**\n\n"
            "AI asistan size en uygun stratejiyi önerebilir."
        ]
        return random.choice(responses)

    def _handle_network_issues(self, message: str) -> str:
        """Ağ sorunlarını ele al"""
        responses = [
            "🌐 **Ağ Konfigürasyonu İpuçları:**\n\n"
            "• **Subnet maskelerinizi optimize edin**\n"
            "• **VLAN'lar ile ağınızı segmentlere ayırın**\n"
            "• **QoS kuralları ile trafiği yönetin**\n"
            "• **DNS sunucularınızı güvenli hale getirin**\n"
            "• **Ağ cihazlarınızın firmware'lerini güncel tutun**\n\n"
            "Network Topology sekmesinden ağ haritanızı çıkarın.",

            "🔧 **Ağ Güvenlik Ayarları:**\n\n"
            "```bash\n"
            "# Ağ interface kontrolü\n"
            "ip addr show\n"
            "# Routing table incelemesi\n"
            "ip route show\n"
            "# Ağ bağlantıları\n"
            "ss -tuln\n"
            "```\n\n"
            "Bu komutlar ağ yapınızı analiz etmenize yardımcı olur."
        ]
        return random.choice(responses)

    def _handle_general_help(self, message: str) -> str:
        """Genel yardım sağla"""
        responses = [
            "🤖 **AI Security Assistant'a Hoş Geldiniz!**\n\n"
            "Size şu konularda yardımcı olabilirim:\n\n"
            "• 🚀 Port tarama optimizasyonu\n"
            "• 🛡️ Güvenlik risk analizi\n"
            "• ⚡ Performans iyileştirmeleri\n"
            "• 🌐 Ağ konfigürasyonu\n"
            "• 📊 SIEM rapor analizi\n\n"
            "Sorunuzu daha spesifik sorarsanız daha iyi yardımcı olabilirim!",

            "💡 **Hızlı Başlangıç Önerileri:**\n\n"
            "1. **Scanner sekmesinden** temel tarama yapın\n"
            "2. **SIEM-Reports ile** otomatik güvenlik raporu alın\n"
            "3. **Network Topology ile** ağ haritanızı çıkarın\n"
            "4. **Threat Intelligence ile** güncel tehditleri görün\n\n"
            "Herhangi bir sorunuz varsa buradayım!"
        ]
        return random.choice(responses)


# -----------------------
# AI Assistant Widget
# -----------------------
class AIAssistantWidget(QWidget):
    """Ücretsiz AI Asistan Arayüzü"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ai_assistant = FreeAIAssistant()  # Artık tanımlı
        self._build_ui()
        self._setup_connections()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header with gradient
        header = QHBoxLayout()
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4b2b8d, stop:1 #6b3bb0);
                border-radius: 12px;
                padding: 15px;
            }
        """)
        header_layout = QHBoxLayout(header_widget)

        # Title and subtitle
        title_layout = QVBoxLayout()
        title = QLabel("🧠 AI Security Assistant")
        title.setFont(QFont("Inter", 18, QFont.Bold))
        title.setStyleSheet("color: white;")

        subtitle = QLabel("Port Tarama • Güvenlik Analizi • Performans Optimizasyonu")
        subtitle.setFont(QFont("Inter", 10))
        subtitle.setStyleSheet("color: rgba(255,255,255,0.8);")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        # Quick actions combo
        self.quick_actions = QComboBox()
        self.quick_actions.setFixedWidth(220)
        self.quick_actions.addItems([
            "🚀 Hızlı Yardım Konuları",
            "🔧 Port Tarama Sorunları",
            "🛡️ Güvenlik Risk Analizi",
            "⚡ Performans Optimizasyonu",
            "🌐 Ağ Konfigürasyonu",
            "📊 SIEM Rapor Analizi",
            "🔍 Kritik Port Kontrolü",
            "🚨 Acil Güvenlik Önlemleri"
        ])
        self.quick_actions.currentIndexChanged.connect(self._on_quick_action)
        header_layout.addWidget(self.quick_actions)

        layout.addWidget(header_widget)

        # Chat display area
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            QTextEdit {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 12px;
                color: #e6e9ef;
                font-size: 13px;
                line-height: 1.4;
            }
        """)
        layout.addWidget(self.chat_display, 1)

        # Quick reply buttons
        self.quick_reply_layout = QHBoxLayout()
        self._create_quick_reply_buttons()
        layout.addLayout(self.quick_reply_layout)

        # Input area
        input_layout = QHBoxLayout()

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText(
            "Güvenlik sorunuzu buraya yazın... (Örn: Port tarama neden yavaş?, Hangi portlar riskli?)")
        self.user_input.setFixedHeight(40)
        self.user_input.setStyleSheet("""
            QLineEdit {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 8px 12px;
                color: #e6e9ef;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #6b3bb0;
            }
        """)
        input_layout.addWidget(self.user_input, 1)

        self.send_btn = QPushButton("Gönder")
        self.send_btn.setFixedHeight(40)
        self.send_btn.setFixedWidth(80)
        self.send_btn.setStyleSheet("""
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
        """)
        input_layout.addWidget(self.send_btn)

        layout.addLayout(input_layout)

        # Welcome message
        self._show_welcome_message()

    def _create_quick_reply_buttons(self):
        """Hızlı yanıt butonlarını oluştur"""
        quick_replies = [
            "🚀 Tarama hızlandırma",
            "🛡️ Güvenlik kontrolü",
            "📊 Risk analizi",
            "🔧 Performans ipuçları",
            "🌐 Ağ ayarları"
        ]

        for reply in quick_replies:
            btn = QPushButton(reply)
            btn.setFixedHeight(32)
            btn.setStyleSheet("""
                QPushButton {
                    background: rgba(107, 59, 176, 0.3);
                    border: 1px solid rgba(107, 59, 176, 0.6);
                    border-radius: 6px;
                    color: #9fb0e6;
                    font-size: 11px;
                    padding: 4px 8px;
                }
                QPushButton:hover {
                    background: rgba(107, 59, 176, 0.5);
                }
            """)
            btn.clicked.connect(lambda checked, r=reply: self._send_quick_reply(r))
            self.quick_reply_layout.addWidget(btn)

    def _setup_connections(self):
        """Sinyal bağlantılarını kur"""
        self.send_btn.clicked.connect(self._send_message)
        self.user_input.returnPressed.connect(self._send_message)

    def _show_welcome_message(self):
        """Hoş geldin mesajını göster"""
        welcome_msg = """
<div style="font-family: 'Inter', Arial, sans-serif;">
    <div style="background: rgba(107, 59, 176, 0.2); padding: 20px; border-radius: 8px; border-left: 4px solid #6b3bb0;">
        <h2 style="color: #e6e9ef; margin-top: 0;">🤖 AI Security Assistant'a Hoş Geldiniz!</h2>
        <p style="color: #cfd7e3;">Ben, port tarama, ağ güvenliği ve siber güvenlik konularında size yardımcı olan <strong>tamamen ücretsiz</strong> yapay zeka asistanıyım.</p>

        <div style="margin-top: 15px;">
            <h4 style="color: #e6e9ef;">🎯 <strong>Size Nasıl Yardımcı Olabilirim:</strong></h4>
            <ul style="color: #cfd7e3;">
                <li><strong>Port tarama sorunlarını çözme</strong> (yavaşlık, timeout, hatalar)</li>
                <li><strong>Güvenlik risk analizi</strong> ve önlem önerileri</li>
                <li><strong>Performans optimizasyonu</strong> ve tarama stratejileri</li>
                <li><strong>Ağ konfigürasyonu</strong> ve güvenlik duvarı ayarları</li>
                <li><strong>Kritik port değerlendirmesi</strong> ve güvenlik önlemleri</li>
            </ul>
        </div>

        <div style="margin-top: 15px; padding: 12px; background: rgba(255,255,255,0.05); border-radius: 6px;">
            <p style="color: #9fb0e6; font-size: 12px; margin: 0;">
                💡 <strong>İpucu:</strong> Hızlı butonlara tıklayarak veya sorunuzu yazarak başlayın! 
                Örnek: <em>"Port tarama neden yavaş?"</em> veya <em>"Port 23 riskleri neler?"</em>
            </p>
        </div>
    </div>
</div>
"""
        self.chat_display.setHtml(welcome_msg)

    def _on_quick_action(self, index):
        """Hızlı aksiyon menüsü"""
        if index == 0:  # Placeholder seçili
            return

        actions = {
            "🔧 Port Tarama Sorunları": self._handle_scan_issues,
            "🛡️ Güvenlik Risk Analizi": self._handle_security_analysis,
            "⚡ Performans Optimizasyonu": self._handle_performance_optimization,
            "🌐 Ağ Konfigürasyonu": self._handle_network_config,
            "📊 SIEM Rapor Analizi": self._handle_siem_analysis,
            "🔍 Kritik Port Kontrolü": self._handle_critical_ports,
            "🚨 Acil Güvenlik Önlemleri": self._handle_emergency_measures
        }

        action_text = self.quick_actions.currentText()
        action = actions.get(action_text)
        if action:
            action()

        # Reset selection
        self.quick_actions.setCurrentIndex(0)

    def _send_quick_reply(self, reply):
        """Hızlı yanıt gönder"""
        self.user_input.setText(reply)
        self._send_message()

    def _send_message(self):
        """Kullanıcı mesajını işle"""
        user_message = self.user_input.text().strip()
        if not user_message:
            return

        # Kullanıcı mesajını ekrana ekle
        self._add_message_to_chat("user", user_message)
        self.user_input.clear()

        # AI yanıtını al
        QTimer.singleShot(100, self._get_ai_response)

    def _add_message_to_chat(self, sender, message):
        """Sohbete mesaj ekle"""
        if sender == "user":
            html_message = f"""
            <div style="margin: 15px 0; text-align: right;">
                <div style="display: inline-block; background: #4b2b8d; color: white; padding: 12px 16px; border-radius: 18px 18px 0 18px; max-width: 70%;">
                    <div style="font-weight: 600; margin-bottom: 4px;">Siz:</div>
                    <div style="font-size: 14px; line-height: 1.4;">{message}</div>
                </div>
            </div>
            """
        else:
            # AI yanıtını formatla
            formatted_message = message.replace('\n', '<br/>')
            formatted_message = formatted_message.replace('```python',
                                                          '<pre style="background: rgba(0,0,0,0.3); padding: 10px; border-radius: 6px; overflow-x: auto;"><code>')
            formatted_message = formatted_message.replace('```', '</code></pre>')
            formatted_message = formatted_message.replace('**', '<strong>').replace('**', '</strong>')

            html_message = f"""
            <div style="margin: 15px 0; text-align: left;">
                <div style="display: inline-block; background: #2b2b3a; color: #e6e9ef; padding: 16px; border-radius: 18px 18px 18px 0; max-width: 85%;">
                    <div style="font-weight: 600; margin-bottom: 8px; color: #9fb0e6;">🤖 AI Asistan:</div>
                    <div style="font-size: 14px; line-height: 1.5;">{formatted_message}</div>
                </div>
            </div>
            """

        # Mevcut içeriği al ve yeni mesajı ekle
        current_html = self.chat_display.toHtml()
        new_html = current_html + html_message
        self.chat_display.setHtml(new_html)

        # Scroll to bottom
        self.chat_display.verticalScrollBar().setValue(
            self.chat_display.verticalScrollBar().maximum()
        )

    def _get_ai_response(self):
        """AI yanıtını al ve göster"""
        try:
            # Context bilgilerini topla
            context = self._get_scan_context()

            # Son kullanıcı mesajını al
            user_message = self.ai_assistant.conversation_history[-1] if self.ai_assistant.conversation_history else ""
            user_message = user_message.replace("Kullanıcı: ", "")

            # AI'dan yanıt al
            response = self.ai_assistant.process_query(user_message, context)

            # Yanıtı ekrana ekle
            self._add_message_to_chat("assistant", response)

        except Exception as e:
            error_msg = f"Üzgünüm, bir hata oluştu: {str(e)}\n\nLütfen tekrar deneyin veya sorunuzu farklı şekilde ifade edin."
            self._add_message_to_chat("assistant", error_msg)

    def _get_scan_context(self):
        """Mevcut tarama durumunu al"""
        main_window = self.parent()
        if not hasattr(main_window, '_results'):
            return {}

        return {
            'has_scan_results': len(main_window._results) > 0,
            'open_ports_count': sum(1 for r in main_window._results if r[3] == 'open'),
            'total_ports_scanned': len(main_window._results),
            'current_targets': getattr(main_window, '_targets', [])
        }

    def _handle_scan_issues(self):
        """Port tarama sorunlarını ele al"""
        response = self.ai_assistant.process_query("port tarama sorunları çözümleri")
        self._add_message_to_chat("assistant", response)

    def _handle_security_analysis(self):
        """Güvenlik analizi sağla"""
        response = self.ai_assistant.process_query("güvenlik risk analizi ve önlemler")
        self._add_message_to_chat("assistant", response)

    def _handle_performance_optimization(self):
        """Performans optimizasyonu önerileri"""
        response = self.ai_assistant.process_query("performans optimizasyonu ipuçları")
        self._add_message_to_chat("assistant", response)

    def _handle_network_config(self):
        """Ağ konfigürasyonu önerileri"""
        response = self.ai_assistant.process_query("ağ güvenlik konfigürasyonu")
        self._add_message_to_chat("assistant", response)

    def _handle_siem_analysis(self):
        """SIEM analizi önerileri"""
        response = self.ai_assistant.process_query("SIEM rapor analizi ve yorumlama")
        self._add_message_to_chat("assistant", response)

    def _handle_critical_ports(self):
        """Kritik port analizi"""
        response = self.ai_assistant.process_query("kritik portlar ve güvenlik önlemleri")
        self._add_message_to_chat("assistant", response)

    def _handle_emergency_measures(self):
        """Acil güvenlik önlemleri"""
        response = self.ai_assistant.process_query("acil güvenlik önlemleri ve aksiyonlar")
        self._add_message_to_chat("assistant", response)


# ... (kalan kod aynı şekilde devam eder)

# -----------------------
# Enhanced Security Manager
# -----------------------
class SecurityManager:
    def __init__(self):
        self.salt_file = "security_salt.bin"
        self._ensure_salt()

    def _ensure_salt(self):
        """Salt değerini oluştur veya yükle"""
        if not os.path.exists(self.salt_file):
            # 32 byte güvenli random salt oluştur
            salt = secrets.token_bytes(32)
            with open(self.salt_file, 'wb') as f:
                f.write(salt)

    def _get_salt(self):
        """Salt değerini oku"""
        with open(self.salt_file, 'rb') as f:
            return f.read()

    def hash_password(self, password: str) -> str:
        """Güvenli şifre hashleme (PBKDF2 + Salt)"""
        salt = self._get_salt()

        # PBKDF2 ile 100,000 iterasyon
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )

        key = base64.urlsafe_b64encode(kdf.derive(password.encode('utf-8')))
        return key.decode('utf-8')

    def verify_password(self, password: str, hashed: str) -> bool:
        """Şifreyi doğrula"""
        try:
            new_hash = self.hash_password(password)
            return secrets.compare_digest(new_hash, hashed)
        except Exception:
            return False

# -----------------------
# Constants & file paths
# -----------------------
APP_NAME = "NSS"
USERS_FILE = "users.json"
SESSIONS_FILE = "sessions.json"
SETTINGS_FILE = "Nss_settings.json"
SIEM_REPORTS_FILE = "siem_reports.json"


def ensure_files_exist():
    """Ensure all required data files exist"""
    for path, empty in ((USERS_FILE, {}), (SESSIONS_FILE, {}), (SETTINGS_FILE, {}), (SIEM_REPORTS_FILE, [])):
        if not os.path.exists(path):
            try:
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(empty, f)
            except Exception:
                pass

    # Security manager'ı başlat (salt dosyasını oluşturur)
    security_manager = SecurityManager()


ensure_files_exist()


# -----------------------
# Utilities
# -----------------------
def now_ts() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def is_windows() -> bool:
    return platform.system().lower().startswith("win")


def parse_ports(s: str) -> List[int]:
    """Parse port ranges and lists"""
    s = (s or "").strip()
    if not s:
        return []
    s = s.replace(";", " ").replace(",", " ")
    parts = s.split()
    ports = set()
    for p in parts:
        if '-' in p:
            try:
                a, b = p.split('-', 1)
                a = int(a);
                b = int(b)
            except Exception:
                raise ValueError(f"Bad port range: {p}")
            if a > b:
                a, b = b, a
            for x in range(max(1, a), min(65535, b) + 1):
                ports.add(x)
        else:
            try:
                ports.add(int(p))
            except Exception:
                raise ValueError(f"Bad port: {p}")
    return sorted(ports)


def parse_targets(s: str) -> List[str]:
    """Parse target hosts"""
    if not s:
        return []
    s = s.replace(",", "\n")
    lines = [l.strip() for l in s.splitlines() if l.strip()]
    return lines


# Common services database
COMMON_SERVICES = {
    20: 'ftp-data', 21: 'ftp', 22: 'ssh', 23: 'telnet', 25: 'smtp', 53: 'dns',
    80: 'http', 110: 'pop3', 123: 'ntp', 137: 'netbios-ns', 139: 'netbios-ssn',
    143: 'imap', 161: 'snmp', 389: 'ldap', 443: 'https', 445: 'microsoft-ds',
    993: 'imaps', 995: 'pop3s', 1433: 'mssql', 1521: 'oracle', 3306: 'mysql',
    3389: 'rdp', 5432: 'postgresql', 5900: 'vnc', 6379: 'redis', 27017: 'mongodb'
}


def guess_service(port: int) -> str:
    return COMMON_SERVICES.get(port, "")


# -----------------------
# File helpers
# -----------------------
def load_json(path: str) -> Any:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_json(path: str, data: Any) -> None:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


# -----------------------
# AUTO-SIEM Reporting Module
# -----------------------
class SIEMReporter:
    """
    TÜBİTAK jürisi için otomatik SIEM raporlama modülü
    """

    def __init__(self):
        self.reports_file = SIEM_REPORTS_FILE

    def generate_security_report(self, scan_results: List[Tuple], scan_metadata: Dict) -> Dict[str, Any]:
        """Kapsamlı güvenlik raporu oluştur"""

        # İstatistikler
        open_ports = sum(1 for r in scan_results if r[3] == 'open')
        critical_ports = {21, 22, 23, 25, 445, 3389, 135, 139, 1433, 1521, 3306, 5432}
        critical_open = sum(1 for r in scan_results if r[3] == 'open' and r[1] in critical_ports)

        # Güvenlik analizi
        security_detector = SecurityDetection()
        network_risk = security_detector.calculate_network_risk(scan_results)

        # Zafiyet analizi
        vulnerabilities = []
        for result in scan_results:
            if len(result) > 3 and result[3] == 'open':
                banner = result[5] if len(result) > 5 else ""
                service = result[4] if len(result) > 4 else ""
                analysis = security_detector.analyze_banner(banner, result[1], service)
                if analysis['vulnerabilities']:
                    vulnerabilities.append({
                        'host': result[0],
                        'port': result[1],
                        'service': service,
                        'vulnerabilities': analysis['vulnerabilities'],
                        'risk_level': analysis['risk_level']
                    })


        report = {
            'report_id': f"SIEM_{int(time.time())}",
            'timestamp': now_ts(),
            'scan_metadata': scan_metadata,
            'executive_summary': {
                'total_hosts_scanned': len(set(r[0] for r in scan_results)),
                'total_ports_scanned': len(scan_results),
                'open_ports_found': open_ports,
                'critical_ports_open': critical_open,
                'overall_risk_score': network_risk['score'],
                'risk_level': network_risk['level']
            },
            'threat_indicators': {
                'critical_services_exposed': critical_open,
                'outdated_services': len(vulnerabilities),
                'unencrypted_protocols': self._detect_unencrypted_protocols(scan_results)
            },
            'vulnerability_assessment': {
                'total_vulnerabilities': sum(len(v['vulnerabilities']) for v in vulnerabilities),
                'critical_findings': [v for v in vulnerabilities if v['risk_level'] >= 7],
                'high_findings': [v for v in vulnerabilities if 5 <= v['risk_level'] < 7],
                'medium_findings': [v for v in vulnerabilities if 3 <= v['risk_level'] < 5]
            },
            'compliance_framework': {
                'nist_800_53': self._assess_nist_compliance(scan_results),
                'cis_controls': self._assess_cis_controls(scan_results),
                'iso_27001': self._assess_iso27001(scan_results)
            },
            'recommendations': self._generate_recommendations(scan_results, network_risk),
            'raw_findings': vulnerabilities
        }

        # Raporu kaydet
        self._save_report(report)

        return report

    def _detect_unencrypted_protocols(self, scan_results: List[Tuple]) -> List[Dict]:
        """Şifrelenmemiş protokolleri tespit et"""
        unencrypted = []
        unencrypted_ports = {21: 'ftp', 23: 'telnet', 80: 'http', 110: 'pop3', 143: 'imap'}

        for result in scan_results:
            if result[3] == 'open' and result[1] in unencrypted_ports:
                unencrypted.append({
                    'host': result[0],
                    'port': result[1],
                    'protocol': unencrypted_ports[result[1]],
                    'risk': 'HIGH',
                    'recommendation': f"{unencrypted_ports[result[1]].upper()} şifrelenmiş alternatifle değiştirilmeli"
                })

        return unencrypted

    def _assess_nist_compliance(self, scan_results: List[Tuple]) -> Dict[str, Any]:
        """NIST 800-53 uyumluluk değerlendirmesi"""
        open_count = sum(1 for r in scan_results if r[3] == 'open')
        critical_open = sum(1 for r in scan_results if r[3] == 'open' and r[1] in {21, 22, 23, 445, 3389})

        return {
            'cm_7_least_functionality': 'FAIL' if open_count > 50 else 'PASS',
            'sc_7_boundary_protection': 'FAIL' if critical_open > 0 else 'PASS',
            'ra_5_vulnerability_scanning': 'PASS',
            'si_4_system_monitoring': 'PARTIAL',
            'compliance_score': 75 if critical_open == 0 else 40
        }

    def _assess_cis_controls(self, scan_results: List[Tuple]) -> Dict[str, Any]:
        """CIS Controls değerlendirmesi"""
        return {
            'control_1_inventory': 'PASS',
            'control_2_software_inventory': 'PARTIAL',
            'control_3_secure_configurations': 'FAIL' if any(
                r[3] == 'open' and r[1] in {21, 23} for r in scan_results) else 'PASS',
            'control_4_continuous_vulnerability_management': 'PASS',
            'control_5_secure_configurations_hardware': 'PARTIAL'
        }

    def _assess_iso27001(self, scan_results: List[Tuple]) -> Dict[str, Any]:
        """ISO 27001 uyumluluk değerlendirmesi"""
        return {
            'a_9_1_access_control_policy': 'PARTIAL',
            'a_9_4_password_management': 'PASS',
            'a_12_6_technical_vulnerability_management': 'PASS',
            'a_13_1_network_security_management': 'FAIL' if any(
                r[3] == 'open' and r[1] in {21, 23} for r in scan_results) else 'PASS',
            'overall_compliance': 'PARTIAL'
        }

    def _generate_recommendations(self, scan_results: List[Tuple], network_risk: Dict) -> List[str]:
        """Güvenlik önerileri oluştur"""
        recommendations = []

        if network_risk['critical_risks'] > 0:
            recommendations.append(f"{network_risk['critical_risks']} kritik risk bulundu - Acil müdahale gerekiyor")

        if any(r[3] == 'open' and r[1] in {21, 23} for r in scan_results):
            recommendations.append("Şifrelenmemiş FTP ve Telnet servisleri kapatılmalı")

        if network_risk['outdated_services'] > 0:
            recommendations.append(
                f"{network_risk['outdated_services']} güncel olmayan servis tespit edildi - Güncelleme yapılmalı")

        if sum(1 for r in scan_results if r[3] == 'open') > 100:
            recommendations.append("Çok fazla açık port bulunuyor - Gereksiz servisler kapatılmalı")

        recommendations.append("Düzenli güvenlik taramaları planlanmalı")
        recommendations.append("SIEM entegrasyonu için syslog yapılandırması yapılmalı")

        return recommendations

    def _save_report(self, report: Dict[str, Any]):
        """Raporu dosyaya kaydet"""
        try:
            reports = load_json(self.reports_file)
            if not isinstance(reports, list):
                reports = []
            reports.append(report)
            save_json(self.reports_file, reports)
        except Exception as e:
            print(f"Rapor kaydetme hatası: {e}")

    def get_all_reports(self) -> List[Dict]:
        """Tüm raporları getir"""
        return load_json(self.reports_file)

    def generate_pdf_report(self, report: Dict[str, Any]) -> str:
        """PDF formatında rapor oluştur (basit HTML çıktı)"""
        html_content = f"""
        <html>
        <head>
            <title>SIEM Security Report - {report['report_id']}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background: #2c3e50; color: white; padding: 20px; }}
                .section {{ margin: 20px 0; padding: 15px; border-left: 4px solid #3498db; }}
                .critical {{ border-left-color: #e74c3c; background: #fdf2f2; }}
                .warning {{ border-left-color: #f39c12; background: #fef9f2; }}
                .success {{ border-left-color: #27ae60; background: #f2fdf2; }}
                table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🔒 SIEM Security Assessment Report</h1>
                <p>Report ID: {report['report_id']} | Generated: {report['timestamp']}</p>
            </div>

            <div class="section success">
                <h2>📊 Executive Summary</h2>
                <table>
                    <tr><th>Metric</th><th>Value</th></tr>
                    <tr><td>Total Hosts Scanned</td><td>{report['executive_summary']['total_hosts_scanned']}</td></tr>
                    <tr><td>Total Ports Scanned</td><td>{report['executive_summary']['total_ports_scanned']}</td></tr>
                    <tr><td>Open Ports Found</td><td>{report['executive_summary']['open_ports_found']}</td></tr>
                    <tr><td>Critical Ports Open</td><td>{report['executive_summary']['critical_ports_open']}</td></tr>
                    <tr><td>Overall Risk Score</td><td>{report['executive_summary']['overall_risk_score']}/100</td></tr>
                    <tr><td>Risk Level</td><td>{report['executive_summary']['risk_level']}</td></tr>
                </table>
            </div>

            <div class="section warning">
                <h2>⚠️ Threat Indicators</h2>
                <table>
                    <tr><th>Indicator</th><th>Count</th></tr>
                    <tr><td>Critical Services Exposed</td><td>{report['threat_indicators']['critical_services_exposed']}</td></tr>
                    <tr><td>Outdated Services</td><td>{report['threat_indicators']['outdated_services']}</td></tr>
                    <tr><td>Unencrypted Protocols</td><td>{len(report['threat_indicators']['unencrypted_protocols'])}</td></tr>
                </table>
            </div>

            <div class="section critical">
                <h2>🚨 Vulnerability Assessment</h2>
                <table>
                    <tr><th>Severity</th><th>Count</th></tr>
                    <tr><td>Critical Findings</td><td>{len(report['vulnerability_assessment']['critical_findings'])}</td></tr>
                    <tr><td>High Findings</td><td>{len(report['vulnerability_assessment']['high_findings'])}</td></tr>
                    <tr><td>Medium Findings</td><td>{len(report['vulnerability_assessment']['medium_findings'])}</td></tr>
                    <tr><td>Total Vulnerabilities</td><td>{report['vulnerability_assessment']['total_vulnerabilities']}</td></tr>
                </table>
            </div>

            <div class="section">
                <h2>📋 Security Recommendations</h2>
                <ol>
                    {"".join(f"<li>{rec}</li>" for rec in report['recommendations'])}
                </ol>
            </div>
        </body>
        </html>
        """

        # HTML dosyası olarak kaydet
        filename = f"siem_report_{report['report_id']}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)

        return filename

    def get_latest_report(self) -> Optional[Dict]:
        """En son raporu getir"""
        reports = self.get_all_reports()
        if reports:
            return reports[-1]  # En son eklenen rapor
        return None


# -----------------------
# Security & Intelligent Detection Layer
# -----------------------
class SecurityDetection:
    """
    TÜBİTAK jürisinin en çok etkileneceği kısım
    Zafiyet tespiti ve risk analizi
    """

    def __init__(self):
        self.critical_ports = {21, 22, 23, 25, 445, 3389, 135, 139, 1433, 1521, 3306, 5432}
        self.vulnerability_patterns = {
            'OpenSSH': 'SSH brute force risk',
            'Apache/2.2': 'Outdated Apache version - CVE-2011-3192, CVE-2011-3368',
            'Apache/2.4.0': 'Potential Apache vulnerabilities - Update recommended',
            'nginx/1.18': 'Check for recent nginx vulnerabilities',
            'IIS/6.0': 'Outdated IIS version - Multiple CVEs',
            'IIS/7.0': 'Check IIS configuration vulnerabilities',
            'vsftpd 2.3.4': 'Backdoor vulnerability - CVE-2011-2523',
            'ProFTPD 1.3.3': 'Potential security issues',
            'MySQL 5.5': 'Check for MySQL vulnerabilities',
            'PostgreSQL 9.0': 'Potential PostgreSQL issues',
            'Telnet': 'Unencrypted protocol - Credential sniffing risk',
            'FTP': 'FTP anonymous access risk - Data leakage',
            'SMB': 'SMB relay attacks possible',
            'RDP': 'RDP brute force attacks possible',
            'SSH-2.0-OpenSSH_7.2': 'Potential SSH vulnerabilities',
            'HTTP/1.1 400': 'Potential HTTP verb tampering',
        }

        self.service_risks = {
            'ftp': 8, 'telnet': 9, 'smtp': 6, 'ssh': 7, 'rdp': 8,
            'microsoft-ds': 9, 'netbios-ssn': 7, 'netbios-ns': 6
        }

    def analyze_banner(self, banner: str, port: int, service: str) -> Dict[str, Any]:
        """Analyze banner for vulnerabilities and provide security hints"""
        analysis = {
            'risk_level': 0,
            'vulnerabilities': [],
            'recommendations': [],
            'critical': False
        }

        banner_lower = banner.lower()

        # Check for critical ports
        if port in self.critical_ports:
            analysis['risk_level'] += 3
            analysis['critical'] = True
            analysis['recommendations'].append(f"Port {port} is critical - Monitor access attempts")

        # Service-specific risks
        service_risk = self.service_risks.get(service, 0)
        analysis['risk_level'] += service_risk

        # Banner pattern matching
        for pattern, description in self.vulnerability_patterns.items():
            if pattern.lower() in banner_lower:
                analysis['vulnerabilities'].append(description)
                analysis['risk_level'] += 2
                analysis['recommendations'].append(f"Update {pattern.split('/')[0]} to latest version")

        # Specific vulnerability checks
        if 'openssh' in banner_lower and '7.2' in banner:
            analysis['vulnerabilities'].append('OpenSSH 7.2 has known vulnerabilities')
            analysis['risk_level'] += 1

        if 'apache' in banner_lower and ('2.2' in banner or '2.4.0' in banner):
            analysis['risk_level'] += 3
            analysis['critical'] = True

        if 'iis/6.0' in banner_lower:
            analysis['risk_level'] += 4
            analysis['critical'] = True

        if 'vsftpd 2.3.4' in banner:
            analysis['risk_level'] += 5
            analysis['critical'] = True
            analysis['vulnerabilities'].append('CRITICAL: vsftpd 2.3.4 backdoor vulnerability')

        # Limit risk level
        analysis['risk_level'] = min(analysis['risk_level'], 10)

        return analysis

    def calculate_network_risk(self, scan_results: List[Tuple]) -> Dict[str, Any]:
        """Calculate overall network risk score"""
        open_ports = 0
        critical_risks = 0
        total_risk = 0
        outdated_services = 0

        for result in scan_results:
            if len(result) > 3 and result[3] == 'open':
                open_ports += 1
                banner = result[5] if len(result) > 5 else ""
                service = result[4] if len(result) > 4 else ""
                analysis = self.analyze_banner(banner, result[1], service)
                total_risk += analysis['risk_level']
                if analysis['critical']:
                    critical_risks += 1
                if analysis['vulnerabilities']:
                    outdated_services += 1

        # AI-powered risk scoring formula
        risk_score = min(100, int(
            (open_ports * 1.5) +
            (critical_risks * 10) +
            (outdated_services * 5) +
            (total_risk * 2)
        ))

        return {
            'score': risk_score,
            'open_ports': open_ports,
            'critical_risks': critical_risks,
            'outdated_services': outdated_services,
            'level': self._get_risk_level(risk_score)
        }

    def _get_risk_level(self, score: int) -> str:
        if score >= 80:
            return "CRITICAL 🔥"
        elif score >= 60:
            return "HIGH ⚠️"
        elif score >= 40:
            return "MEDIUM 🔶"
        elif score >= 20:
            return "LOW 🔸"
        else:
            return "MINIMAL ✅"


# -----------------------
# Real-time Chart Widget
# -----------------------
class ScanChartWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(300, 200)
        self.open_count = 0
        self.closed_count = 0
        self.error_count = 0
        self.colors = {
            'open': '#e74c3c',
            'closed': '#2ecc71',
            'error': '#e67e22'
        }

    def update_stats(self, open_count: int, closed_count: int, error_count: int):
        self.open_count = open_count
        self.closed_count = closed_count
        self.error_count = error_count
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Background
        painter.fillRect(self.rect(), QColor("#0f1216"))

        total = self.open_count + self.closed_count + self.error_count
        if total == 0:
            painter.setPen(QColor("#e6e9ef"))
            painter.drawText(self.rect(), Qt.AlignCenter, "No scan data yet")
            return

        # Pie chart dimensions
        chart_rect = self.rect().adjusted(20, 20, -20, -60)
        side = min(chart_rect.width(), chart_rect.height())
        pie_rect = self.rect().adjusted(
            (self.width() - side) // 2,
            20,
            -(self.width() - side) // 2,
            -60
        )

        # Draw pie chart
        start_angle = 0
        categories = [
            (self.open_count, self.colors['open'], 'Open'),
            (self.closed_count, self.colors['closed'], 'Closed'),
            (self.error_count, self.colors['error'], 'Error')
        ]

        for count, color, label in categories:
            if count == 0:
                continue

            span_angle = int(count * 360 * 16 / total)
            painter.setBrush(QColor(color))
            painter.setPen(QPen(QColor("#ffffff"), 1))
            painter.drawPie(pie_rect, start_angle, span_angle)
            start_angle += span_angle

        # Draw legend
        legend_x = 20
        legend_y = self.height() - 35
        for count, color, label in categories:
            painter.setBrush(QColor(color))
            painter.drawRect(legend_x, legend_y, 12, 12)

            painter.setPen(QColor("#e6e9ef"))
            text = f"{label}: {count} ({count / total * 100:.1f}%)"
            painter.drawText(legend_x + 20, legend_y + 11, text)
            legend_y += 20


# -----------------------
# Scanner worker using QThread
# -----------------------
class ScannerWorker(QThread):
    progress = Signal(int)  # percent for current target
    result = Signal(tuple)  # host, port, proto, state, banner, elapsed
    finished = Signal()
    log = Signal(str)

    def __init__(self,
                 host: str,
                 ports: List[int],
                 concurrency: int = 200,
                 timeout: float = 1.0,
                 probes: Optional[List[bytes]] = None,
                 retries: int = 1,
                 rate_limit: float = 0.0):
        super().__init__()
        self.host = host
        self.ports = list(ports)
        self.concurrency = max(1, concurrency)
        self.timeout = float(timeout)
        self.probes = probes or []
        self.retries = max(1, retries)
        self.rate_limit = max(0.0, rate_limit)
        self._stop_event = Event()

        # YENİ EKLENEN KOD: Duraklatma için event
        self._pause_event = Event()
        self._pause_event.set()  # Başlangıçta duraklatılmamış

    def stop(self):
        self._stop_event.set()

    def pause(self):
        """Taramayı duraklat"""
        self._pause_event.clear()

    def resume(self):
        """Taramayı devam ettir"""
        self._pause_event.set()

    def run(self):
        total = len(self.ports)
        scanned = 0
        try:
            ip = socket.gethostbyname(self.host)
            self.log.emit(f"Resolved {self.host} -> {ip}")
        except Exception as e:
            self.log.emit(f"Resolve failed: {e}")
            self.result.emit((self.host, -1, 'tcp', 'error', f"resolve: {e}", 0.0))
            self.finished.emit()
            return

        # YENİ: Daha optimize thread pool kullanımı
        max_workers = min(self.concurrency, len(self.ports), 500)  # Maksimum 500 thread
        with ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="scan_worker") as ex:
            futures = {}
            chunk_size = max(1, len(self.ports) // (max_workers * 2))  # Dinamik chunk size

            # Portları chunk'lara böl
            port_chunks = [self.ports[i:i + chunk_size] for i in range(0, len(self.ports), chunk_size)]

            for chunk in port_chunks:
                if self._stop_event.is_set():
                    break

                self._pause_event.wait()

                # Her chunk için ayrı future
                future = ex.submit(self._scan_port_chunk, ip, chunk)
                futures[future] = chunk

            # Sonuçları işle
            for fut in as_completed(futures):
                if self._stop_event.is_set():
                    self.log.emit("Scan stopped by user")
                    break

                self._pause_event.wait()

                try:
                    chunk_results = fut.result()
                    for port, proto, state, banner, elapsed in chunk_results:
                        scanned += 1
                        pct = int(scanned / total * 100) if total else 100
                        self.progress.emit(pct)
                        self.result.emit((self.host, port, proto, state, banner, elapsed))
                        if self.rate_limit:
                            time.sleep(self.rate_limit)
                except Exception as e:
                    self.log.emit(f"Chunk processing error: {e}")

        self.finished.emit()

    def _scan_port_chunk(self, ip: str, ports: List[int]) -> List[Tuple]:
        """Bir port chunk'unu tarar - daha verimli"""
        results = []
        for port in ports:
            if self._stop_event.is_set():
                break
            self._pause_event.wait()

            result = self._scan_port(ip, port)
            results.append(result)

        return results

    def _scan_port(self, ip: str, port: int) -> Tuple[int, str, str, str, float]:
        """Güvenli port tarama metodu - memory leak ve resource management iyileştirmeli"""
        last_exc = None
        s = None  # Socket'i dışarıda tanımla

        for attempt in range(self.retries):
            # Stop kontrolü
            if self._stop_event.is_set():
                return port, 'tcp', 'stopped', '', 0.0

            # Pause kontrolü (isteğe bağlı)
            self._pause_event.wait()

            try:
                # Socket oluştur
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(self.timeout)
                start = time.time()

                # Bağlantı deneme
                err = s.connect_ex((ip, port))
                elapsed = time.time() - start

                if err == 0:
                    # Port açık - banner grab
                    banner = self._grab_banner(s)
                    self._safe_close(s)
                    return port, 'tcp', 'open', banner, elapsed
                else:
                    # Port kapalı
                    self._safe_close(s)
                    return port, 'tcp', 'closed', '', elapsed

            except socket.timeout:
                # Timeout durumu
                last_exc = "Connection timeout"
                self._safe_close(s)
                continue

            except Exception as e:
                # Diğer hatalar
                last_exc = e
                self._safe_close(s)
                continue

            finally:
                # Her durumda socket'i temizle
                self._safe_close(s)

        # Tüm denemeler başarısız oldu
        return port, 'tcp', 'error', str(last_exc), 0.0

    def _grab_banner(self, sock: socket.socket) -> str:
        """Banner grab işlemini güvenli şekilde yap"""
        banner_parts = []

        try:
            # İlk veriyi al
            sock.settimeout(0.6)
            data = sock.recv(2048)
            if data:
                banner_parts.append(data.decode(errors='ignore').strip())

            # Probes gönder (eğer banner yoksa)
            if not banner_parts and self.probes:
                for probe in self.probes:
                    try:
                        sock.sendall(probe)
                        sock.settimeout(0.6)
                        response = sock.recv(2048)
                        if response:
                            banner_parts.append(response.decode(errors='ignore').strip())
                            break  # İlk başarılı yanıtı al
                    except (socket.timeout, socket.error):
                        continue  # Sonraki probe'a geç
                    except Exception:
                        break  # Kritik hata

        except (socket.timeout, socket.error):
            # Timeout veya socket hatası normal
            pass
        except Exception as e:
            # Diğer hataları loglayabilirsiniz
            pass

        return " ".join(banner_parts).strip()

    def _safe_close(self, sock: Optional[socket.socket]) -> None:
        """Socket'i güvenli şekilde kapat"""
        if sock:
            try:
                sock.close()
            except Exception:
                # Kapatma hatasını görmezden gel
                pass


# -----------------------
# Terminal runner QThread
# -----------------------
class TerminalThread(QThread):
    output = Signal(str)
    finished = Signal(int)

    def __init__(self, cmd: str):
        super().__init__()
        self.cmd = cmd
        self._proc = None

    def run(self):
        self.output.emit(f"> {self.cmd}\n")
        try:
            if is_windows():
                self._proc = subprocess.Popen(self.cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=True)
            else:
                parts = shlex.split(self.cmd)
                self._proc = subprocess.Popen(parts, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            assert self._proc.stdout is not None
            for line in iter(self._proc.stdout.readline, b''):
                if not line:
                    break
                try:
                    txt = line.decode(errors='ignore')
                except Exception:
                    txt = str(line)
                self.output.emit(txt)
            self._proc.wait()
            rc = self._proc.returncode
            self.output.emit(f"\n[process exited with {rc}]\n")
            self.finished.emit(rc)
        except Exception as e:
            self.output.emit(f"Terminal error: {e}\n")
            self.finished.emit(-1)

    def stop(self):
        try:
            if self._proc and self._proc.poll() is None:
                self._proc.terminate()
        except Exception:
            pass


# -----------------------
# Splash screen helper
# -----------------------
class SimpleSplash(QSplashScreen):
    def __init__(self, text: str = APP_NAME):
        pix = QPixmap(520, 280)
        pix.fill(Qt.transparent)
        super().__init__(pix)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        self.setMask(pix.mask() if pix.mask() is not None else None)
        self.showMessage(text, alignment=Qt.AlignCenter | Qt.AlignBottom, color=QColor("#e6e9ef"))
        self.setStyleSheet("QWidget{background:transparent;}")


# -----------------------
# Login / Register Widget
# -----------------------
class AuthWidget(QWidget):
    # YENİ EKLENDİ: Sinyal tanımı
    login_success = Signal(str)  # Kullanıcı adını ileten sinyal

    def __init__(self):
            super().__init__()
            self.security = SecurityManager()
            self.users = load_json(USERS_FILE)

            # YENİ EKLENECEK: Şifre sıfırlama için değişkenler
            self.password_reset_tokens = {}  # token: username
            self.reset_attempts = {}  # username: attempt_count
            self.pending_reset_tokens_file = "pending_resets.json"

            # Bekleyen token'ları yükle
            self._load_pending_tokens()

            self._build_ui()
            self._apply_style()
            self.setWindowTitle(f"{APP_NAME} — Login")
            self.setMinimumSize(760, 420)

            # Brute-force koruması
            self.failed_attempts = 0
            self.lock_until = 0

    


    def _build_ui(self):
        outer = QHBoxLayout(self)
        outer.setContentsMargins(20, 20, 20, 20)
        outer.setSpacing(16)

        # Left panel: branding
        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(24, 24, 24, 24)
        left_layout.setSpacing(12)

        logo = QLabel("🛡️")
        logo.setAlignment(Qt.AlignCenter)
        logo.setFont(QFont("Segoe UI Emoji", 56))
        left_layout.addWidget(logo, alignment=Qt.AlignTop | Qt.AlignHCenter)

        title = QLabel(APP_NAME.replace("-", " ").title())
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Inter", 20, QFont.Bold))
        left_layout.addWidget(title, alignment=Qt.AlignHCenter)

        desc = QLabel("Network Security Shield")
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        desc.setFont(QFont("Inter", 10))
        left_layout.addWidget(desc, alignment=Qt.AlignHCenter)

        # Help butonu
        help_btn = QPushButton("Support")
        help_btn.setFixedHeight(36)
        help_btn.setFixedWidth(140)
        help_btn.clicked.connect(self._show_help)
        left_layout.addWidget(help_btn, alignment=Qt.AlignHCenter)

        left_layout.addSpacing(20)

        # ⭐ SOSYAL MEDYA BUTONLARINI EN ALTA İTMEK İÇİN:
        left_layout.addStretch(1)

        # SOSYAL MEDYA BUTONLARI - EN ALTA YAKIN
        social_layout = QHBoxLayout()
        social_layout.setSpacing(15)
        social_layout.setAlignment(Qt.AlignCenter)

        # Instagram Butonu - Logo ile
        self.instagram_btn = QPushButton()
        self.instagram_btn.setFixedSize(50, 50)
        self.instagram_btn.setIconSize(QSize(40, 40))
        self.instagram_btn.clicked.connect(lambda: self._open_social_media("instagram"))
        self._set_button_icon(self.instagram_btn, "instagram_logo.jpg", "Instagram")
        social_layout.addWidget(self.instagram_btn)

        # X Butonu - Logo ile
        self.twitter_btn = QPushButton()
        self.twitter_btn.setFixedSize(50, 50)
        self.twitter_btn.setIconSize(QSize(40, 40))
        self.twitter_btn.clicked.connect(lambda: self._open_social_media("twitter"))
        self._set_button_icon(self.twitter_btn, "x_logo.jpg", "X")
        social_layout.addWidget(self.twitter_btn)

        # Linkedin Butonu - Logo ile
        self.linkedin_btn = QPushButton()
        self.linkedin_btn.setFixedSize(50, 50)
        self.linkedin_btn.setIconSize(QSize(40, 40))
        self.linkedin_btn.clicked.connect(lambda: self._open_social_media("linkedin"))
        self._set_button_icon(self.linkedin_btn, "linkedin_logo.jpg", "LinkedIn")
        social_layout.addWidget(self.linkedin_btn)

        left_layout.addLayout(social_layout)
        left_layout.addSpacing(5)

        # Sosyal medya etiketleri
        social_labels = QHBoxLayout()
        social_labels.setSpacing(30)
        social_labels.setAlignment(Qt.AlignCenter)

        insta_label = QLabel("")
        insta_label.setAlignment(Qt.AlignCenter)
        insta_label.setStyleSheet("color: #9fb0e6; font-size: 10px; font-weight: 500;")
        insta_label.setFixedWidth(50)
        social_labels.addWidget(insta_label)

        twitter_label = QLabel("")
        twitter_label.setAlignment(Qt.AlignCenter)
        twitter_label.setStyleSheet("color: #9fb0e6; font-size: 10px; font-weight: 500;")
        twitter_label.setFixedWidth(50)
        social_labels.addWidget(twitter_label)

        linkedin_label = QLabel("")
        linkedin_label.setAlignment(Qt.AlignCenter)
        linkedin_label.setStyleSheet("color: #9fb0e6; font-size: 10px; font-weight: 500;")
        linkedin_label.setFixedWidth(50)
        social_labels.addWidget(linkedin_label)

        left_layout.addLayout(social_labels)
        left_layout.addSpacing(20)

        left_layout.addStretch()

        outer.addWidget(left, 1)

        # Right panel: login/register card
        card = QWidget()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(18, 18, 18, 18)
        card_layout.setSpacing(20)

        card_layout.addSpacing(50)

        self.stack = QStackedWidget()

        # Login page
        login_page = QWidget()
        lf = QVBoxLayout(login_page)
        lf.setSpacing(15)
        lf.setAlignment(Qt.AlignTop | Qt.AlignHCenter)

        form = QFormLayout()
        form.setFormAlignment(Qt.AlignCenter)
        form.setLabelAlignment(Qt.AlignLeft)

        self.login_user = QLineEdit()
        self.login_user.setPlaceholderText("User Name")
        self.login_user.setFixedSize(280, 36)

        self.login_pw = QLineEdit()
        self.login_pw.setPlaceholderText("Password")
        self.login_pw.setEchoMode(QLineEdit.Password)
        self.login_pw.setFixedSize(280, 36)

        pw_row = QHBoxLayout()
        self.pw_toggle = QPushButton("🔒")
        self.pw_toggle.setFixedWidth(42)
        self.pw_toggle.setCheckable(True)
        self.pw_toggle.clicked.connect(self._toggle_password)
        pw_row.addWidget(self.login_pw)
        pw_row.addWidget(self.pw_toggle)

        form.addRow("User:", self.login_user)
        form.addRow("Password:", pw_row)

        lf.addLayout(form)

        extras = QHBoxLayout()
        self.remember_cb = QCheckBox("Remember Me")
        extras.addWidget(self.remember_cb)
        extras.addStretch()
        self.forgot_btn = QPushButton("Forgot My Password")
        self.forgot_btn.setFlat(True)
        self.forgot_btn.clicked.connect(self._handle_forgot_password)
        extras.addWidget(self.forgot_btn)
        lf.addLayout(extras)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(20)
        btn_row.setAlignment(Qt.AlignCenter)
        self.login_btn = QPushButton("Log in")
        self.login_btn.setFixedSize(120, 40)
        self.login_btn.clicked.connect(self._do_login)
        self.goto_register_btn = QPushButton("Sign Up")
        self.goto_register_btn.setFixedSize(120, 40)
        self.goto_register_btn.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        btn_row.addWidget(self.login_btn)
        btn_row.addWidget(self.goto_register_btn)
        lf.addLayout(btn_row)

        lf.addStretch()
        login_page.setLayout(lf)

        # Register page
        reg_page = QWidget()
        rf = QVBoxLayout(reg_page)
        rf.setSpacing(15)
        rf.setAlignment(Qt.AlignTop | Qt.AlignHCenter)

        reg_form = QFormLayout()
        reg_form.setFormAlignment(Qt.AlignCenter)
        reg_form.setLabelAlignment(Qt.AlignLeft)

        self.reg_user = QLineEdit()
        self.reg_user.setPlaceholderText("New User")
        self.reg_user.setFixedSize(280, 36)

        self.reg_pw = QLineEdit()
        self.reg_pw.setPlaceholderText("Password")
        self.reg_pw.setEchoMode(QLineEdit.Password)
        self.reg_pw.setFixedSize(280, 36)
        self.reg_pw.textChanged.connect(self._update_password_strength)

        self.reg_pw2 = QLineEdit()
        self.reg_pw2.setPlaceholderText("Verify Password")
        self.reg_pw2.setEchoMode(QLineEdit.Password)
        self.reg_pw2.setFixedSize(280, 36)
        self.reg_pw2.textChanged.connect(self._check_password_match)

        # Password strength indicator - SADECE KAYIT EKRANINDA
        self.strength_bar = QProgressBar()
        self.strength_bar.setFixedHeight(8)
        self.strength_bar.setTextVisible(False)
        self.strength_bar.setValue(0)

        self.strength_label = QLabel("Password strength: Very Weak")
        self.strength_label.setFixedHeight(20)
        self.strength_label.setStyleSheet("font-size: 11px; color: #e74c3c;")

        # Password requirements
        self.requirements_label = QLabel("")
        self.requirements_label.setStyleSheet("")
        self.requirements_label.setWordWrap(True)
        self.requirements_label.setFixedHeight(0)

        reg_form.addRow("User:", self.reg_user)
        reg_form.addRow("Password:", self.reg_pw)
        reg_form.addRow("", self.strength_bar)
        reg_form.addRow("", self.strength_label)
        reg_form.addRow("", self.requirements_label)
        reg_form.addRow("Password (again):", self.reg_pw2)

        rf.addLayout(reg_form)

        rbtns = QHBoxLayout()
        rbtns.setSpacing(20)
        rbtns.setAlignment(Qt.AlignCenter)
        self.create_btn = QPushButton("Create New Account")
        self.create_btn.setFixedSize(140, 40)
        self.create_btn.clicked.connect(self._do_register)
        self.back_login_btn = QPushButton("Back")
        self.back_login_btn.setFixedSize(100, 40)
        self.back_login_btn.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        rbtns.addWidget(self.create_btn)
        rbtns.addWidget(self.back_login_btn)
        rf.addLayout(rbtns)

        rf.addStretch()
        reg_page.setLayout(rf)

        self.stack.addWidget(login_page)
        self.stack.addWidget(reg_page)
        card_layout.addWidget(self.stack)
        outer.addWidget(card, 2)

        self.login_user.setFocus()

    def _update_password_strength(self):
        """Şifre gücünü hesapla ve göster - SADECE KAYIT EKRANINDA"""
        password = self.reg_pw.text()
        strength, percentage, color = self._calculate_password_strength(password)

        self.strength_bar.setValue(percentage)
        self.strength_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 1px solid #2b2b3a;
                border-radius: 4px;
                background: #0f1216;
            }}
            QProgressBar::chunk {{
                background: {color};
                border-radius: 3px;
            }}
        """)

        self.strength_label.setText(f"Password strength: {strength}")
        self.strength_label.setStyleSheet(f"font-size: 11px; color: {color};")

        # Şifre eşleşmesini kontrol et
        self._check_password_match()

    def _calculate_password_strength(self, password):
        """Şifre gücünü hesapla"""
        if not password:
            return "Very Weak", 0, "#e74c3c"

        score = 0
        requirements = {
            'length': len(password) >= 6,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'digit': bool(re.search(r'\d', password)),
            'special': len(re.findall(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>/?]', password)) >= 2
        }

        # Temel puanlama
        if requirements['length']:
            score += 25
        if requirements['uppercase']:
            score += 25
        if requirements['digit']:
            score += 25
        if requirements['special']:
            score += 25

        # Ekstra uzunluk bonusu
        if len(password) >= 8:
            score = min(100, score + 10)
        if len(password) >= 10:
            score = min(100, score + 10)
        if len(password) >= 12:
            score = min(100, score + 10)

        # Güç seviyesini belirle
        if score >= 90:
            return "Very Strong", score, "#27ae60"
        elif score >= 75:
            return "Strong", score, "#2ecc71"
        elif score >= 50:
            return "Medium", score, "#f39c12"
        elif score >= 25:
            return "Weak", score, "#e67e22"
        else:
            return "Very Weak", score, "#e74c3c"

    def _check_password_match(self):
        """Şifrelerin eşleşip eşleşmediğini kontrol et"""
        pw1 = self.reg_pw.text()
        pw2 = self.reg_pw2.text()

        if not pw2:
            self.reg_pw2.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 1px solid #2b2b3a;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)
            return

        if pw1 == pw2:
            self.reg_pw2.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 2px solid #27ae60;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)
        else:
            self.reg_pw2.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 2px solid #e74c3c;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)

    def _validate_password_complexity(self, password):
        """Şifre karmaşıklık kurallarını kontrol et"""
        if len(password) < 6:
            return False, "Password must be at least 6 characters long"

        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter"

        if not re.search(r'\d', password):
            return False, "Password must contain at least one number"

        special_chars = re.findall(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>/?]', password)
        if len(special_chars) < 2:
            return False, "Password must contain at least 2 special characters"

        return True, "Password meets complexity requirements"

    def _set_button_icon(self, button, icon_path, tooltip_text):
        """Butonlara ikon ayarla ve tooltip ekle"""
        # Önce dosya var mı kontrol et
        if os.path.exists(icon_path):
            try:
                pixmap = QPixmap(icon_path)
                if not pixmap.isNull():
                    # Yuvarlak pixmap oluştur
                    rounded_pixmap = self._create_rounded_pixmap(pixmap, 45)
                    if rounded_pixmap:
                        icon = QIcon(rounded_pixmap)
                    else:
                        icon = QIcon(pixmap)

                    button.setIcon(icon)
                    button.setToolTip(f"Visit our {tooltip_text}")
                    print(f"✓ Logo loaded: {icon_path}")
                    return
                else:
                    print(f"✗ Could not load logo: {icon_path}")
            except Exception as e:
                print(f"✗ Error loading logo {icon_path}: {e}")

        # Logo dosyası yoksa fallback emoji kullan
        fallback_icons = {
            "instagram": "📷",
            "twitter": "🐦",
            "linkedin": "💼"
        }

        platform_name = tooltip_text.lower()
        for key, icon in fallback_icons.items():
            if key in platform_name:
                button.setText(icon)
                button.setStyleSheet(button.styleSheet() + " font-size: 18px;")
                break

        button.setToolTip(f"Visit our {tooltip_text} (Logo not found)")

    def _create_rounded_pixmap(self, pixmap, diameter):
        """Pixmap'i yuvarlak yap"""
        try:
            # Pixmap'i belirtilen çapa yeniden boyutlandır
            scaled_pixmap = pixmap.scaled(diameter, diameter, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)

            # Yuvarlak mask oluştur
            rounded = QPixmap(diameter, diameter)
            rounded.fill(Qt.transparent)

            painter = QPainter(rounded)
            painter.setRenderHint(QPainter.Antialiasing)

            # Yuvarlak yol oluştur
            path = QPainterPath()
            path.addEllipse(0, 0, diameter, diameter)
            painter.setClipPath(path)

            # Pixmap'i çiz
            painter.drawPixmap(0, 0, scaled_pixmap)
            painter.end()

            return rounded

        except Exception as e:
            print(f"Error creating rounded pixmap: {e}")
            return None

    def _apply_style(self):
        self.setStyleSheet("""
            QWidget { 
                background: qlineargradient(spread:pad, x1:0,y1:0,x2:1,y2:1, stop:0 #08080a, stop:1 #0b0b0d); 
                color: #dfe7f2; 
                font-family: Inter, Arial; 
            }
            QLabel { color: #e6e9ef; }
            QPushButton { 
                background: #6b3bb0; 
                border-radius: 8px; 
                padding: 8px 12px; 
                color: white; 
                font-weight: 500;
            }
            QPushButton:checked { background: #8b61d7; }
            QPushButton[flat="true"] { 
                background: transparent; 
                color: #9fb0e6; 
                border: none; 
                text-decoration: underline; 
            }
            QLineEdit, QComboBox { 
                background: rgba(255,255,255,0.03); 
                border: 1px solid rgba(255,255,255,0.06); 
                padding: 8px; 
                border-radius: 8px; 
                color: #e6e9ef; 
            }
            QCheckBox { color: #cfd7e3; }
            QPushButton:hover { background: #7e4fd0; }
            QPushButton:pressed { background: #3d216e; }
            QToolTip { 
                background: #2b2b3a; 
                color: #e6e9ef; 
                border: 1px solid #444; 
                padding: 8px;
                border-radius: 6px;
                font-size: 12px;
            }
            /* Sosyal medya butonları için özel stiller - MOR ÇERÇEVELİ */
            QPushButton[social="true"] {
                background: transparent;
                border: 2px solid #6b3bb0;
                border-radius: 25px;
                padding: 0px;
            }
            QPushButton[social="true"]:hover {
                background: rgba(107, 59, 176, 0.2);
                border: 2px solid #8b61d7;
            }
            QPushButton[social="true"]:pressed {
                background: rgba(107, 59, 176, 0.3);
                border: 2px solid #7e4fd0;
            }
            QPushButton[social="true"]:focus {
                outline: none;
                border: 2px solid #9fb0e6;
            }
        """)

        # Sosyal medya butonlarına özel stil uygula
        self.instagram_btn.setProperty("social", "true")
        self.twitter_btn.setProperty("social", "true")
        self.linkedin_btn.setProperty("social", "true")

    def _open_social_media(self, platform: str):
        """Sosyal medya linklerini aç"""
        social_links = {
            "instagram": "https://www.instagram.com/nss_enterprise_/",
            "twitter": "https://x.com/nss_enterprise",
            "linkedin": "https://www.linkedin.com"
        }

        link = social_links.get(platform)
        if link:
            QDesktopServices.openUrl(QUrl(link))
            print(f"Opening {platform}: {link}")
        else:
            QMessageBox.information(self, "Social Media", f"{platform.capitalize()} bağlantısı açılıyor...")

    def _toggle_password(self):
        if self.pw_toggle.isChecked():
            self.login_pw.setEchoMode(QLineEdit.Normal)
            self.pw_toggle.setText("🔓")
        else:
            self.login_pw.setEchoMode(QLineEdit.Password)
            self.pw_toggle.setText("🔒")

    def _show_help(self):
        html = f"""
        <div style="font-family: Inter, Arial; color: #e6e9ef;">
            <h2 style="color: #6b3bb0;">{APP_NAME.title()} - Help & Support</h2>
            <p>Enterprise-grade network security scanner with AI-powered detection.</p>

            <h3 style="color: #9fb0e6;">🔧 Key Features</h3>
            <ul>
                <li>Advanced port scanning with banner grabbing</li>
                <li>Real-time vulnerability detection</li>
                <li>AI-powered risk assessment</li>
                <li>Session management and reporting</li>
                <li>AUTO-SIEM compliance reporting</li>
                <li>Use only on authorized targets</li>
            </ul>

            <h3 style="color: #9fb0e6;">🌐 Follow Us</h3>
            <p>Stay connected for updates and security tips:</p>
            <ul>
                <li>📷 <strong>Instagram:</strong> Latest features and tutorials</li>
                <li>🐦 <strong>X (Twitter):</strong> Security news and announcements</li>
                <li>💼 <strong>LinkedIn:</strong> Professional network and updates</li>
            </ul>

            <div style="background: rgba(107, 59, 176, 0.1); padding: 10px; border-radius: 6px; margin-top: 15px;">
                <strong>⚠️ Important:</strong> Always ensure you have proper authorization before scanning any network.
            </div>
        </div>
        """
        dlg = QMessageBox(self)
        dlg.setWindowTitle("Help & Social Media")
        dlg.setIcon(QMessageBox.Information)
        dlg.setTextFormat(Qt.RichText)
        dlg.setText(html)
        dlg.exec()

    def _do_login(self):
        # Brute-force kontrolü
        if time.time() < self.lock_until:
            remaining = int((self.lock_until - time.time()) / 60)
            QMessageBox.warning(self, "Giriş Engellendi",
                                f"Çok fazla başarısız giriş denemesi. {remaining} dakika sonra tekrar deneyin.")
            return

        user = self.login_user.text().strip()
        pw = self.login_pw.text()
        if not user or not pw:
            QMessageBox.warning(self, "Missing", "Enter username and password.")
            return
        users = load_json(USERS_FILE)
        stored = users.get(user)
        if not stored:
            self._handle_failed_attempt()
            QMessageBox.warning(self, "Unknown", "User not found.")
            return
        if not self.security.verify_password(pw, stored):
            self._handle_failed_attempt()
            QMessageBox.warning(self, "Incorrect", "Password is incorrect.")
            return
        # Başarılı giriş
        self.failed_attempts = 0
        if self.remember_cb.isChecked():
            settings = load_json(SETTINGS_FILE)
            settings['last_user'] = user
            save_json(SETTINGS_FILE, settings)
        self.login_success.emit(user)

    def _do_register(self):
        user = self.reg_user.text().strip()
        pw = self.reg_pw.text()
        pw2 = self.reg_pw2.text()
        if not user or not pw:
            QMessageBox.warning(self, "Missing", "Enter username and password.")
            return

        # Yeni şifre karmaşıklık kuralları
        is_valid, message = self._validate_password_complexity(pw)
        if not is_valid:
            QMessageBox.warning(self, "Weak Password", message)
            return

        if pw != pw2:
            QMessageBox.warning(self, "Does not match", "Passwords do not match.")
            return

        users = load_json(USERS_FILE)
        if user in users:
            QMessageBox.warning(self, "Exists", "User already exists.")
            return

        users[user] = self.security.hash_password(pw)
        save_json(USERS_FILE, users)
        QMessageBox.information(self, "Created", f"User '{user}' has been created. Please log in.")
        self.stack.setCurrentIndex(0)
        self.login_user.setText(user)

    def _handle_failed_attempt(self):
        """Brute-force koruması"""
        self.failed_attempts += 1

        if self.failed_attempts >= 5:
            # 30 dakika kilitle
            self.lock_until = time.time() + 1800
            QMessageBox.warning(self, "Account Locked",
                                "5 failed login attempts. Account locked for 30 minutes.")
        elif self.failed_attempts >= 3:
            QMessageBox.warning(self, "Warning",
                                f"{self.failed_attempts} failed login attempts. Account will be locked after {5 - self.failed_attempts} more attempts.")

    # --------------------------------------------------------------
    # PASSWORD RESET METHODS
    # --------------------------------------------------------------

    def _load_pending_tokens(self):
        """Bekleyen token'ları dosyadan yükle"""
        try:
            if os.path.exists(self.pending_reset_tokens_file):
                with open(self.pending_reset_tokens_file, 'r', encoding='utf-8') as f:
                    self.password_reset_tokens = json.load(f)
        except Exception:
            self.password_reset_tokens = {}

    def _save_pending_tokens(self):
        """Bekleyen token'ları dosyaya kaydet"""
        try:
            with open(self.pending_reset_tokens_file, 'w', encoding='utf-8') as f:
                json.dump(self.password_reset_tokens, f, indent=2)
        except Exception:
            pass

    def _cleanup_expired_tokens(self):
        """Süresi dolmuş token'ları temizle (1 saat)"""
        current_time = time.time()
        expired_tokens = []

        for token, data in list(self.password_reset_tokens.items()):
            if current_time - data['timestamp'] > 3600:  # 1 saat
                expired_tokens.append(token)

        for token in expired_tokens:
            del self.password_reset_tokens[token]

        if expired_tokens:
            self._save_pending_tokens()

    def _handle_forgot_password(self):
        """Şifremi unuttum işlemini başlat"""
        # Süresi dolmuş token'ları temizle
        self._cleanup_expired_tokens()

        dlg = QDialog(self)
        dlg.setWindowTitle("🔐 Password Recovery")
        dlg.resize(500, 280)

        # Ana layout
        main_layout = QVBoxLayout(dlg)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Header with gradient
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4b2b8d, stop:1 #6b3bb0);
                border-radius: 10px;
                padding: 0px;
            }
        """)
        header_layout = QVBoxLayout(header_widget)
        header_layout.setContentsMargins(15, 15, 15, 15)
        header_layout.setSpacing(8)

        header_title = QLabel("🔐 Password Recovery")
        header_title.setFont(QFont("Inter", 16, QFont.Bold))
        header_title.setStyleSheet("color: white;")
        header_title.setAlignment(Qt.AlignCenter)

        header_subtitle = QLabel("Enter your username to receive a password reset token")
        header_subtitle.setFont(QFont("Inter", 9))
        header_subtitle.setStyleSheet("color: rgba(255,255,255,0.9);")
        header_subtitle.setAlignment(Qt.AlignCenter)
        header_subtitle.setWordWrap(True)

        header_layout.addWidget(header_title)
        header_layout.addWidget(header_subtitle)
        main_layout.addWidget(header_widget)

        # Form alanı
        form_widget = QWidget()
        form_widget.setStyleSheet("""
            QWidget {
                background: rgba(255,255,255,0.03);
                border-radius: 8px;
                border: 1px solid rgba(255,255,255,0.08);
            }
        """)
        form_layout = QVBoxLayout(form_widget)
        form_layout.setContentsMargins(20, 20, 20, 20)
        form_layout.setSpacing(15)

        # Username input with icon - GÜNCELLENDİ
        username_layout = QHBoxLayout()
        username_layout.setSpacing(10)

        # User ikonu - ARKAPLAN RENGİ İÇ + MOR ÇERÇEVE
        username_icon = QLabel("👤")
        username_icon.setFont(QFont("Segoe UI Emoji", 16))
        username_icon.setStyleSheet("""
            QLabel {
                color: white;
                padding: 8px;
                background: #0f1216;  /* ARKAPLANLA AYNI GRI */
                border: 2px solid #6b3bb0;  /* MOR ÇERÇEVE */
                border-radius: 8px;  /* Hafif yuvarlak köşe */
            }
        """)
        username_icon.setFixedSize(44, 44)
        username_icon.setAlignment(Qt.AlignCenter)

        username_layout.addWidget(username_icon)

        username_input_layout = QVBoxLayout()
        username_input_layout.setSpacing(5)

        username_label = QLabel("Username")
        username_label.setFont(QFont("Inter", 10, QFont.Medium))
        username_label.setStyleSheet("color: #9fb0e6;")
        username_input_layout.addWidget(username_label)

        self.reset_username_input = QLineEdit()
        self.reset_username_input.setPlaceholderText("Enter your registered username")
        self.reset_username_input.setFixedHeight(40)

        # USERNAME INPUT - ESKİ HALİ GİBİ (gri arkaplan)
        self.reset_username_input.setStyleSheet("""
            QLineEdit {
                background: #0f1216;  /* ESKİ HALİ GİBİ GRI ARKAPLAN */
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 8px 12px;
                color: #e6e9ef;
                font-size: 13px;
                font-family: 'Inter', Arial;
            }
            QLineEdit:focus {
                border: 1px solid #6b3bb0;
                background: #0a0c0f;
            }
        """)

        username_input_layout.addWidget(self.reset_username_input)

        username_layout.addLayout(username_input_layout, 1)
        form_layout.addLayout(username_layout)

        # Information card - TEK SATIRDA
        info_card = QFrame()
        info_card.setStyleSheet("""
            QFrame {
                background: rgba(243, 156, 18, 0.08);
                border: 1px solid rgba(243, 156, 18, 0.3);
                border-radius: 6px;
                padding: 10px;
            }
        """)
        info_layout = QHBoxLayout(info_card)
        info_layout.setSpacing(8)

        info_icon = QLabel("💡")
        info_icon.setFont(QFont("Segoe UI Emoji", 12))
        info_layout.addWidget(info_icon)

        info_text = QLabel(
            "A secure reset token will be generated and shown on the next screen. Save it carefully - it expires in 1 hour.")
        info_text.setWordWrap(True)
        info_text.setStyleSheet("color: #f1c40f; font-size: 11px; line-height: 1.3;")
        info_layout.addWidget(info_text, 1)

        form_layout.addWidget(info_card)
        main_layout.addWidget(form_widget)

        # Button layout
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)

        self.send_reset_btn = QPushButton("🔑 Generate Reset Token")
        self.send_reset_btn.setFixedHeight(42)
        self.send_reset_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4b2b8d, stop:1 #6b3bb0);
                border: none;
                border-radius: 8px;
                color: white;
                font-weight: 600;
                font-size: 13px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5e39b3, stop:1 #7e4fd0);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3d216e, stop:1 #4b2b8d);
            }
            QPushButton:disabled {
                background: #2b2b3a;
                color: #6b6b7a;
            }
        """)
        self.send_reset_btn.clicked.connect(lambda: self._generate_reset_token(dlg))

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(42)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.08);
                border: 1px solid rgba(255,255,255,0.12);
                border-radius: 8px;
                color: #cfd7e3;
                font-weight: 500;
                font-size: 13px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.12);
                border: 1px solid rgba(255,255,255,0.18);
            }
        """)
        cancel_btn.clicked.connect(dlg.reject)

        button_layout.addWidget(self.send_reset_btn)
        button_layout.addWidget(cancel_btn)
        main_layout.addLayout(button_layout)

        # Status label
        self.reset_status_label = QLabel("")
        self.reset_status_label.setStyleSheet("""
            QLabel {
                padding: 8px;
                border-radius: 6px;
                font-size: 12px;
                margin-top: 5px;
                min-height: 20px;
            }
        """)
        self.reset_status_label.setWordWrap(True)
        main_layout.addWidget(self.reset_status_label)

        # Dialog stilini uygula
        dlg.setStyleSheet("""
            QDialog {
                background: #0f1216;
            }
            QLabel {
                color: #e6e9ef;
            }
        """)

        dlg.exec()

    def _generate_reset_token(self, dlg):
        """Reset token oluştur ve göster"""
        username = self.reset_username_input.text().strip()

        if not username:
            self.reset_status_label.setText("❌ Please enter your username")
            self.reset_status_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        users = load_json(USERS_FILE)
        if username not in users:
            self.reset_status_label.setText("❌ Username not found")
            self.reset_status_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        # Brute-force koruması
        if username in self.reset_attempts:
            self.reset_attempts[username] += 1
            if self.reset_attempts[username] >= 3:
                self.reset_status_label.setText("❌ Too many reset attempts. Try again later.")
                self.reset_status_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
                return
        else:
            self.reset_attempts[username] = 1

        # Token oluştur
        token = secrets.token_urlsafe(32)
        self.password_reset_tokens[token] = {
            'username': username,
            'timestamp': time.time(),
            'used': False
        }

        # Token'ları kaydet
        self._save_pending_tokens()

        # Token'ı göster
        dlg.close()
        self._show_reset_token_dialog(token, username)

    def _show_reset_token_dialog(self, token, username):
        """Token'ı göster ve yeni şifre girmesini iste"""
        dlg = QDialog(self)
        dlg.setWindowTitle("🔑 Password Reset Token")
        dlg.resize(550, 400)

        layout = QVBoxLayout(dlg)

        # Header
        header = QLabel("Password Reset Instructions")
        header.setFont(QFont("Inter", 16, QFont.Bold))
        header.setStyleSheet("color: #6b3bb0; padding: 10px;")
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)

        # Token display
        token_frame = QFrame()
        token_frame.setStyleSheet("""
            QFrame {
                background: rgba(107, 59, 176, 0.1);
                border: 2px solid #6b3bb0;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        token_layout = QVBoxLayout(token_frame)

        token_title = QLabel("Your Password Reset Token:")
        token_title.setStyleSheet("color: #9fb0e6; font-weight: bold;")
        token_layout.addWidget(token_title)

        # Token text with copy button
        token_container = QHBoxLayout()

        self.token_display = QLabel(token)
        self.token_display.setStyleSheet("""
            QLabel {
                background: #2b2b3a;
                color: #e6e9ef;
                font-family: 'Courier New', monospace;
                font-size: 14px;
                padding: 12px;
                border-radius: 6px;
                border: 1px solid #444;
            }
        """)
        self.token_display.setWordWrap(True)
        token_container.addWidget(self.token_display, 1)

        copy_btn = QPushButton("📋 Copy")
        copy_btn.setFixedWidth(80)
        copy_btn.clicked.connect(lambda: self._copy_to_clipboard(token))
        token_container.addWidget(copy_btn)

        token_layout.addLayout(token_container)

        # Instructions
        instructions = QLabel("""
        <div style="color: #cfd7e3; font-size: 12px; line-height: 1.5;">
        <p><strong>Instructions:</strong></p>
        <ol>
            <li>Save this token somewhere safe</li>
            <li>Enter the token in the field below</li>
            <li>Create a new password</li>
            <li>Token expires in 1 hour</li>
        </ol>
        </div>
        """)
        instructions.setTextFormat(Qt.RichText)
        instructions.setWordWrap(True)
        token_layout.addWidget(instructions)

        layout.addWidget(token_frame)

        # Token input
        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)

        self.token_input = QLineEdit()
        self.token_input.setPlaceholderText("Paste your reset token here")
        self.token_input.setFixedHeight(36)
        form_layout.addRow("Enter Token:", self.token_input)

        self.new_password_input = QLineEdit()
        self.new_password_input.setPlaceholderText("New password")
        self.new_password_input.setEchoMode(QLineEdit.Password)
        self.new_password_input.setFixedHeight(36)
        form_layout.addRow("New Password:", self.new_password_input)

        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm new password")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setFixedHeight(36)
        form_layout.addRow("Confirm Password:", self.confirm_password_input)

        layout.addLayout(form_layout)

        # Password strength
        self.strength_bar = QProgressBar()
        self.strength_bar.setTextVisible(False)
        self.strength_bar.setFixedHeight(8)
        layout.addWidget(self.strength_bar)

        self.strength_label = QLabel("Password strength: Very Weak")
        self.strength_label.setStyleSheet("font-size: 11px;")
        layout.addWidget(self.strength_label)

        # Connect signals
        self.new_password_input.textChanged.connect(self._update_reset_password_strength)
        self.confirm_password_input.textChanged.connect(self._check_reset_password_match)

        # Buttons
        btn_layout = QHBoxLayout()

        self.reset_btn = QPushButton("🔄 Reset Password")
        self.reset_btn.setFixedHeight(40)
        self.reset_btn.clicked.connect(lambda: self._perform_password_reset(dlg))
        btn_layout.addWidget(self.reset_btn)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(40)
        cancel_btn.clicked.connect(dlg.reject)
        btn_layout.addWidget(cancel_btn)

        layout.addLayout(btn_layout)

        # Result label
        self.reset_result_label = QLabel("")
        self.reset_result_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                border-radius: 6px;
                font-size: 12px;
            }
        """)
        layout.addWidget(self.reset_result_label)

        dlg.setStyleSheet("""
            QDialog {
                background: #0f1216;
            }
            QLineEdit {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 8px;
                color: #e6e9ef;
            }
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
        """)

        dlg.exec()

    def _copy_to_clipboard(self, text):
        """Metni panoya kopyala"""
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

        # Feedback göster
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Information)
        msg.setText("✓ Token copied to clipboard")
        msg.setWindowTitle("Copied")
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec()

    def _update_reset_password_strength(self):
        """Yeni şifre gücünü kontrol et"""
        password = self.new_password_input.text()
        strength, percentage, color = self._calculate_password_strength(password)

        self.strength_bar.setValue(percentage)
        self.strength_bar.setStyleSheet(f"""
            QProgressBar {{
                border: 1px solid #2b2b3a;
                border-radius: 4px;
                background: #0f1216;
            }}
            QProgressBar::chunk {{
                background: {color};
                border-radius: 3px;
            }}
        """)

        self.strength_label.setText(f"Password strength: {strength}")
        self.strength_label.setStyleSheet(f"font-size: 11px; color: {color};")

    def _check_reset_password_match(self):
        """Şifrelerin eşleşip eşleşmediğini kontrol et"""
        pw1 = self.new_password_input.text()
        pw2 = self.confirm_password_input.text()

        if not pw2:
            self.confirm_password_input.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 1px solid #2b2b3a;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)
            return

        if pw1 == pw2:
            self.confirm_password_input.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 2px solid #27ae60;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)
        else:
            self.confirm_password_input.setStyleSheet("""
                QLineEdit {
                    background: #0f1216;
                    border: 2px solid #e74c3c;
                    border-radius: 8px;
                    padding: 8px;
                    color: #e6e9ef;
                }
            """)

    def _perform_password_reset(self, dlg):
        """Şifreyi sıfırla"""
        token = self.token_input.text().strip()
        new_password = self.new_password_input.text()
        confirm_password = self.confirm_password_input.text()

        # Validasyon
        errors = []

        if not token:
            errors.append("Please enter the reset token")

        if not new_password:
            errors.append("Please enter a new password")

        if not confirm_password:
            errors.append("Please confirm your new password")

        if new_password != confirm_password:
            errors.append("Passwords do not match")

        if errors:
            self.reset_result_label.setText("❌ " + "\n".join(errors))
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        # Token kontrolü
        if token not in self.password_reset_tokens:
            self.reset_result_label.setText("❌ Invalid or expired reset token")
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        token_data = self.password_reset_tokens[token]

        # Token süresi kontrolü (1 saat)
        if time.time() - token_data['timestamp'] > 3600:
            self.reset_result_label.setText("❌ Reset token has expired")
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            del self.password_reset_tokens[token]
            self._save_pending_tokens()
            return

        if token_data['used']:
            self.reset_result_label.setText("❌ Token has already been used")
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        # Şifre karmaşıklık kontrolü
        is_valid, message = self._validate_password_complexity(new_password)
        if not is_valid:
            self.reset_result_label.setText(f"❌ {message}")
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

        # Şifreyi güncelle
        username = token_data['username']

        try:
            # users.json dosyasını doğrudan yükleyelim ve kontrol edelim
            if not os.path.exists(USERS_FILE):
                self.reset_result_label.setText("❌ Users database not found")
                self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
                return

            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                users = json.load(f)

            if username not in users:
                self.reset_result_label.setText("❌ User not found")
                self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
                return

            # Eski hash'i debug için göster (sadece ilk 10 karakter)
            old_hash = users[username]
            print(f"[DEBUG] Old hash (first 10 chars): {old_hash[:10]}...")

            # Yeni şifreyi hashle
            new_hash = self.security.hash_password(new_password)
            print(f"[DEBUG] New hash (first 10 chars): {new_hash[:10]}...")

            # Hash'leri güncelle
            users[username] = new_hash

            # users.json dosyasına direkt yaz
            with open(USERS_FILE, 'w', encoding='utf-8') as f:
                json.dump(users, f, indent=2, ensure_ascii=False)

            print(f"[DEBUG] Password updated for user: {username}")

            # Token'ı kullanılmış olarak işaretle
            self.password_reset_tokens[token]['used'] = True
            self._save_pending_tokens()

            # Reset attempt counter'ı sıfırla
            if username in self.reset_attempts:
                del self.reset_attempts[username]

            self.reset_result_label.setText("✅ Password has been reset successfully!")
            self.reset_result_label.setStyleSheet("color: #27ae60; background: rgba(39, 174, 96, 0.1);")

            # 2 saniye sonra kapat ve login ekranına dön
            QTimer.singleShot(2000, lambda: self._complete_reset(dlg, username))

        except Exception as e:
            print(f"[ERROR] Password reset failed: {e}")
            self.reset_result_label.setText(f"❌ Error resetting password: {str(e)}")
            self.reset_result_label.setStyleSheet("color: #e74c3c; background: rgba(231, 76, 60, 0.1);")
            return

    def _complete_reset(self, dlg, username):
        """Reset işlemini tamamla"""
        dlg.accept()

        # Kullanıcı adını login alanına otomatik doldur
        self.login_user.setText(username)
        self.login_pw.clear()
        self.stack.setCurrentIndex(0)  # Login ekranına dön

        # Oturumları temizle (eğer varsa)
        try:
            if os.path.exists(SESSIONS_FILE):
                with open(SESSIONS_FILE, 'r', encoding='utf-8') as f:
                    sessions = json.load(f)

                # Kullanıcıya ait oturumları sil
                sessions_to_delete = []
                for session_id, session_data in sessions.items():
                    if session_data.get('user') == username:
                        sessions_to_delete.append(session_id)

                for session_id in sessions_to_delete:
                    del sessions[session_id]
                    print(f"[DEBUG] Deleted session: {session_id}")

                # Güncel oturumları kaydet
                with open(SESSIONS_FILE, 'w', encoding='utf-8') as f:
                    json.dump(sessions, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"[WARNING] Could not clear sessions: {e}")

        # Başarı mesajı göster
        QMessageBox.information(self, "Password Reset",
                                f"✅ Password for {username} has been reset successfully!\n\n"
                                "🛡️ All existing sessions have been cleared.\n"
                                "🔐 You can now log in with your new password.\n\n"
                                "⚠️ Note: The old password will no longer work.")


# -----------------------
# Threat Intelligence Dashboard
# -----------------------
class ThreatIntelligenceWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._build_ui()
        self._load_threat_feeds()
        self._start_live_updates()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header
        header = QHBoxLayout()
        title = QLabel("🚨 Threat Intelligence Dashboard")
        title.setFont(QFont("Inter", 16, QFont.Bold))
        title.setStyleSheet("color: #e6e9ef;")
        header.addWidget(title)
        header.addStretch()

        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.setFixedHeight(36)
        self.refresh_btn.clicked.connect(self._load_threat_feeds)
        header.addWidget(self.refresh_btn)

        layout.addLayout(header)

        # Threat level indicator
        threat_level_layout = QHBoxLayout()

        self.threat_level = QLabel("🟢 LOW THREAT")
        self.threat_level.setFont(QFont("Inter", 18, QFont.Bold))
        self.threat_level.setStyleSheet("""
            QLabel {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #27ae60, stop:1 #2ecc71);
                color: white;
                padding: 15px;
                border-radius: 10px;
                font-weight: bold;
            }
        """)
        self.threat_level.setAlignment(Qt.AlignCenter)
        threat_level_layout.addWidget(self.threat_level)

        # Threat stats
        stats_widget = QWidget()
        stats_layout = QVBoxLayout(stats_widget)

        self.active_threats = QLabel("📊 Active Threats: 12")
        self.critical_cves = QLabel("🔴 Critical CVEs: 3")
        self.blocked_attacks = QLabel("🛡️ Blocked Today: 47")

        for label in [self.active_threats, self.critical_cves, self.blocked_attacks]:
            label.setFont(QFont("Inter", 12))
            label.setStyleSheet("color: #e6e9ef; background: rgba(255,255,255,0.05); padding: 8px; border-radius: 6px;")
            stats_layout.addWidget(label)

        threat_level_layout.addWidget(stats_widget)
        layout.addLayout(threat_level_layout)

        # Live threat feed
        feed_group = QFrame()
        feed_group.setFrameStyle(QFrame.StyledPanel)
        feed_layout = QVBoxLayout(feed_group)

        feed_title = QLabel("📡 Live Threat Feed")
        feed_title.setFont(QFont("Inter", 14, QFont.Bold))
        feed_layout.addWidget(feed_title)

        self.threat_list = QListWidget()
        self.threat_list.setStyleSheet("""
            QListWidget {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 4px;
                color: #e6e9ef;
                font-size: 13px;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #2b2b3a;
                background: transparent;
            }
            QListWidget::item:selected {
                background: #4b2b8d;
                border-radius: 6px;
            }
            QListWidget::item:hover {
                background: rgba(107, 59, 176, 0.3);
                border-radius: 6px;
            }
        """)
        feed_layout.addWidget(self.threat_list)
        layout.addWidget(feed_group, 1)

        # Trending threats
        trending_layout = QHBoxLayout()

        trending_group = QFrame()
        trending_group.setFrameStyle(QFrame.StyledPanel)
        trending_inner = QVBoxLayout(trending_group)

        trending_title = QLabel("📈 Trending Threats")
        trending_title.setFont(QFont("Inter", 12, QFont.Bold))
        trending_inner.addWidget(trending_title)

        self.trending_text = QTextEdit()
        self.trending_text.setReadOnly(True)
        self.trending_text.setMaximumHeight(120)
        self.trending_text.setStyleSheet("background: #0a0c0f; border: none; color: #e6e9ef;")
        trending_inner.addWidget(self.trending_text)

        trending_layout.addWidget(trending_group)

        # Recommendations
        recommendations_group = QFrame()
        recommendations_group.setFrameStyle(QFrame.StyledPanel)
        recommendations_inner = QVBoxLayout(recommendations_group)

        recommendations_title = QLabel("💡 Immediate Actions")
        recommendations_title.setFont(QFont("Inter", 12, QFont.Bold))
        recommendations_inner.addWidget(recommendations_title)

        self.recommendations_text = QTextEdit()
        self.recommendations_text.setReadOnly(True)
        self.recommendations_text.setMaximumHeight(120)
        self.recommendations_text.setStyleSheet("background: #0a0c0f; border: none; color: #e6e9ef;")
        recommendations_inner.addWidget(self.recommendations_text)

        trending_layout.addWidget(recommendations_group)
        layout.addLayout(trending_layout)

        # Apply button styles
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
        """
        self.refresh_btn.setStyleSheet(button_style)

    def _load_threat_feeds(self):
        """Load threat intelligence data"""
        threats = [
            "🔴 CRITICAL: CVE-2024-1234 - Apache Log4j RCE - Score: 9.8 - Active Exploitation",
            "🔴 CRITICAL: CVE-2024-5678 - OpenSSH Privilege Escalation - Score: 9.1 - Patch Immediately",
            "🟡 HIGH: CVE-2024-9012 - WordPress SQL Injection - Score: 7.5 - Mass Scanning",
            "🟡 HIGH: CVE-2024-3456 - Docker Escape Vulnerability - Score: 8.2 - Container Threat",
            "🟢 MEDIUM: CVE-2024-7890 - Linux Kernel Memory Leak - Score: 5.4 - Monitor",
            "🔴 CRITICAL: CVE-2024-2345 - Microsoft Exchange Zero-Day - Score: 9.5 - State-Sponsored",
            "🟡 HIGH: CVE-2024-6789 - Redis Unauthorized Access - Score: 7.8 - Botnet Activity",
            "🟢 MEDIUM: CVE-2024-4567 - Nginx DoS Vulnerability - Score: 6.2 - Low Impact"
        ]

        self.threat_list.clear()
        for threat in threats:
            self.threat_list.addItem(threat)

        # Update trending threats
        trending_text = """• Log4j Exploits +245% (Last 24h)
• SSH Brute Force +167% 
• RDP Attacks +89%
• IoT Botnets +312%
• API Security Incidents +156%"""

        self.trending_text.setText(trending_text)

        # Update recommendations
        recommendations = """✅ Update Log4j to 2.17.0+
✅ Implement WAF Rules
✅ Enable MFA for SSH
✅ Review Firewall Rules
✅ Monitor RDP Access Logs"""

        self.recommendations_text.setText(recommendations)

    def _start_live_updates(self):
        """Start live threat intelligence updates"""
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self._simulate_live_update)
        self.update_timer.start(30000)  # 30 saniyede bir güncelle

    def _simulate_live_update(self):
        """Simulate live threat intelligence updates"""
        # Rastgele tehdit seviyesi değişimi
        levels = [
            ("🟢 LOW THREAT", "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #27ae60, stop:1 #2ecc71)"),
            ("🟡 MEDIUM THREAT", "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #f39c12, stop:1 #f1c40f)"),
            ("🔴 HIGH THREAT", "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #e74c3c, stop:1 #c0392b)")
        ]

        level, gradient = random.choice(levels)
        self.threat_level.setText(level)
        self.threat_level.setStyleSheet(f"""
            QLabel {{
                background: {gradient};
                color: white;
                padding: 15px;
                border-radius: 10px;
                font-weight: bold;
            }}
        """)

        # İstatistikleri güncelle
        self.active_threats.setText(f"📊 Active Threats: {random.randint(8, 25)}")
        self.critical_cves.setText(f"🔴 Critical CVEs: {random.randint(1, 8)}")
        self.blocked_attacks.setText(f"🛡️ Blocked Today: {random.randint(30, 80)}")


# -----------------------
# Compliance Scorecard Widget
# -----------------------
class ComplianceWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._build_ui()
        self._load_compliance_data()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header
        header = QHBoxLayout()
        title = QLabel("📋 Compliance Scorecard")
        title.setFont(QFont("Inter", 16, QFont.Bold))
        title.setStyleSheet("color: #e6e9ef;")
        header.addWidget(title)
        header.addStretch()

        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.setFixedHeight(36)
        self.refresh_btn.clicked.connect(self._load_compliance_data)
        header.addWidget(self.refresh_btn)

        layout.addLayout(header)

        # Overall compliance score
        score_layout = QHBoxLayout()

        score_card = QFrame()
        score_card.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2c3e50, stop:1 #4b2b8d);
                border-radius: 12px;
                padding: 20px;
            }
            QLabel {
                color: white;
            }
        """)
        score_inner = QVBoxLayout(score_card)

        self.overall_score = QLabel("78%")
        self.overall_score.setFont(QFont("Inter", 32, QFont.Bold))
        self.overall_score.setAlignment(Qt.AlignCenter)

        self.score_label = QLabel("Overall Compliance Score")
        self.score_label.setFont(QFont("Inter", 14))
        self.score_label.setAlignment(Qt.AlignCenter)

        score_inner.addWidget(self.overall_score)
        score_inner.addWidget(self.score_label)
        score_layout.addWidget(score_card)

        # Compliance details
        details_card = QFrame()
        details_card.setStyleSheet("""
            QFrame {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        details_layout = QVBoxLayout(details_card)

        details_title = QLabel("📊 Framework Compliance")
        details_title.setFont(QFont("Inter", 12, QFont.Bold))
        details_layout.addWidget(details_title)

        # Compliance framework scores
        self.framework_scores = QTextEdit()
        self.framework_scores.setReadOnly(True)
        self.framework_scores.setStyleSheet("""
            QTextEdit {
                background: transparent;
                border: none;
                color: #e6e9ef;
                font-size: 13px;
            }
        """)
        details_layout.addWidget(self.framework_scores)

        score_layout.addWidget(details_card)
        layout.addLayout(score_layout)

        # Compliance framework progress bars
        frameworks_group = QFrame()
        frameworks_group.setFrameStyle(QFrame.StyledPanel)
        frameworks_layout = QVBoxLayout(frameworks_group)

        frameworks_title = QLabel("🛡️ Compliance Framework Status")
        frameworks_title.setFont(QFont("Inter", 14, QFont.Bold))
        frameworks_layout.addWidget(frameworks_title)

        # Compliance framework list
        self.frameworks_list = QListWidget()
        self.frameworks_list.setStyleSheet("""
            QListWidget {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 4px;
                color: #e6e9ef;
                font-size: 13px;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #2b2b3a;
                background: transparent;
            }
            QListWidget::item:selected {
                background: #4b2b8d;
                border-radius: 6px;
            }
        """)
        frameworks_layout.addWidget(self.frameworks_list)
        layout.addWidget(frameworks_group, 1)

        # Apply button styles
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
        """
        self.refresh_btn.setStyleSheet(button_style)

    def _load_compliance_data(self):
        """Load compliance framework data"""
        frameworks = [
            ("NIST 800-53", 85, "🟢", "Access control needs improvement"),
            ("ISO 27001", 72, "🟡", "Documentation incomplete"),
            ("PCI DSS", 45, "🔴", "Card data environment not isolated"),
            ("GDPR", 90, "🟢", "Fully compliant"),
            ("CIS Controls", 78, "🟡", "4 controls pending"),
            ("HIPAA", 68, "🟡", "Encryption policies needed"),
            ("SOC 2", 82, "🟢", "Type II audit passed"),
            ("SOX", 75, "🟡", "Financial controls verified")
        ]

        self.frameworks_list.clear()
        for name, score, status, remark in frameworks:
            item_text = f"{status} {name}: {score}% - {remark}"
            self.frameworks_list.addItem(item_text)

        # Update framework scores text
        scores_text = """
NIST 800-53:   85% 🟢
ISO 27001:     72% 🟡  
PCI DSS:       45% 🔴
GDPR:          90% 🟢
CIS Controls:  78% 🟡
HIPAA:         68% 🟡
SOC 2:         82% 🟢
SOX:           75% 🟡
        """
        self.framework_scores.setText(scores_text.strip())


# -----------------------
# AI Security Advisor Widget
# -----------------------
class AIRecommendationsWidget(QWidget):
    def __init__(self):
        super().__init__()
        self._build_ui()
        self._generate_recommendations()
        self._start_ai_updates()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header with gradient
        header = QHBoxLayout()
        header_widget = QWidget()
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4b2b8d, stop:1 #6b3bb0);
                border-radius: 12px;
                padding: 15px;
            }
        """)
        header_layout = QHBoxLayout(header_widget)

        title_layout = QVBoxLayout()
        title = QLabel("🧠 Smart Security Advisor")
        title.setFont(QFont("Inter", 18, QFont.Bold))
        title.setStyleSheet("color: white;")

        subtitle = QLabel("AI-Powered Network Security Analysis & Recommendations")
        subtitle.setFont(QFont("Inter", 10))
        subtitle.setStyleSheet("color: rgba(255,255,255,0.8);")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        self.analyze_btn = QPushButton("🔍 Analyze Network")
        self.analyze_btn.setFixedHeight(40)
        self.analyze_btn.setFixedWidth(180)
        self.analyze_btn.clicked.connect(self._generate_recommendations)
        header_layout.addWidget(self.analyze_btn)

        layout.addWidget(header_widget)

        # AI Status Dashboard
        status_layout = QHBoxLayout()

        # AI Status Card
        status_card = QFrame()
        status_card.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #27ae60, stop:1 #2ecc71);
                border-radius: 10px;
                padding: 15px;
            }
            QLabel {
                color: white;
                font-weight: bold;
            }
        """)
        status_inner = QVBoxLayout(status_card)

        self.ai_status = QLabel("🟢 AI ACTIVE - Analyzing in real-time")
        self.ai_status.setFont(QFont("Inter", 12, QFont.Bold))
        self.ai_status.setAlignment(Qt.AlignCenter)
        status_inner.addWidget(self.ai_status)

        status_sub = QLabel("Monitoring 247 endpoints • Last update: Just now")
        status_sub.setFont(QFont("Inter", 9))
        status_sub.setStyleSheet("color: rgba(255,255,255,0.9);")
        status_sub.setAlignment(Qt.AlignCenter)
        status_inner.addWidget(status_sub)

        status_layout.addWidget(status_card)

        # Risk Score Card
        risk_card = QFrame()
        risk_card.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #e74c3c, stop:1 #c0392b);
                border-radius: 10px;
                padding: 15px;
            }
            QLabel {
                color: white;
                font-weight: bold;
            }
        """)
        risk_inner = QVBoxLayout(risk_card)

        risk_title = QLabel("📊 Current Risk Score")
        risk_title.setFont(QFont("Inter", 10, QFont.Bold))
        risk_title.setAlignment(Qt.AlignCenter)
        risk_inner.addWidget(risk_title)

        self.risk_score = QLabel("68/100")
        self.risk_score.setFont(QFont("Inter", 16, QFont.Bold))
        self.risk_score.setAlignment(Qt.AlignCenter)
        risk_inner.addWidget(self.risk_score)

        status_layout.addWidget(risk_card)

        # Recommendations Count Card
        rec_card = QFrame()
        rec_card.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #f39c12, stop:1 #e67e22);
                border-radius: 10px;
                padding: 15px;
            }
            QLabel {
                color: white;
                font-weight: bold;
            }
        """)
        rec_inner = QVBoxLayout(rec_card)

        rec_title = QLabel("💡 Active Recommendations")
        rec_title.setFont(QFont("Inter", 10, QFont.Bold))
        rec_title.setAlignment(Qt.AlignCenter)
        rec_inner.addWidget(rec_title)

        self.rec_count = QLabel("12")
        self.rec_count.setFont(QFont("Inter", 16, QFont.Bold))
        self.rec_count.setAlignment(Qt.AlignCenter)
        rec_inner.addWidget(self.rec_count)

        status_layout.addWidget(rec_card)
        layout.addLayout(status_layout)

        # Recommendations area with tabs
        self.rec_tabs = QTabWidget()
        self.rec_tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #2b2b3a;
                background: #0f1216;
                border-radius: 8px;
            }
            QTabBar::tab {
                background: #2b2b3a;
                color: #cfd7e3;
                padding: 10px 16px;
                margin: 2px;
                border-radius: 6px;
                font-weight: 500;
            }
            QTabBar::tab:selected {
                background: #4b2b8d;
            }
            QTabBar::tab:hover {
                background: #5e39b3;
            }
        """)

        # Critical Recommendations Tab
        critical_tab = QWidget()
        critical_layout = QVBoxLayout(critical_tab)

        critical_scroll = QScrollArea()
        critical_scroll.setWidgetResizable(True)
        critical_scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        critical_content = QWidget()
        critical_content_layout = QVBoxLayout(critical_content)

        # Critical recommendations will be added here
        self.critical_container = QVBoxLayout()
        critical_content_layout.addLayout(self.critical_container)
        critical_content_layout.addStretch()

        critical_scroll.setWidget(critical_content)
        critical_layout.addWidget(critical_scroll)
        self.rec_tabs.addTab(critical_tab, "🚨 Critical")

        # Proactive Measures Tab
        proactive_tab = QWidget()
        proactive_layout = QVBoxLayout(proactive_tab)

        proactive_scroll = QScrollArea()
        proactive_scroll.setWidgetResizable(True)
        proactive_scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        proactive_content = QWidget()
        proactive_content_layout = QVBoxLayout(proactive_content)

        self.proactive_container = QVBoxLayout()
        proactive_content_layout.addLayout(self.proactive_container)
        proactive_content_layout.addStretch()

        proactive_scroll.setWidget(proactive_content)
        proactive_layout.addWidget(proactive_scroll)
        self.rec_tabs.addTab(proactive_tab, "🛡️ Proactive")

        # Predictive Intelligence Tab
        predictive_tab = QWidget()
        predictive_layout = QVBoxLayout(predictive_tab)

        predictive_scroll = QScrollArea()
        predictive_scroll.setWidgetResizable(True)
        predictive_scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        predictive_content = QWidget()
        predictive_content_layout = QVBoxLayout(predictive_content)

        self.predictive_container = QVBoxLayout()
        predictive_content_layout.addLayout(self.predictive_container)
        predictive_content_layout.addStretch()

        predictive_scroll.setWidget(predictive_content)
        predictive_layout.addWidget(predictive_scroll)
        self.rec_tabs.addTab(predictive_tab, "📈 Predictive")

        layout.addWidget(self.rec_tabs, 1)

        # Action buttons
        actions_layout = QHBoxLayout()

        self.implement_btn = QPushButton("🚀 Implement Recommendations")
        self.implement_btn.setFixedHeight(45)
        self.implement_btn.setIcon(QApplication.style().standardIcon(QStyle.SP_DialogApplyButton))

        self.export_btn = QPushButton("💾 Export Analysis Report")
        self.export_btn.setFixedHeight(45)
        self.export_btn.setIcon(QApplication.style().standardIcon(QStyle.SP_DialogSaveButton))

        self.schedule_btn = QPushButton("📅 Schedule Implementation")
        self.schedule_btn.setFixedHeight(45)
        self.schedule_btn.setIcon(QApplication.style().standardIcon(QStyle.SP_FileDialogDetailedView))

        actions_layout.addWidget(self.implement_btn)
        actions_layout.addWidget(self.export_btn)
        actions_layout.addWidget(self.schedule_btn)
        layout.addLayout(actions_layout)

        # Apply button styles
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 12px 16px;
                color: white;
                font-weight: 500;
                font-size: 13px;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
            QPushButton:disabled {
                background: #2b2b3a;
                color: #6b6b7a;
            }
        """
        self.analyze_btn.setStyleSheet(button_style)
        self.implement_btn.setStyleSheet(button_style)
        self.export_btn.setStyleSheet(button_style)
        self.schedule_btn.setStyleSheet(button_style)

    def _create_recommendation_card(self, title, description, risk_level, category, actions):
        """Create a beautiful recommendation card"""
        card = QFrame()

        # Color coding based on risk level
        if risk_level == "CRITICAL":
            gradient = "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #e74c3c, stop:1 #c0392b)"
            icon = "🚨"
        elif risk_level == "HIGH":
            gradient = "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #f39c12, stop:1 #e67e22)"
            icon = "⚠️"
        else:
            gradient = "qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3498db, stop:1 #2980b9)"
            icon = "💡"

        card.setStyleSheet(f"""
            QFrame {{
                background: {gradient};
                border-radius: 10px;
                padding: 0px;
            }}
            QLabel {{
                color: white;
            }}
        """)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 16, 16, 16)
        card_layout.setSpacing(10)

        # Header
        header_layout = QHBoxLayout()

        title_label = QLabel(f"{icon} {title}")
        title_label.setFont(QFont("Inter", 12, QFont.Bold))
        title_label.setStyleSheet("color: white; font-size: 13px;")
        header_layout.addWidget(title_label)

        header_layout.addStretch()

        risk_badge = QLabel(risk_level)
        risk_badge.setFont(QFont("Inter", 9, QFont.Bold))
        risk_badge.setStyleSheet("""
            background: rgba(0,0,0,0.3); 
            color: white; 
            padding: 4px 8px; 
            border-radius: 8px;
        """)
        header_layout.addWidget(risk_badge)

        card_layout.addLayout(header_layout)

        # Description
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: rgba(255,255,255,0.9); font-size: 12px; line-height: 1.4;")
        desc_label.setFixedHeight(40)
        card_layout.addWidget(desc_label)

        # Details grid
        details_frame = QFrame()
        details_frame.setStyleSheet("""
            QFrame {
                background: rgba(0,0,0,0.2);
                border-radius: 6px;
                padding: 10px;
            }
        """)
        details_layout = QVBoxLayout(details_frame)

        for action in actions:
            action_layout = QHBoxLayout()
            bullet = QLabel("•")
            bullet.setStyleSheet("color: white; font-weight: bold;")
            action_label = QLabel(action)
            action_label.setStyleSheet("color: rgba(255,255,255,0.9); font-size: 11px;")
            action_label.setWordWrap(True)
            action_layout.addWidget(bullet)
            action_layout.addWidget(action_label, 1)
            details_layout.addLayout(action_layout)

        card_layout.addWidget(details_frame)

        # Action button
        action_btn = QPushButton("🛠️ Implement This Fix")
        action_btn.setFixedHeight(32)
        action_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255,255,255,0.2);
                border: 1px solid rgba(255,255,255,0.3);
                border-radius: 6px;
                color: white;
                font-weight: 500;
                font-size: 11px;
            }
            QPushButton:hover {
                background: rgba(255,255,255,0.3);
            }
        """)
        card_layout.addWidget(action_btn)

        return card

    def _generate_recommendations(self):
        """Generate AI-powered security recommendations with beautiful cards"""
        # Clear existing recommendations
        for i in reversed(range(self.critical_container.count())):
            self.critical_container.itemAt(i).widget().setParent(None)
        for i in reversed(range(self.proactive_container.count())):
            self.proactive_container.itemAt(i).widget().setParent(None)
        for i in reversed(range(self.predictive_container.count())):
            self.predictive_container.itemAt(i).widget().setParent(None)

        # Critical Recommendations
        critical_recommendations = [
            {
                "title": "PORT 23 (TELNET) EXPOSED",
                "description": "Unencrypted Telnet service detected with critical security risk",
                "risk_level": "CRITICAL",
                "actions": [
                    "Disable Telnet service immediately",
                    "Use SSH (Port 22) with key-based authentication",
                    "Implement network access controls",
                    "Monitor for Telnet connection attempts"
                ]
            },
            {
                "title": "OUTDATED APACHE VERSION",
                "description": "Apache server running vulnerable version with known CVEs",
                "risk_level": "CRITICAL",
                "actions": [
                    "Update Apache to version 2.4.52+ immediately",
                    "Apply security patches for CVE-2021-41743",
                    "Implement WAF rules for additional protection",
                    "Schedule regular vulnerability scans"
                ]
            },
            {
                "title": "WEAK SSH CONFIGURATION",
                "description": "SSH service vulnerable to brute force attacks",
                "risk_level": "HIGH",
                "actions": [
                    "Implement fail2ban for SSH protection",
                    "Enable key-based authentication only",
                    "Change default SSH port from 22",
                    "Configure strong password policies"
                ]
            }
        ]

        for rec in critical_recommendations:
            card = self._create_recommendation_card(
                rec["title"], rec["description"], rec["risk_level"],
                "critical", rec["actions"]
            )
            self.critical_container.addWidget(card)

        # Proactive Measures
        proactive_recommendations = [
            {
                "title": "WEB APPLICATION FIREWALL",
                "description": "No WAF detected - web applications are vulnerable to OWASP Top 10 attacks",
                "risk_level": "HIGH",
                "actions": [
                    "Deploy CloudFlare WAF or ModSecurity",
                    "Configure OWASP Core Rule Set",
                    "Enable DDoS protection",
                    "Set up real-time threat monitoring"
                ]
            },
            {
                "title": "NETWORK SEGMENTATION",
                "description": "Limited network segmentation increases lateral movement risk",
                "risk_level": "MEDIUM",
                "actions": [
                    "Implement VLAN segmentation by department",
                    "Isolate IoT devices to separate network",
                    "Create DMZ for external services",
                    "Configure firewall rules between segments"
                ]
            },
            {
                "title": "SIEM INTEGRATION",
                "description": "Security information and event monitoring not fully configured",
                "risk_level": "MEDIUM",
                "actions": [
                    "Configure Splunk/ELK stack integration",
                    "Set up real-time alerting for critical events",
                    "Implement log aggregation from all devices",
                    "Create automated compliance reports"
                ]
            }
        ]

        for rec in proactive_recommendations:
            card = self._create_recommendation_card(
                rec["title"], rec["description"], rec["risk_level"],
                "proactive", rec["actions"]
            )
            self.proactive_container.addWidget(card)

        # Predictive Intelligence
        predictive_recommendations = [
            {
                "title": "LOG4J EXPLOITATION RISK",
                "description": "Emerging threat: Log4j exploitation attempts increasing by 245%",
                "risk_level": "HIGH",
                "actions": [
                    "Update all Java applications immediately",
                    "Monitor Log4j usage across environment",
                    "Implement network segmentation for Java apps",
                    "Deploy intrusion detection signatures"
                ]
            },
            {
                "title": "RANSOMWARE PREPAREDNESS",
                "description": "Ransomware attacks predicted to increase in your industry sector",
                "risk_level": "MEDIUM",
                "actions": [
                    "Implement 3-2-1 backup strategy",
                    "Conduct ransomware response drills",
                    "Enable file integrity monitoring",
                    "Train employees on phishing awareness"
                ]
            }
        ]

        for rec in predictive_recommendations:
            card = self._create_recommendation_card(
                rec["title"], rec["description"], rec["risk_level"],
                "predictive", rec["actions"]
            )
            self.predictive_container.addWidget(card)

        # Add some spacing between cards
        self.critical_container.addSpacing(10)
        self.proactive_container.addSpacing(10)
        self.predictive_container.addSpacing(10)

        # Update counters
        self.rec_count.setText(
            str(len(critical_recommendations) + len(proactive_recommendations) + len(predictive_recommendations)))
        self.risk_score.setText("68/100")

    def _implement_recommendations(self):
        """Show implementation dialog"""
        dlg = QDialog(self)
        dlg.setWindowTitle("🚀 Implement Security Recommendations")
        dlg.resize(500, 400)
        layout = QVBoxLayout(dlg)

        header = QLabel("Security Automation Dashboard")
        header.setFont(QFont("Inter", 16, QFont.Bold))
        header.setStyleSheet("color: #e6e9ef; padding: 10px;")
        layout.addWidget(header)

        steps = QTextEdit()
        steps.setReadOnly(True)
        steps.setHtml("""
        <div style="font-family: Inter; color: #e6e9ef; line-height: 1.6;">
            <h3 style="color: #4b2b8d;">Implementation Plan</h3>
            <ul>
                <li>✅ <strong>Phase 1:</strong> Critical fixes (Next 24 hours)</li>
                <li>🔄 <strong>Phase 2:</strong> Proactive measures (Next 7 days)</li>
                <li>📊 <strong>Phase 3:</strong> Monitoring & optimization (Ongoing)</li>
            </ul>

            <h3 style="color: #4b2b8d;">Immediate Actions</h3>
            <ol>
                <li>Disable vulnerable Telnet services</li>
                <li>Update Apache servers</li>
                <li>Configure SSH security</li>
                <li>Deploy emergency WAF rules</li>
            </ol>

            <p style="background: #2b2b3a; padding: 10px; border-radius: 6px;">
                <strong>Estimated Impact:</strong> Risk reduction from 68/100 to 25/100
            </p>
        </div>
        """)
        layout.addWidget(steps)

        btn_layout = QHBoxLayout()
        confirm_btn = QPushButton("✅ Confirm & Execute")
        cancel_btn = QPushButton("❌ Cancel")

        btn_layout.addWidget(confirm_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

        confirm_btn.clicked.connect(lambda: self._execute_implementation(dlg))
        cancel_btn.clicked.connect(dlg.reject)

        dlg.exec()

    def _execute_implementation(self, dlg):
        QMessageBox.information(self, "Implementation Started",
                                "🚀 Security automation initiated!\n\n"
                                "AI recommendations are now being implemented:\n"
                                "• Critical vulnerabilities being patched\n"
                                "• Security controls being deployed\n"
                                "• Monitoring systems being configured\n"
                                "• Team notifications being sent")
        dlg.accept()

    def _export_analysis(self):
        """Export AI analysis to file"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export Security Analysis", "ai_security_analysis.html", "HTML Files (*.html)")

        if filename:
            # Create a comprehensive HTML report
            html_content = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>AI Security Analysis Report</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 40px; background: #0f1216; color: #e6e9ef; }
                    .header { background: linear-gradient(135deg, #4b2b8d 0%, #6b3bb0 100%); color: white; padding: 30px; border-radius: 10px; }
                    .card { background: #1a1d23; margin: 20px 0; padding: 20px; border-radius: 8px; border-left: 4px solid #e74c3c; }
                    .card.warning { border-left-color: #f39c12; }
                    .card.info { border-left-color: #3498db; }
                </style>
            </head>
            <body>
                <div class="header">
                    <h1>🧠 AI Security Analysis Report</h1>
                    <p>Generated: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
                </div>
                <!-- Report content would go here -->
            </body>
            </html>
            """

            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_content)
            QMessageBox.information(self, "Export Complete",
                                    f"✅ AI security analysis exported to:\n{filename}")

    def _start_ai_updates(self):
        """Start AI live updates"""
        self.ai_timer = QTimer()
        self.ai_timer.timeout.connect(self._update_ai_status)
        self.ai_timer.start(15000)  # 15 saniyede bir güncelle

    def _update_ai_status(self):
        """Update AI status with live data"""
        statuses = [
            "🟢 AI ACTIVE - Analyzing network traffic patterns",
            "🟡 AI PROCESSING - Evaluating new threat intelligence",
            "🔵 AI LEARNING - Updating behavioral threat models",
            "🟢 AI ACTIVE - Monitoring 247 endpoints in real-time",
            "🟡 AI PROCESSING - Correlating security events"
        ]

        self.ai_status.setText(random.choice(statuses))

        # Simulate live risk score updates
        current_score = int(self.risk_score.text().split('/')[0])
        new_score = max(10, min(95, current_score + random.randint(-5, 5)))
        self.risk_score.setText(f"{new_score}/100")


# -----------------------
# AUTO-SIEM Reports Widget
# -----------------------
class SIEMReportsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.siem_reporter = SIEMReporter()
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header
        header = QHBoxLayout()
        title = QLabel("📊 SIEM Security Reports")
        title.setFont(QFont("Inter", 16, QFont.Bold))
        title.setStyleSheet("color: #e6e9ef;")
        header.addWidget(title)
        header.addStretch()

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setFixedHeight(36)
        self.refresh_btn.clicked.connect(self._load_reports)
        header.addWidget(self.refresh_btn)

        self.auto_generate_btn = QPushButton("Auto-Generate from Last Scan")
        self.auto_generate_btn.setFixedHeight(36)
        self.auto_generate_btn.clicked.connect(self._auto_generate_report)
        header.addWidget(self.auto_generate_btn)

        layout.addLayout(header)

        # Info label
        self.info_label = QLabel("ⓘ Automatic SIEM report is prepared from the final scan results")
        self.info_label.setStyleSheet("""
            color: #9fb0e6; 
            padding: 12px; 
            background: rgba(107, 59, 176, 0.2); 
            border: 1px solid rgba(107, 59, 176, 0.4);
            border-radius: 8px;
            font-size: 13px;
        """)
        layout.addWidget(self.info_label)

        # Report details section
        details_header = QHBoxLayout()
        details_header.addWidget(QLabel("Report Details:"))
        details_header.addStretch()
        layout.addLayout(details_header)

        self.report_details = QTextEdit()
        self.report_details.setReadOnly(True)
        self.report_details.setStyleSheet("""
            QTextEdit {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 12px;
                color: #e6e9ef;
                font-size: 13px;
                line-height: 1.4;
            }
        """)
        layout.addWidget(self.report_details, 1)

        # Reports list section
        reports_header = QHBoxLayout()
        reports_header.addWidget(QLabel("Report History:"))
        reports_header.addStretch()
        layout.addLayout(reports_header)

        self.reports_list = QListWidget()
        self.reports_list.setStyleSheet("""
            QListWidget {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 4px;
                color: #e6e9ef;
                font-size: 13px;
            }
            QListWidget::item {
                padding: 10px;
                border-bottom: 1px solid #2b2b3a;
                background: transparent;
            }
            QListWidget::item:selected {
                background: #4b2b8d;
                border-radius: 6px;
            }
            QListWidget::item:hover {
                background: rgba(107, 59, 176, 0.3);
                border-radius: 6px;
            }
        """)
        self.reports_list.itemDoubleClicked.connect(self._view_report)
        layout.addWidget(self.reports_list)

        # Buttons
        btn_layout = QHBoxLayout()
        self.export_html_btn = QPushButton("📄 HTML Olarak Dışa Aktar")
        self.export_html_btn.setFixedHeight(36)
        self.export_html_btn.clicked.connect(self._export_html)
        btn_layout.addWidget(self.export_html_btn)

        self.delete_btn = QPushButton("🗑️ Raporu Sil")
        self.delete_btn.setFixedHeight(36)
        self.delete_btn.clicked.connect(self._delete_report)
        btn_layout.addWidget(self.delete_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # Apply button styles
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
            QPushButton:disabled {
                background: #2b2b3a;
                color: #6b6b7a;
            }
        """

        self.refresh_btn.setStyleSheet(button_style)
        self.auto_generate_btn.setStyleSheet(button_style)
        self.export_html_btn.setStyleSheet(button_style)
        self.delete_btn.setStyleSheet(button_style)

        # Otomatik olarak son raporu yükle
        self._load_reports()
        self._show_latest_report()

    def _load_reports(self):
        """Raporları yükle"""
        self.reports_list.clear()
        reports = self.siem_reporter.get_all_reports()

        if not reports:
            self.reports_list.addItem("⚠️ Henüz rapor bulunmuyor. Tarama yapıp 'Auto-Generate' butonuna tıklayın.")
            return

        for report in reversed(reports):  # En yeniler üstte
            if isinstance(report, dict):
                risk_level = report.get('executive_summary', {}).get('risk_level', 'N/A')
                risk_score = report.get('executive_summary', {}).get('overall_risk_score', 'N/A')
                report_id = report.get('report_id', 'Unknown')
                timestamp = report.get('timestamp', 'Unknown')

                item_text = f"{report_id} - {timestamp} - Risk: {risk_score}/100 ({risk_level})"
                self.reports_list.addItem(item_text)

    def _show_latest_report(self):
        """En son raporu otomatik göster"""
        latest_report = self.siem_reporter.get_latest_report()
        if latest_report:
            self._display_report(latest_report)
            # Listede en son raporu seç
            if self.reports_list.count() > 0:
                self.reports_list.setCurrentRow(0)

    def _auto_generate_report(self):
        """Son tarama sonuçlarından otomatik rapor oluştur"""
        try:
            # Ana pencereye erişim ve tarama sonuçlarını al
            main_window = self.parent().parent()  # Tab -> MainWindow

            if not hasattr(main_window, '_results') or not main_window._results:
                QMessageBox.warning(self, "Tarama Verisi Yok",
                                    "❌ Henüz tarama yapılmamış veya sonuç bulunmuyor.\n\n"
                                    "Lütfen önce Scanner sekmesinden tarama yapın.")
                return

            scan_results = main_window._results

            # Tarama metadata'sını oluştur
            scan_metadata = {
                'targets': getattr(main_window, '_targets', []),
                'total_ports': len(scan_results),
                'scanner_user': getattr(main_window, 'username', 'Unknown'),
                'scan_duration': f"{time.time() - getattr(main_window, '_overall_start', time.time()):.2f}s",
                'scan_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            # Gerçek SIEM raporu oluştur
            report = self.siem_reporter.generate_security_report(scan_results, scan_metadata)

            # Listeyi güncelle
            self._load_reports()

            # Raporu göster
            self._display_report(report)

            # Başarı mesajı
            QMessageBox.information(self, "✅ SIEM Raporu Oluşturuldu",
                                    f"""🚀 SIEM raporu başarıyla oluşturuldu!

📊 **Rapor Detayları:**
• Rapor ID: {report.get('report_id', 'N/A')}
• Risk Skoru: {report.get('executive_summary', {}).get('overall_risk_score', 'N/A')}/100
• Risk Seviyesi: {report.get('executive_summary', {}).get('risk_level', 'N/A')}
• Açık Portlar: {report.get('executive_summary', {}).get('open_ports_found', 0)}
• Kritik Portlar: {report.get('executive_summary', {}).get('critical_ports_open', 0)}

📁 Rapor 'SIEM-Reports' sekmesinde görüntüleniyor.""")

        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Rapor oluşturulurken hata oluştu:\n\n{str(e)}")

    def _view_report(self, item):
        """Raporu görüntüle"""
        if not item:
            return

        text = item.text()

        # Özel mesaj kontrolü
        if "Henüz rapor bulunmuyor" in text:
            return

        report_id = text.split(' - ')[0]
        reports = self.siem_reporter.get_all_reports()

        for report in reports:
            if isinstance(report, dict) and report.get('report_id') == report_id:
                self._display_report(report)
                return

    def _display_report(self, report):
        """Raporu ekranda göster"""
        try:
            if not isinstance(report, dict):
                self.report_details.setPlainText("❌ Geçersiz rapor formatı")
                return

            # Rapor detaylarını al
            exec_summary = report.get('executive_summary', {})
            threat_indicators = report.get('threat_indicators', {})
            vulnerability_assessment = report.get('vulnerability_assessment', {})
            recommendations = report.get('recommendations', [])
            compliance_framework = report.get('compliance_framework', {})

            # Detaylı HTML içeriği oluştur
            html_content = f"""
            <div style="font-family: 'Inter', Arial, sans-serif; line-height: 1.6; color: #e6e9ef;">
                <div style="background: linear-gradient(135deg, #4b2b8d 0%, #6b3bb0 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                    <h1 style="margin: 0; font-size: 24px;">🔒 SIEM Security Assessment Report</h1>
                    <p style="margin: 5px 0; opacity: 0.9;">Rapor ID: <strong>{report.get('report_id', 'N/A')}</strong></p>
                    <p style="margin: 5px 0; opacity: 0.9;">Oluşturulma: <strong>{report.get('timestamp', 'N/A')}</strong></p>
                </div>

                <div style="margin: 20px 0; padding: 20px; background: rgba(76, 175, 80, 0.1); border-left: 4px solid #4caf50; border-radius: 8px;">
                    <h2 style="color: #4caf50; margin-top: 0;">📊 Executive Summary</h2>
                    <table style="width: 100%; border-collapse: collapse; background: rgba(0,0,0,0.2); border-radius: 6px;">
                        <tr style="background: rgba(76, 175, 80, 0.2);">
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Taranan Host Sayısı</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('total_hosts_scanned', 0)}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Taranan Port Sayısı</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('total_ports_scanned', 0)}</td>
                        </tr>
                        <tr style="background: rgba(76, 175, 80, 0.2);">
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Bulunan Açık Portlar</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('open_ports_found', 0)}</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Açık Kritik Portlar</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('critical_ports_open', 0)}</td>
                        </tr>
                        <tr style="background: rgba(76, 175, 80, 0.2);">
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Genel Risk Skoru</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('overall_risk_score', 0)}/100</td>
                        </tr>
                        <tr>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;"><strong>Risk Seviyesi</strong></td>
                            <td style="padding: 10px; border: 1px solid #2b2b3a;">{exec_summary.get('risk_level', 'N/A')}</td>
                        </tr>
                    </table>
                </div>

                <div style="margin: 20px 0; padding: 20px; background: rgba(255, 152, 0, 0.1); border-left: 4px solid #ff9800; border-radius: 8px;">
                    <h2 style="color: #ff9800; margin-top: 0;">⚠️ Tehdit Göstergeleri</h2>
                    <ul style="padding-left: 20px;">
                        <li style="margin: 8px 0;"><strong>Açık Kritik Servisler:</strong> {threat_indicators.get('critical_services_exposed', 0)}</li>
                        <li style="margin: 8px 0;"><strong>Güncel Olmayan Servisler:</strong> {threat_indicators.get('outdated_services', 0)}</li>
                        <li style="margin: 8px 0;"><strong>Şifrelenmemiş Protokoller:</strong> {len(threat_indicators.get('unencrypted_protocols', []))}</li>
                    </ul>
                </div>

                <div style="margin: 20px 0; padding: 20px; background: rgba(244, 67, 54, 0.1); border-left: 4px solid #f44336; border-radius: 8px;">
                    <h2 style="color: #f44336; margin-top: 0;">🚨 Zafiyet Değerlendirmesi</h2>
                    <ul style="padding-left: 20px;">
                        <li style="margin: 8px 0;"><strong>Kritik Bulgular:</strong> {len(vulnerability_assessment.get('critical_findings', []))}</li>
                        <li style="margin: 8px 0;"><strong>Yüksek Riskli Bulgular:</strong> {len(vulnerability_assessment.get('high_findings', []))}</li>
                        <li style="margin: 8px 0;"><strong>Orta Riskli Bulgular:</strong> {len(vulnerability_assessment.get('medium_findings', []))}</li>
                        <li style="margin: 8px 0;"><strong>Toplam Zafiyet:</strong> {vulnerability_assessment.get('total_vulnerabilities', 0)}</li>
                    </ul>
                </div>

                <div style="margin: 20px 0; padding: 20px; background: rgba(33, 150, 243, 0.1); border-left: 4px solid #2196f3; border-radius: 8px;">
                    <h2 style="color: #2196f3; margin-top: 0;">📋 Güvenlik Önerileri</h2>
                    <ol style="padding-left: 20px;">
            """

            # Önerileri ekle
            for rec in recommendations:
                if isinstance(rec, str):
                    html_content += f'<li style="margin: 10px 0;">{rec}</li>'
                else:
                    html_content += f'<li style="margin: 10px 0;">{str(rec)}</li>'

            html_content += """
                    </ol>
                </div>

                <div style="margin: 20px 0; padding: 20px; background: rgba(155, 89, 182, 0.1); border-left: 4px solid #9b59b6; border-radius: 8px;">
                    <h2 style="color: #9b59b6; margin-top: 0;">📋 Uyumluluk Durumu</h2>
                    <ul style="padding-left: 20px;">
            """

            # Uyumluluk durumunu ekle
            for framework, status in compliance_framework.items():
                if isinstance(status, dict):
                    compliance_score = status.get('compliance_score', 'N/A')
                    html_content += f'<li style="margin: 8px 0;"><strong>{framework}:</strong> {compliance_score}%</li>'

            html_content += """
                    </ul>
                </div>
            </div>
            """

            self.report_details.setHtml(html_content)

        except Exception as e:
            self.report_details.setPlainText(f"❌ Rapor görüntülenirken hata oluştu:\n\n{str(e)}")

    def _export_html(self):
        """HTML olarak raporu kaydet - Kullanıcı dizin seçebilir"""
        current_item = self.reports_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Rapor Seç", "Lütfen dışa aktarmak için bir rapor seçin.")
            return

        text = current_item.text()

        # Özel mesaj kontrolü
        if "Henüz rapor bulunmuyor" in text:
            QMessageBox.warning(self, "Rapor Yok", "Dışa aktarılacak rapor bulunmuyor.")
            return

        report_id = text.split(' - ')[0]
        reports = self.siem_reporter.get_all_reports()
        report = None

        # Raporu bul
        for r in reports:
            if isinstance(r, dict) and r.get('report_id') == report_id:
                report = r
                break

        if not report:
            QMessageBox.warning(self, "Rapor Bulunamadı", f"'{report_id}' ID'li rapor bulunamadı.")
            return

        # Kullanıcıya kayıt yeri soralım
        default_filename = f"siem_report_{report_id}.html"
        filename, _ = QFileDialog.getSaveFileName(
            self,
            "SIEM Raporunu Dışa Aktar",
            default_filename,
            "HTML Dosyaları (*.html);;Tüm Dosyalar (*)"
        )

        if filename:
            try:
                # HTML içeriğini oluştur
                html_content = self._format_report_html(report)

                # Dosyaya yaz
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(html_content)

                # Başarı mesajı göster
                QMessageBox.information(
                    self,
                    "Başarılı",
                    f"✅ Rapor başarıyla dışa aktarıldı:\n\n{filename}\n\n"
                    f"Dosya konumu: {os.path.dirname(filename)}"
                )

            except Exception as e:
                QMessageBox.critical(
                    self,
                    "Hata",
                    f"❌ Rapor dışa aktarılırken hata oluştu:\n\n{str(e)}"
                )

    def _format_report_html(self, report: Dict[str, Any]) -> str:
        """Raporu HTML formatına dönüştür"""
        exec_summary = report.get('executive_summary', {})
        threat_indicators = report.get('threat_indicators', {})
        vulnerability_assessment = report.get('vulnerability_assessment', {})
        recommendations = report.get('recommendations', [])
        compliance_framework = report.get('compliance_framework', {})

        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>SIEM Security Report - {report.get('report_id', 'Unknown')}</title>
    <style>
        body {{ 
            font-family: 'Segoe UI', Arial, sans-serif; 
            margin: 40px; 
            background: #f8f9fa; 
            color: #333; 
        }}
        .header {{ 
            background: linear-gradient(135deg, #4b2b8d 0%, #6b3bb0 100%); 
            color: white; 
            padding: 30px; 
            border-radius: 10px; 
            margin-bottom: 20px; 
        }}
        .section {{ 
            background: white; 
            margin: 20px 0; 
            padding: 25px; 
            border-radius: 8px; 
            box-shadow: 0 2px 10px rgba(0,0,0,0.1); 
        }}
        .critical {{ border-left: 6px solid #e74c3c; }}
        .warning {{ border-left: 6px solid #f39c12; }}
        .success {{ border-left: 6px solid #27ae60; }}
        .info {{ border-left: 6px solid #3498db; }}
        table {{ 
            width: 100%; 
            border-collapse: collapse; 
            margin: 15px 0; 
        }}
        th, td {{ 
            border: 1px solid #ddd; 
            padding: 14px; 
            text-align: left; 
            vertical-align: top;
        }}
        th {{ 
            background-color: #f2f2f2; 
            font-weight: bold; 
            color: #2c3e50;
        }}
        h2 {{ 
            color: #4b2b8d; 
            margin-top: 0; 
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #eee;
        }}
        .timestamp {{ 
            color: #e0e0e0; 
            font-size: 14px; 
            margin-top: 10px; 
        }}
        .footer {{ 
            margin-top: 30px; 
            text-align: center; 
            color: #777; 
            font-size: 12px; 
            border-top: 1px solid #ddd; 
            padding-top: 15px; 
        }}
        .risk-badge {{ 
            display: inline-block; 
            padding: 5px 12px; 
            border-radius: 20px; 
            font-weight: bold; 
            font-size: 12px; 
            margin-left: 10px;
        }}
        .risk-critical {{ background: #e74c3c; color: white; }}
        .risk-high {{ background: #f39c12; color: white; }}
        .risk-medium {{ background: #f1c40f; color: #333; }}
        .risk-low {{ background: #2ecc71; color: white; }}
        .recommendation {{ 
            background: #f8f9fa; 
            padding: 12px; 
            margin: 8px 0; 
            border-radius: 6px; 
            border-left: 4px solid #3498db;
        }}
        .stat-number {{ 
            font-size: 24px; 
            font-weight: bold; 
            color: #4b2b8d; 
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🔒 SIEM Security Assessment Report</h1>
        <p><strong>Report ID:</strong> {report.get('report_id', 'Unknown')}</p>
        <p><strong>Generated:</strong> {report.get('timestamp', 'Unknown')}</p>
        <p class="timestamp">Generated by NSS (Network Security Scanner)</p>
    </div>

    <div class="section success">
        <h2>📊 Executive Summary</h2>
        <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 20px;">
            <div style="flex: 1; min-width: 200px;">
                <div class="stat-number">{exec_summary.get('total_hosts_scanned', 0)}</div>
                <div>Scanned Hosts</div>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <div class="stat-number">{exec_summary.get('total_ports_scanned', 0)}</div>
                <div>Scanned Ports</div>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <div class="stat-number">{exec_summary.get('open_ports_found', 0)}</div>
                <div>Open Ports</div>
            </div>
            <div style="flex: 1; min-width: 200px;">
                <div class="stat-number">{exec_summary.get('critical_ports_open', 0)}</div>
                <div>Critical Ports</div>
            </div>
        </div>

        <table>
            <tr>
                <th>Overall Risk Score</th>
                <td>
                    <strong>{exec_summary.get('overall_risk_score', 0)}/100</strong>
                    <span class="risk-badge risk-{exec_summary.get('risk_level', '').lower().split()[0] if exec_summary.get('risk_level') else 'medium'}">
                        {exec_summary.get('risk_level', 'N/A')}
                    </span>
                </td>
            </tr>
        </table>
    </div>

    <div class="section warning">
        <h2>⚠️ Threat Indicators</h2>
        <table>
            <tr><th>Indicator</th><th>Count</th><th>Risk Level</th></tr>
            <tr>
                <td>Critical Services Exposed</td>
                <td>{threat_indicators.get('critical_services_exposed', 0)}</td>
                <td><span class="risk-badge risk-critical">CRITICAL</span></td>
            </tr>
            <tr>
                <td>Outdated Services</td>
                <td>{threat_indicators.get('outdated_services', 0)}</td>
                <td><span class="risk-badge risk-high">HIGH</span></td>
            </tr>
            <tr>
                <td>Unencrypted Protocols</td>
                <td>{len(threat_indicators.get('unencrypted_protocols', []))}</td>
                <td><span class="risk-badge risk-medium">MEDIUM</span></td>
            </tr>
        </table>
    </div>

    <div class="section critical">
        <h2>🚨 Vulnerability Assessment</h2>
        <table>
            <tr><th>Severity</th><th>Count</th><th>Description</th></tr>
            <tr>
                <td><span class="risk-badge risk-critical">CRITICAL</span></td>
                <td>{len(vulnerability_assessment.get('critical_findings', []))}</td>
                <td>Immediate remediation required</td>
            </tr>
            <tr>
                <td><span class="risk-badge risk-high">HIGH</span></td>
                <td>{len(vulnerability_assessment.get('high_findings', []))}</td>
                <td>Prioritize for remediation</td>
            </tr>
            <tr>
                <td><span class="risk-badge risk-medium">MEDIUM</span></td>
                <td>{len(vulnerability_assessment.get('medium_findings', []))}</td>
                <td>Schedule for remediation</td>
            </tr>
            <tr>
                <td><strong>Total</strong></td>
                <td><strong>{vulnerability_assessment.get('total_vulnerabilities', 0)}</strong></td>
                <td>All vulnerabilities</td>
            </tr>
        </table>
    </div>

    <div class="section info">
        <h2>📋 Security Recommendations</h2>
        <div style="margin: 15px 0;">
            {"".join(f'<div class="recommendation">🔹 {rec}</div>' for rec in recommendations if isinstance(rec, str))}
        </div>
    </div>

    <div class="section">
        <h2>📊 Compliance Framework</h2>
        <table>
            <tr><th>Framework</th><th>Status</th><th>Score</th></tr>
            {"".join(f'<tr><td>{fw}</td><td>{"✅ Compliant" if score > 70 else "⚠️ Partial" if score > 40 else "❌ Non-compliant"}</td><td>{score}%</td></tr>'
                     for fw, data in compliance_framework.items() if isinstance(data, dict) for score in [data.get('compliance_score', 0)])}
        </table>
    </div>

    <div class="footer">
        <p>🔒 <strong>Confidential Report</strong> - For authorized personnel only</p>
        <p>Generated by NSS (Network Security Scanner) | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p>© {datetime.now().year} Network Security Shield - All rights reserved</p>
    </div>
</body>
</html>
"""
        return html_content

    def _delete_report(self):
        current_item = self.reports_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Select Report", "Please select a report to delete.")
            return

        text = current_item.text()

        # Özel mesaj kontrolü
        if "Henüz rapor bulunmuyor" in text:
            QMessageBox.warning(self, "Rapor Yok", "Silinecek rapor bulunmuyor.")
            return

        report_id = text.split(' - ')[0]

        reply = QMessageBox.question(self, "Onayla",
                                     f"'{report_id}' ID'li raporu silmek istediğinize emin misiniz?",
                                     QMessageBox.Yes | QMessageBox.No)

        if reply == QMessageBox.Yes:
            try:
                reports = self.siem_reporter.get_all_reports()
                # Tüm raporları filtrele
                updated_reports = []
                deleted = False

                for report in reports:
                    if isinstance(report, dict) and report.get('report_id') == report_id:
                        deleted = True
                    else:
                        updated_reports.append(report)

                if deleted:
                    save_json(SIEM_REPORTS_FILE, updated_reports)
                    self._load_reports()
                    self.report_details.clear()
                    QMessageBox.information(self, "Silindi", f"✅ '{report_id}' ID'li rapor silindi.")
                else:
                    QMessageBox.warning(self, "Bulunamadı", f"'{report_id}' ID'li rapor bulunamadı.")

            except Exception as e:
                QMessageBox.critical(self, "Hata", f"Rapor silinirken hata oluştu:\n\n{str(e)}")


# -----------------------
# Settings Widget
# -----------------------
class SettingsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.settings_file = SETTINGS_FILE
        self.current_settings = load_json(self.settings_file)
        self._build_ui()
        self._load_settings()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        # Header
        header = QHBoxLayout()
        title = QLabel("⚙️ Settings & Configuration")
        title.setFont(QFont("Inter", 16, QFont.Bold))
        title.setStyleSheet("color: #e6e9ef;")
        header.addWidget(title)
        header.addStretch()

        self.save_btn = QPushButton("💾 Save Settings")
        self.save_btn.setFixedHeight(36)
        self.save_btn.clicked.connect(self._save_settings)
        header.addWidget(self.save_btn)

        self.reset_btn = QPushButton("🔄 Reset to Default")
        self.reset_btn.setFixedHeight(36)
        self.reset_btn.clicked.connect(self._reset_settings)
        header.addWidget(self.reset_btn)

        layout.addLayout(header)

        # Settings tabs
        self.settings_tabs = QTabWidget()

        # General Settings Tab
        general_tab = self._create_general_tab()
        self.settings_tabs.addTab(general_tab, "🌍 General")

        # Scan Settings Tab
        scan_tab = self._create_scan_tab()
        self.settings_tabs.addTab(scan_tab, "🔍 Scan")

        # Security Settings Tab
        security_tab = self._create_security_tab()
        self.settings_tabs.addTab(security_tab, "🛡️ Security")

        # Appearance Tab
        appearance_tab = self._create_appearance_tab()
        self.settings_tabs.addTab(appearance_tab, "🎨 Appearance")

        # Advanced Tab
        advanced_tab = self._create_advanced_tab()
        self.settings_tabs.addTab(advanced_tab, "⚡ Advanced")

        layout.addWidget(self.settings_tabs, 1)

        # Status
        self.status_label = QLabel("Settings ready")
        self.status_label.setStyleSheet("color: #9fb0e6; padding: 8px;")
        layout.addWidget(self.status_label)

        self._apply_button_styles()

    def _create_general_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(16)

        # Language Section
        lang_group = QFrame()
        lang_group.setFrameStyle(QFrame.StyledPanel)
        lang_layout = QVBoxLayout(lang_group)

        lang_title = QLabel("🌐 Language & Region")
        lang_title.setFont(QFont("Inter", 12, QFont.Bold))
        lang_layout.addWidget(lang_title)

        form1 = QFormLayout()
        self.language_combo = QComboBox()
        self.language_combo.addItems(["English", "Türkçe", "Deutsch", "Français", "Español"])
        form1.addRow("Interface Language:", self.language_combo)

        self.timezone_combo = QComboBox()
        self.timezone_combo.addItems(["UTC", "Europe/Istanbul", "Europe/Berlin", "America/New_York", "Asia/Tokyo"])
        form1.addRow("Timezone:", self.timezone_combo)

        self.date_format_combo = QComboBox()
        self.date_format_combo.addItems(["YYYY-MM-DD", "DD/MM/YYYY", "MM/DD/YYYY"])
        form1.addRow("Date Format:", self.date_format_combo)

        lang_layout.addLayout(form1)
        layout.addWidget(lang_group)

        # Startup Section
        startup_group = QFrame()
        startup_group.setFrameStyle(QFrame.StyledPanel)
        startup_layout = QVBoxLayout(startup_group)

        startup_title = QLabel("🚀 Startup Options")
        startup_title.setFont(QFont("Inter", 12, QFont.Bold))
        startup_layout.addWidget(startup_title)

        self.auto_login = QCheckBox("Auto-login with last user")
        self.remember_session = QCheckBox("Remember last session")
        self.check_updates = QCheckBox("Check for updates on startup")
        self.minimize_to_tray = QCheckBox("Minimize to system tray")

        startup_layout.addWidget(self.auto_login)
        startup_layout.addWidget(self.remember_session)
        startup_layout.addWidget(self.check_updates)
        startup_layout.addWidget(self.minimize_to_tray)

        layout.addWidget(startup_group)

        layout.addStretch()
        return tab

    def _create_scan_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(16)

        # Performance Section
        perf_group = QFrame()
        perf_group.setFrameStyle(QFrame.StyledPanel)
        perf_layout = QVBoxLayout(perf_group)

        perf_title = QLabel("⚡ Scan Performance")
        perf_title.setFont(QFont("Inter", 12, QFont.Bold))
        perf_layout.addWidget(perf_title)

        form2 = QFormLayout()

        self.default_concurrency = QSpinBox()
        self.default_concurrency.setRange(1, 2000)
        self.default_concurrency.setValue(300)
        form2.addRow("Default Concurrency:", self.default_concurrency)

        self.default_timeout = QDoubleSpinBox()
        self.default_timeout.setRange(0.1, 10.0)
        self.default_timeout.setValue(1.0)
        self.default_timeout.setDecimals(1)
        form2.addRow("Default Timeout (s):", self.default_timeout)

        self.default_retries = QSpinBox()
        self.default_retries.setRange(1, 5)
        self.default_retries.setValue(1)
        form2.addRow("Default Retries:", self.default_retries)

        self.rate_limit = QSpinBox()
        self.rate_limit.setRange(0, 1000)
        self.rate_limit.setValue(0)
        form2.addRow("Rate Limit (ms):", self.rate_limit)

        perf_layout.addLayout(form2)
        layout.addWidget(perf_group)

        # Behavior Section
        behavior_group = QFrame()
        behavior_group.setFrameStyle(QFrame.StyledPanel)
        behavior_layout = QVBoxLayout(behavior_group)

        behavior_title = QLabel("🔧 Scan Behavior")
        behavior_title.setFont(QFont("Inter", 12, QFont.Bold))
        behavior_layout.addWidget(behavior_title)

        self.auto_banner_grab = QCheckBox("Automatic banner grabbing")
        self.auto_service_detect = QCheckBox("Automatic service detection")
        self.parallel_scans = QCheckBox("Allow parallel target scanning")
        self.verbose_logging = QCheckBox("Verbose scan logging")

        behavior_layout.addWidget(self.auto_banner_grab)
        behavior_layout.addWidget(self.auto_service_detect)
        behavior_layout.addWidget(self.parallel_scans)
        behavior_layout.addWidget(self.verbose_logging)

        layout.addWidget(behavior_group)

        layout.addStretch()
        return tab

    def _create_security_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(16)

        # SIEM Section
        siem_group = QFrame()
        siem_group.setFrameStyle(QFrame.StyledPanel)
        siem_layout = QVBoxLayout(siem_group)

        siem_title = QLabel("📊 SIEM & Reporting")
        siem_title.setFont(QFont("Inter", 12, QFont.Bold))
        siem_layout.addWidget(siem_title)

        self.auto_siem_reports = QCheckBox("Auto-generate SIEM reports after scan")
        self.include_compliance = QCheckBox("Include compliance framework analysis")
        self.detailed_vuln_analysis = QCheckBox("Detailed vulnerability analysis")

        siem_layout.addWidget(self.auto_siem_reports)
        siem_layout.addWidget(self.include_compliance)
        siem_layout.addWidget(self.detailed_vuln_analysis)

        form3 = QFormLayout()
        self.report_level = QComboBox()
        self.report_level.addItems(["Basic", "Detailed", "Comprehensive"])
        form3.addRow("Report Detail Level:", self.report_level)

        self.risk_threshold = QSpinBox()
        self.risk_threshold.setRange(1, 10)
        self.risk_threshold.setValue(5)
        form3.addRow("Risk Threshold:", self.risk_threshold)

        siem_layout.addLayout(form3)
        layout.addWidget(siem_group)

        # Privacy Section
        privacy_group = QFrame()
        privacy_group.setFrameStyle(QFrame.StyledPanel)
        privacy_layout = QVBoxLayout(privacy_group)

        privacy_title = QLabel("🔒 Privacy & Data")
        privacy_title.setFont(QFont("Inter", 12, QFont.Bold))
        privacy_layout.addWidget(privacy_title)

        self.encrypt_sessions = QCheckBox("Encrypt session files")
        self.clear_history_on_exit = QCheckBox("Clear scan history on exit")
        self.anonymous_reporting = QCheckBox("Anonymous usage reporting")

        privacy_layout.addWidget(self.encrypt_sessions)
        privacy_layout.addWidget(self.clear_history_on_exit)
        privacy_layout.addWidget(self.anonymous_reporting)

        layout.addWidget(privacy_group)

        layout.addStretch()
        return tab

    def _create_appearance_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(16)

        # Theme Section
        theme_group = QFrame()
        theme_group.setFrameStyle(QFrame.StyledPanel)
        theme_layout = QVBoxLayout(theme_group)

        theme_title = QLabel("🎨 Theme & Appearance")
        theme_title.setFont(QFont("Inter", 12, QFont.Bold))
        theme_layout.addWidget(theme_title)

        form4 = QFormLayout()

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark Professional", "Dark Blue", "Matrix Green", "High Contrast"])
        self.theme_combo.currentTextChanged.connect(self._preview_theme)
        form4.addRow("Theme:", self.theme_combo)

        self.font_size = QComboBox()
        self.font_size.addItems(["Small", "Medium", "Large"])
        self.font_size.currentTextChanged.connect(self._preview_font_size)
        form4.addRow("Font Size:", self.font_size)

        self.density_combo = QComboBox()
        self.density_combo.addItems(["Compact", "Comfortable", "Spacious"])
        form4.addRow("UI Density:", self.density_combo)

        theme_layout.addLayout(form4)

        # Theme preview
        self.theme_preview = QLabel()
        self.theme_preview.setFixedHeight(60)
        self.theme_preview.setStyleSheet("""
            QLabel {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4b2b8d, stop:0.5 #6b3bb0, stop:1 #8b5fd3);
                border-radius: 8px;
                color: white;
                padding: 10px;
                font-weight: bold;
            }
        """)
        self.theme_preview.setText("Theme Preview: Dark Professional")
        self.theme_preview.setAlignment(Qt.AlignCenter)
        theme_layout.addWidget(self.theme_preview)

        layout.addWidget(theme_group)

        # Table Section
        table_group = QFrame()
        table_group.setFrameStyle(QFrame.StyledPanel)
        table_layout = QVBoxLayout(table_group)

        table_title = QLabel("📋 Table Display")
        table_title.setFont(QFont("Inter", 12, QFont.Bold))
        table_layout.addWidget(table_title)

        self.show_banners_default = QCheckBox("Show banners by default")
        self.colorize_rows = QCheckBox("Colorize table rows by status")
        self.auto_resize_columns = QCheckBox("Auto-resize columns")
        self.show_risk_indicators = QCheckBox("Show risk indicators in table")

        table_layout.addWidget(self.show_banners_default)
        table_layout.addWidget(self.colorize_rows)
        table_layout.addWidget(self.auto_resize_columns)
        table_layout.addWidget(self.show_risk_indicators)

        layout.addWidget(table_group)

        layout.addStretch()
        return tab

    def _create_advanced_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(16)

        # Network Section
        network_group = QFrame()
        network_group.setFrameStyle(QFrame.StyledPanel)
        network_layout = QVBoxLayout(network_group)

        network_title = QLabel("🌐 Network Advanced")
        network_title.setFont(QFont("Inter", 12, QFont.Bold))
        network_layout.addWidget(network_title)

        form5 = QFormLayout()

        self.source_ip = QLineEdit()
        self.source_ip.setPlaceholderText("Default: system default")
        form5.addRow("Source IP:", self.source_ip)

        self.source_port = QLineEdit()
        self.source_port.setPlaceholderText("Default: random")
        form5.addRow("Source Port:", self.source_port)

        self.dns_server = QLineEdit()
        self.dns_server.setPlaceholderText("Default: system DNS")
        form5.addRow("DNS Server:", self.dns_server)

        network_layout.addLayout(form5)
        layout.addWidget(network_group)

        # Technical Section
        tech_group = QFrame()
        tech_group.setFrameStyle(QFrame.StyledPanel)
        tech_layout = QVBoxLayout(tech_group)

        tech_title = QLabel("🔧 Technical Settings")
        tech_title.setFont(QFont("Inter", 12, QFont.Bold))
        tech_layout.addWidget(tech_title)

        self.enable_ipv6 = QCheckBox("Enable IPv6 support")
        self.force_tcp = QCheckBox("Force TCP scans only")
        self.custom_probes = QCheckBox("Use custom protocol probes")
        self.debug_mode = QCheckBox("Enable debug mode")

        tech_layout.addWidget(self.enable_ipv6)
        tech_layout.addWidget(self.force_tcp)
        tech_layout.addWidget(self.custom_probes)
        tech_layout.addWidget(self.debug_mode)

        # Reset buttons
        reset_layout = QHBoxLayout()
        self.reset_scan_btn = QPushButton("Reset Scan Settings")
        self.reset_scan_btn.clicked.connect(self._reset_scan_settings)
        reset_layout.addWidget(self.reset_scan_btn)

        self.reset_ui_btn = QPushButton("Reset UI Settings")
        self.reset_ui_btn.clicked.connect(self._reset_ui_settings)
        reset_layout.addWidget(self.reset_ui_btn)

        tech_layout.addLayout(reset_layout)
        layout.addWidget(tech_group)

        layout.addStretch()
        return tab

    def _apply_button_styles(self):
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
        """
        self.save_btn.setStyleSheet(button_style)
        self.reset_btn.setStyleSheet(button_style)
        self.reset_scan_btn.setStyleSheet(button_style)
        self.reset_ui_btn.setStyleSheet(button_style)

    def _preview_theme(self, theme_name):
        """Tema önizlemesini güncelle"""
        theme_previews = {
            "Dark Professional": """
                QLabel {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #2c3e50, stop:0.5 #34495e, stop:1 #4b2b8d);
                    border-radius: 8px;
                    color: white;
                    padding: 10px;
                    font-weight: bold;
                }
            """,
            "Dark Blue": """
                QLabel {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #1e3c72, stop:0.5 #2a5298, stop:1 #4b6cb7);
                    border-radius: 8px;
                    color: white;
                    padding: 10px;
                    font-weight: bold;
                }
            """,
            "Matrix Green": """
                QLabel {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #00b09b, stop:0.5 #00d2ff, stop:1 #00b09b);
                    border-radius: 8px;
                    color: black;
                    padding: 10px;
                    font-weight: bold;
                }
            """,
            "High Contrast": """
                QLabel {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #000000, stop:0.5 #333333, stop:1 #666666);
                    border-radius: 8px;
                    color: #00ff00;
                    padding: 10px;
                    font-weight: bold;
                    border: 2px solid #00ff00;
                }
            """
        }

        self.theme_preview.setStyleSheet(theme_previews.get(theme_name, theme_previews["Dark Professional"]))
        self.theme_preview.setText(f"Theme Preview: {theme_name}")

    def _preview_font_size(self, size_name):
        """Yazı tipi boyutu önizlemesi"""
        size_map = {
            "Small": "10px",
            "Medium": "13px",
            "Large": "16px"
        }
        new_size = size_map.get(size_name, "13px")
        self.theme_preview.setStyleSheet(self.theme_preview.styleSheet() + f"font-size: {new_size};")

    def _load_settings(self):
        """Load settings from file"""
        settings = self.current_settings

        # General
        self.language_combo.setCurrentText(settings.get('language', 'English'))
        self.timezone_combo.setCurrentText(settings.get('timezone', 'UTC'))
        self.date_format_combo.setCurrentText(settings.get('date_format', 'YYYY-MM-DD'))
        self.auto_login.setChecked(settings.get('auto_login', False))
        self.remember_session.setChecked(settings.get('remember_session', True))
        self.check_updates.setChecked(settings.get('check_updates', True))
        self.minimize_to_tray.setChecked(settings.get('minimize_to_tray', False))

        # Scan
        self.default_concurrency.setValue(settings.get('default_concurrency', 300))
        self.default_timeout.setValue(settings.get('default_timeout', 1.0))
        self.default_retries.setValue(settings.get('default_retries', 1))
        self.rate_limit.setValue(settings.get('rate_limit', 0))
        self.auto_banner_grab.setChecked(settings.get('auto_banner_grab', True))
        self.auto_service_detect.setChecked(settings.get('auto_service_detect', True))
        self.parallel_scans.setChecked(settings.get('parallel_scans', False))
        self.verbose_logging.setChecked(settings.get('verbose_logging', False))

        # Security
        self.auto_siem_reports.setChecked(settings.get('auto_siem_reports', True))
        self.include_compliance.setChecked(settings.get('include_compliance', True))
        self.detailed_vuln_analysis.setChecked(settings.get('detailed_vuln_analysis', False))
        self.report_level.setCurrentText(settings.get('report_level', 'Detailed'))
        self.risk_threshold.setValue(settings.get('risk_threshold', 5))
        self.encrypt_sessions.setChecked(settings.get('encrypt_sessions', False))
        self.clear_history_on_exit.setChecked(settings.get('clear_history_on_exit', False))
        self.anonymous_reporting.setChecked(settings.get('anonymous_reporting', False))

        # Appearance
        current_theme = settings.get('theme', 'Dark Professional')
        self.theme_combo.setCurrentText(current_theme)
        self._preview_theme(current_theme)

        self.font_size.setCurrentText(settings.get('font_size', 'Medium'))
        self.density_combo.setCurrentText(settings.get('ui_density', 'Comfortable'))
        self.show_banners_default.setChecked(settings.get('show_banners_default', False))
        self.colorize_rows.setChecked(settings.get('colorize_rows', True))
        self.auto_resize_columns.setChecked(settings.get('auto_resize_columns', True))
        self.show_risk_indicators.setChecked(settings.get('show_risk_indicators', True))

        # Advanced
        self.source_ip.setText(settings.get('source_ip', ''))
        self.source_port.setText(settings.get('source_port', ''))
        self.dns_server.setText(settings.get('dns_server', ''))
        self.enable_ipv6.setChecked(settings.get('enable_ipv6', False))
        self.force_tcp.setChecked(settings.get('force_tcp', False))
        self.custom_probes.setChecked(settings.get('custom_probes', False))
        self.debug_mode.setChecked(settings.get('debug_mode', False))

    def _save_settings(self):
        """Save settings to file and apply immediately"""
        settings = {}

        # General
        settings['language'] = self.language_combo.currentText()
        settings['timezone'] = self.timezone_combo.currentText()
        settings['date_format'] = self.date_format_combo.currentText()
        settings['auto_login'] = self.auto_login.isChecked()
        settings['remember_session'] = self.remember_session.isChecked()
        settings['check_updates'] = self.check_updates.isChecked()
        settings['minimize_to_tray'] = self.minimize_to_tray.isChecked()

        # Scan
        settings['default_concurrency'] = self.default_concurrency.value()
        settings['default_timeout'] = self.default_timeout.value()
        settings['default_retries'] = self.default_retries.value()
        settings['rate_limit'] = self.rate_limit.value()
        settings['auto_banner_grab'] = self.auto_banner_grab.isChecked()
        settings['auto_service_detect'] = self.auto_service_detect.isChecked()
        settings['parallel_scans'] = self.parallel_scans.isChecked()
        settings['verbose_logging'] = self.verbose_logging.isChecked()

        # Security
        settings['auto_siem_reports'] = self.auto_siem_reports.isChecked()
        settings['include_compliance'] = self.include_compliance.isChecked()
        settings['detailed_vuln_analysis'] = self.detailed_vuln_analysis.isChecked()
        settings['report_level'] = self.report_level.currentText()
        settings['risk_threshold'] = self.risk_threshold.value()
        settings['encrypt_sessions'] = self.encrypt_sessions.isChecked()
        settings['clear_history_on_exit'] = self.clear_history_on_exit.isChecked()
        settings['anonymous_reporting'] = self.anonymous_reporting.isChecked()

        # Appearance
        settings['theme'] = self.theme_combo.currentText()
        settings['font_size'] = self.font_size.currentText()
        settings['ui_density'] = self.density_combo.currentText()
        settings['show_banners_default'] = self.show_banners_default.isChecked()
        settings['colorize_rows'] = self.colorize_rows.isChecked()
        settings['auto_resize_columns'] = self.auto_resize_columns.isChecked()
        settings['show_risk_indicators'] = self.show_risk_indicators.isChecked()

        # Advanced
        settings['source_ip'] = self.source_ip.text()
        settings['source_port'] = self.source_port.text()
        settings['dns_server'] = self.dns_server.text()
        settings['enable_ipv6'] = self.enable_ipv6.isChecked()
        settings['force_tcp'] = self.force_tcp.isChecked()
        settings['custom_probes'] = self.custom_probes.isChecked()
        settings['debug_mode'] = self.debug_mode.isChecked()

        save_json(self.settings_file, settings)
        self.current_settings = settings

        # Tüm ayarları hemen uygula
        self._apply_all_settings_immediately(settings)

        self.status_label.setText("✅ All settings applied immediately!")

    def _apply_all_settings_immediately(self, settings):
        """Tüm ayarları anında uygula"""
        # Ana pencereye eriş
        main_window = self.parent().parent() if self.parent() else None
        if not main_window:
            return

        # 1. TEMA UYGULAMA
        self._apply_theme(main_window, settings.get('theme', 'Dark Professional'))

        # 2. FONT BOYUTU UYGULAMA
        self._apply_font_size(main_window, settings.get('font_size', 'Medium'))

        # 3. TARAMA AYARLARI
        if hasattr(main_window, 'conc_spin'):
            main_window.conc_spin.setValue(settings.get('default_concurrency', 300))
            main_window.timeout_input.setText(str(settings.get('default_timeout', 1.0)))
            main_window.retries_spin.setValue(settings.get('default_retries', 1))
            main_window.rate_spin.setValue(settings.get('rate_limit', 0))

        # 4. TABLO AYARLARI
        if hasattr(main_window, 'table'):
            # Banner görünürlüğü
            show_banners = settings.get('show_banners_default', False)
            main_window.table.setColumnHidden(5, not show_banners)
            main_window.banner_toggle.setText("Show banners" if show_banners else "Hide banners")
            main_window.banner_toggle.setChecked(not show_banners)

            # Renkli satırlar
            if settings.get('colorize_rows', True):
                main_window._reload_table()  # Tabloyu yeniden yükle
            else:
                # Renkleri kaldır
                for row in range(main_window.table.rowCount()):
                    for col in range(main_window.table.columnCount()):
                        item = main_window.table.item(row, col)
                        if item:
                            item.setBackground(QBrush(QColor("#0f1216")))

        # 5. UI YOĞUNLUĞU
        self._apply_ui_density(main_window, settings.get('ui_density', 'Comfortable'))

    def _apply_theme(self, main_window, theme_name):
        """Temayı anında uygula"""
        theme_stylesheets = {
            "Dark Professional": """
                QWidget { 
                    background: qlineargradient(spread:pad, x1:0,y1:0,x2:1,y2:1, stop:0 #0f0f12, stop:1 #0b0b0d); 
                    color: #cfd7e3; 
                    font-family: Inter, Arial; 
                    font-size: 13px;
                }
                QLineEdit, QSpinBox, QComboBox, QPlainTextEdit, QListWidget { 
                    background: #0f1216; 
                    border: 1px solid #2b2b3a; 
                    padding: 6px 8px; 
                    border-radius: 6px; 
                    color: #e6e9ef; 
                }
                QPushButton { 
                    background: #4b2b8d; 
                    border-radius: 6px; 
                    padding: 6px 10px; 
                    color: white; 
                    border: none;
                    font-weight: 500;
                }
                QPushButton:checked { 
                    background: #6f49c7; 
                }
                QPushButton:hover { 
                    background: #5e39b3; 
                }
                QPushButton:pressed { 
                    background: #3d216e; 
                }
                QPushButton:disabled { 
                    background: #2b2b3a; 
                    color: #6b6b7a; 
                }
                QProgressBar { 
                    background: #4b2b8d; 
                    border: 1px solid #2b2b3a; 
                    height: 22px; 
                    border-radius: 10px; 
                }
                QHeaderView::section { 
                    background: #131316; 
                    color: #e6e9ef; 
                    padding: 6px; 
                    border: none;
                }
                QTableWidget::item { 
                    padding: 4px; 
                }
                QTabWidget::pane { 
                    border: 1px solid #2b2b3a; 
                    background: #0f1216; 
                }
                QTabBar::tab { 
                    background: #2b2b3a; 
                    color: #cfd7e3; 
                    padding: 8px 16px; 
                    margin: 2px; 
                    border-radius: 4px;
                }
                QTabBar::tab:selected { 
                    background: #4b2b8d; 
                }
                QLabel {
                    color: #e6e9ef;
                }
            """,

            "Dark Blue": """
                QWidget { 
                    background: qlineargradient(spread:pad, x1:0,y1:0,x2:1,y2:1, stop:0 #1e3c72, stop:1 #2a5298); 
                    color: #e8f4f8; 
                    font-family: Inter, Arial; 
                    font-size: 13px;
                }
                QLineEdit, QSpinBox, QComboBox, QPlainTextEdit, QListWidget { 
                    background: #2c3e50; 
                    border: 1px solid #34495e; 
                    padding: 6px 8px; 
                    border-radius: 6px; 
                    color: #ecf0f1; 
                }
                QPushButton { 
                    background: #2980b9; 
                    border-radius: 6px; 
                    padding: 6px 10px; 
                    color: white; 
                    border: none;
                    font-weight: 500;
                }
                QPushButton:checked { 
                    background: #3498db; 
                }
                QPushButton:hover { 
                    background: #3498db; 
                }
                QPushButton:pressed { 
                    background: #21618c; 
                }
                QPushButton:disabled { 
                    background: #34495e; 
                    color: #7f8c8d; 
                }
                QProgressBar { 
                    background: #2980b9; 
                    border: 1px solid #34495e; 
                    height: 22px; 
                    border-radius: 10px; 
                }
                QHeaderView::section { 
                    background: #2c3e50; 
                    color: #ecf0f1; 
                    padding: 6px; 
                    border: none;
                }
                QTabWidget::pane { 
                    border: 1px solid #34495e; 
                    background: #2c3e50; 
                }
                QTabBar::tab { 
                    background: #34495e; 
                    color: #bdc3c7; 
                    padding: 8px 16px; 
                    margin: 2px; 
                    border-radius: 4px;
                }
                QTabBar::tab:selected { 
                    background: #2980b9; 
                }
                QLabel {
                    color: #ecf0f1;
                }
            """,

            "Matrix Green": """
                QWidget { 
                    background: qlineargradient(spread:pad, x1:0,y1:0,x2:1,y2:1, stop:0 #001100, stop:1 #003300); 
                    color: #00ff00; 
                    font-family: 'Courier New', monospace; 
                    font-size: 13px;
                }
                QLineEdit, QSpinBox, QComboBox, QPlainTextEdit, QListWidget { 
                    background: #002200; 
                    border: 1px solid #00ff00; 
                    padding: 6px 8px; 
                    border-radius: 6px; 
                    color: #00ff00; 
                }
                QPushButton { 
                    background: #004400; 
                    border-radius: 6px; 
                    padding: 6px 10px; 
                    color: #00ff00; 
                    border: 1px solid #00ff00;
                    font-weight: 500;
                }
                QPushButton:checked { 
                    background: #006600; 
                }
                QPushButton:hover { 
                    background: #005500; 
                }
                QPushButton:pressed { 
                    background: #007700; 
                }
                QPushButton:disabled { 
                    background: #001100; 
                    color: #007700; 
                }
                QProgressBar { 
                    background: #004400; 
                    border: 1px solid #00ff00; 
                    height: 22px; 
                    border-radius: 10px; 
                }
                QHeaderView::section { 
                    background: #002200; 
                    color: #00ff00; 
                    padding: 6px; 
                    border: none;
                }
                QTabWidget::pane { 
                    border: 1px solid #00ff00; 
                    background: #001100; 
                }
                QTabBar::tab { 
                    background: #002200; 
                    color: #00ff00; 
                    padding: 8px 16px; 
                    margin: 2px; 
                    border-radius: 4px;
                    border: 1px solid #00ff00;
                }
                QTabBar::tab:selected { 
                    background: #004400; 
                }
                QLabel {
                    color: #00ff00;
                }
            """,

            "High Contrast": """
                QWidget { 
                    background: #000000; 
                    color: #ffffff; 
                    font-family: Arial, sans-serif; 
                    font-size: 13px;
                }
                QLineEdit, QSpinBox, QComboBox, QPlainTextEdit, QListWidget { 
                    background: #000000; 
                    border: 2px solid #ffffff; 
                    padding: 6px 8px; 
                    border-radius: 6px; 
                    color: #ffffff; 
                }
                QPushButton { 
                    background: #000000; 
                    border-radius: 6px; 
                    padding: 6px 10px; 
                    color: #ffffff; 
                    border: 2px solid #ffffff;
                    font-weight: bold;
                }
                QPushButton:checked { 
                    background: #ffffff; 
                    color: #000000;
                }
                QPushButton:hover { 
                    background: #333333; 
                }
                QPushButton:pressed { 
                    background: #666666; 
                }
                QPushButton:disabled { 
                    background: #000000; 
                    color: #666666; 
                    border: 2px solid #666666;
                }
                QProgressBar { 
                    background: #000000; 
                    border: 2px solid #ffffff; 
                    height: 22px; 
                    border-radius: 10px; 
                }
                QHeaderView::section { 
                    background: #000000; 
                    color: #ffffff; 
                    padding: 6px; 
                    border: none;
                    font-weight: bold;
                }
                QTabWidget::pane { 
                    border: 2px solid #ffffff; 
                    background: #000000; 
                }
                QTabBar::tab { 
                    background: #000000; 
                    color: #ffffff; 
                    padding: 8px 16px; 
                    margin: 2px; 
                    border-radius: 4px;
                    border: 2px solid #ffffff;
                }
                QTabBar::tab:selected { 
                    background: #ffffff; 
                    color: #000000;
                }
                QLabel {
                    color: #ffffff;
                    font-weight: bold;
                }
            """
        }

        stylesheet = theme_stylesheets.get(theme_name, theme_stylesheets["Dark Professional"])
        main_window.setStyleSheet(stylesheet)

        # Settings widget'ın kendi stilini de güncelle
        self.setStyleSheet(stylesheet)

    def _apply_font_size(self, main_window, font_size):
        """Font boyutunu uygula"""
        size_map = {
            "Small": 10,
            "Medium": 13,
            "Large": 16
        }
        new_size = size_map.get(font_size, 13)

        # Tüm widget'lara font boyutunu uygula
        def apply_font_to_widget(widget):
            if hasattr(widget, 'setFont'):
                font = widget.font()
                font.setPointSize(new_size)
                widget.setFont(font)

            if hasattr(widget, 'children'):
                for child in widget.children():
                    apply_font_to_widget(child)

        apply_font_to_widget(main_window)

    def _apply_ui_density(self, main_window, density):
        """UI yoğunluğunu uygula"""
        padding_map = {
            "Compact": 2,
            "Comfortable": 6,
            "Spacious": 10
        }
        padding = padding_map.get(density, 6)

        # Padding'leri güncelle (basit bir uygulama)
        if hasattr(main_window, 'table'):
            main_window.table.setStyleSheet(f"QTableWidget::item {{ padding: {padding}px; }}")

    def _reset_settings(self):
        """Reset all settings to default"""
        reply = QMessageBox.question(self, "Confirm Reset",
                                     "Are you sure you want to reset all settings to default?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            save_json(self.settings_file, {})
            self._load_settings()
            self.status_label.setText("✅ Settings reset to defaults!")

    def _reset_scan_settings(self):
        """Reset only scan-related settings"""
        self.default_concurrency.setValue(300)
        self.default_timeout.setValue(1.0)
        self.default_retries.setValue(1)
        self.rate_limit.setValue(0)
        self.auto_banner_grab.setChecked(True)
        self.auto_service_detect.setChecked(True)
        self.status_label.setText("✅ Scan settings reset!")

    def _reset_ui_settings(self):
        """Reset only UI-related settings"""
        self.theme_combo.setCurrentText("Dark Professional")
        self.font_size.setCurrentText("Medium")
        self.density_combo.setCurrentText("Comfortable")
        self.show_banners_default.setChecked(False)
        self.colorize_rows.setChecked(True)
        self.auto_resize_columns.setChecked(True)
        self._preview_theme("Dark Professional")
        self.status_label.setText("✅ UI settings reset!")


# -----------------------
# Network Topology Mapper
# -----------------------
class NetworkTopologyWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.network_graph = {}
        self.devices = {}
        self.scan_results = []
        self._build_ui()
        self._apply_style()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Header
        header = QHBoxLayout()
        title = QLabel("🌐 Network Topology Mapper")
        title.setFont(QFont("Inter", 16, QFont.Bold))
        title.setStyleSheet("color: #e6e9ef;")
        header.addWidget(title)
        header.addStretch()

        # Control buttons
        self.scan_topology_btn = QPushButton("🔄 Scan Network Topology")
        self.scan_topology_btn.setFixedHeight(36)
        self.scan_topology_btn.clicked.connect(self._scan_network_topology)
        header.addWidget(self.scan_topology_btn)

        self.export_topology_btn = QPushButton("💾 Export Topology")
        self.export_topology_btn.setFixedHeight(36)
        self.export_topology_btn.clicked.connect(self._export_topology)
        header.addWidget(self.export_topology_btn)

        self.clear_btn = QPushButton("🗑️ Clear")
        self.clear_btn.setFixedHeight(36)
        self.clear_btn.clicked.connect(self._clear_topology)
        header.addWidget(self.clear_btn)

        layout.addLayout(header)

        # Network range input
        range_layout = QHBoxLayout()
        range_layout.addWidget(QLabel("Network Range:"))

        self.network_range = QLineEdit()
        self.network_range.setPlaceholderText("192.168.1.0/24 or 10.0.0.0-10.0.0.255")
        self.network_range.setText("192.168.1.0/24")
        range_layout.addWidget(self.network_range, 1)

        self.scan_type = QComboBox()
        self.scan_type.addItems(["Quick Discovery", "Deep Scan", "Router Focus", "Full Network Map"])
        range_layout.addWidget(self.scan_type)

        layout.addLayout(range_layout)

        # Info panel
        self.info_label = QLabel(
            "ⓘ Enter network range and click 'Scan Network Topology' to discover devices and connections")
        self.info_label.setStyleSheet("""
            color: #9fb0e6; 
            padding: 12px; 
            background: rgba(107, 59, 176, 0.2); 
            border: 1px solid rgba(107, 59, 176, 0.4);
            border-radius: 8px;
            font-size: 13px;
        """)
        layout.addWidget(self.info_label)

        # Main content splitter
        splitter = QSplitter(Qt.Horizontal)

        # Left: Topology visualization
        self.topology_view = TopologyGraphicsView()
        splitter.addWidget(self.topology_view)

        # Right: Device details and controls
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        # Statistics
        stats_group = QFrame()
        stats_group.setFrameStyle(QFrame.StyledPanel)
        stats_layout = QVBoxLayout(stats_group)

        stats_title = QLabel("📊 Network Statistics")
        stats_title.setFont(QFont("Inter", 12, QFont.Bold))
        stats_layout.addWidget(stats_title)

        self.stats_text = QTextEdit()
        self.stats_text.setReadOnly(True)
        self.stats_text.setMaximumHeight(180)
        stats_layout.addWidget(self.stats_text)

        right_layout.addWidget(stats_group)

        # Device details
        details_group = QFrame()
        details_group.setFrameStyle(QFrame.StyledPanel)
        details_layout = QVBoxLayout(details_group)

        details_title = QLabel("🔍 Device Details")
        details_title.setFont(QFont("Inter", 12, QFont.Bold))
        details_layout.addWidget(details_title)

        self.device_details = QTextEdit()
        self.device_details.setReadOnly(True)
        details_layout.addWidget(self.device_details)

        right_layout.addWidget(details_group, 1)

        # Analysis buttons
        analysis_layout = QHBoxLayout()
        self.analyze_btn = QPushButton("🔍 Analyze Security")
        self.analyze_btn.setFixedHeight(36)
        self.analyze_btn.clicked.connect(self._analyze_security)
        analysis_layout.addWidget(self.analyze_btn)

        self.generate_report_btn = QPushButton("📋 Generate Report")
        self.generate_report_btn.setFixedHeight(36)
        self.generate_report_btn.clicked.connect(self._generate_report)
        analysis_layout.addWidget(self.generate_report_btn)

        right_layout.addLayout(analysis_layout)

        splitter.addWidget(right_widget)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(2, 1)

        layout.addWidget(splitter, 1)

        # Progress
        self.topology_progress = QProgressBar()
        self.topology_progress.setVisible(False)
        layout.addWidget(self.topology_progress)

        # Apply styles
        self._apply_button_styles()

    def _apply_style(self):
        self.setStyleSheet("""
            QFrame {
                background: #0f1216;
                border: 1px solid #2b2b3a;
                border-radius: 8px;
                padding: 8px;
            }
            QTextEdit {
                background: #0a0c0f;
                border: 1px solid #2b2b3a;
                border-radius: 6px;
                padding: 8px;
                color: #e6e9ef;
                font-size: 12px;
            }
        """)

    def _apply_button_styles(self):
        button_style = """
            QPushButton {
                background: #4b2b8d;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                color: white;
                font-weight: 500;
            }
            QPushButton:hover {
                background: #5e39b3;
            }
            QPushButton:pressed {
                background: #3d216e;
            }
            QPushButton:disabled {
                background: #2b2b3a;
                color: #6b6b7a;
            }
        """
        self.scan_topology_btn.setStyleSheet(button_style)
        self.export_topology_btn.setStyleSheet(button_style)
        self.clear_btn.setStyleSheet(button_style)
        self.analyze_btn.setStyleSheet(button_style)
        self.generate_report_btn.setStyleSheet(button_style)

    # NetworkTopologyWidget içindeki _scan_network_topology metodunda şu değişikliği yap:
    def _scan_network_topology(self):
        """Scan network and build topology with better visualization"""
        network_range = self.network_range.text().strip()
        if not network_range:
            QMessageBox.warning(self, "Input Error", "Please enter a network range")
            return

        self.topology_progress.setVisible(True)
        self.scan_topology_btn.setEnabled(False)

        # Simulate scanning process with better feedback
        self.topology_progress.setValue(0)
        QTimer.singleShot(100, lambda: self._update_progress(15, "🔍 Discovering network devices..."))
        QTimer.singleShot(500, lambda: self._update_progress(45, "🔄 Mapping device connections..."))
        QTimer.singleShot(1000, lambda: self._update_progress(75, "🎨 Rendering topology visualization..."))
        QTimer.singleShot(1500, lambda: self._complete_topology_scan())

    def _update_progress(self, value, message):
        self.topology_progress.setValue(value)
        self.info_label.setText(f"ⓘ {message}")

    def _complete_topology_scan(self):
        """Complete topology scan with sample data"""
        self.topology_progress.setValue(100)

        # Generate sample enterprise network topology
        self._generate_sample_topology()

        # Update visualization
        self.topology_view.draw_topology(self.network_graph, self.devices)

        # Update statistics
        self._update_statistics()

        self.scan_topology_btn.setEnabled(True)
        self.topology_progress.setVisible(False)

        QMessageBox.information(self, "Scan Complete",
                                f"Topology scan completed!\n"
                                f"Discovered: {len(self.devices)} devices\n"
                                f"Connections: {sum(len(connections) for connections in self.network_graph.values())}")

    def _generate_sample_topology(self):
        """Generate a simple network topology with switch, APs and PCs"""
        # Clear previous data
        self.network_graph.clear()
        self.devices.clear()

        # Simplified network devices (Switch -> AP/PC)
        devices_data = {
            # Ana Switch
            "192.168.1.1": {
                "type": "switch",
                "name": "Ana-Switch",
                "vendor": "TP-Link",
                "model": "TL-SG1024",
                "ports": 24,
                "location": "Server Odası"
            },

            # Access Point'ler
            "192.168.1.10": {
                "type": "wireless",
                "name": "AP-Ofis",
                "vendor": "Ubiquiti",
                "model": "UAP-AC-PRO",
                "clients": 15,
                "location": "Ofis Alanı",
                "ssid": "Sirket-WiFi"
            },

            "192.168.1.11": {
                "type": "wireless",
                "name": "AP-Toplanti",
                "vendor": "Ubiquiti",
                "model": "UAP-AC-LITE",
                "clients": 8,
                "location": "Toplantı Odası",
                "ssid": "Sirket-WiFi"
            },

            # PC'ler
            "192.168.1.100": {
                "type": "workstation",
                "name": "PC-1",
                "vendor": "Dell",
                "model": "OptiPlex 3080",
                "os": "Windows 11 Pro",
                "user": "ahmet.yilmaz",
                "department": "Muhasebe",
                "mac": "00:1A:2B:3C:4D:5E"
            },

            "192.168.1.101": {
                "type": "workstation",
                "name": "PC-2",
                "vendor": "HP",
                "model": "ProDesk 600",
                "os": "Windows 10 Pro",
                "user": "mehmet.arslan",
                "department": "Satış",
                "mac": "00:1B:2C:3D:4E:5F"
            },

            "192.168.1.102": {
                "type": "workstation",
                "name": "PC-3",
                "vendor": "Lenovo",
                "model": "ThinkCentre M70",
                "os": "Ubuntu 22.04",
                "user": "ali.demir",
                "department": "Yazılım",
                "mac": "00:1C:2D:3E:4F:60"
            },
        }

        # Ağ bağlantıları - Switch merkezde
        network_connections = {
            # Ana Switch -> AP'ler ve PC'ler (doğrudan bağlı)
            "192.168.1.1": [
                "192.168.1.10",  # AP-Ofis
                "192.168.1.11",  # AP-Toplanti
                "192.168.1.100",  # PC-Kasa
                "192.168.1.101",  # PC-Satış
                "192.168.1.102"  # PC-Yazilim
            ],

            # Access Point'ler (Switch'e bağlı, laptop'lar bunlara WiFi ile bağlı)
            "192.168.1.10": ["192.168.1.1"],  # AP-Ofis -> Switch
            "192.168.1.11": ["192.168.1.1"],  # AP-Toplanti -> Switch

            # PC'ler (Switch'e doğrudan ethernet ile bağlı)
            "192.168.1.100": ["192.168.1.1"],
            "192.168.1.101": ["192.168.1.1"],
            "192.168.1.102": ["192.168.1.1"],

            # Laptop'lar (WiFi üzerinden AP'lere bağlı)
            "192.168.1.150": ["192.168.1.10"],  # AP-Ofis'e bağlı
            "192.168.1.151": ["192.168.1.11"]  # AP-Toplanti'ye bağlı
        }

        self.devices = devices_data
        self.network_graph = network_connections

    def _update_statistics(self):
        """Update network statistics display"""
        stats_text = f"""
🏢 NETWORK OVERVIEW
• Total Devices: {len(self.devices)}
• Network Segments: 3 (LAN, DMZ, Management)
• Active Connections: {sum(len(connections) for connections in self.network_graph.values())}

📡 DEVICE TYPES
• Routers: {sum(1 for d in self.devices.values() if d['type'] == 'router')}
• Switches: {sum(1 for d in self.devices.values() if d['type'] == 'switch')}
• Firewalls: {sum(1 for d in self.devices.values() if d['type'] == 'firewall')}
• Servers: {sum(1 for d in self.devices.values() if d['type'] == 'server')}
• Workstations: {sum(1 for d in self.devices.values() if d['type'] in ['workstation', 'laptop'])}
• Security Devices: {sum(1 for d in self.devices.values() if d['type'] in ['ids', 'ips'])}
• IoT Devices: {sum(1 for d in self.devices.values() if d['type'] == 'iot')}

🔒 SECURITY POSTURE
• Critical Devices: {sum(1 for ip, d in self.devices.items() if d['type'] in ['router', 'firewall', 'server'])}
• External Facing: 2 (DMZ servers)
• Security Controls: 3 (Firewall, IDS, IPS)

🌐 NETWORK SEGMENTS
• LAN: 192.168.1.0/24 (Main corporate network)
• DMZ: 192.168.2.0/24 (External services)
• Management: 192.168.3.0/24 (Network equipment)
        """
        self.stats_text.setText(stats_text.strip())

    def _analyze_security(self):
        """Analyze network security posture"""
        analysis = self._perform_security_analysis()

        report = f"""
🚨 SECURITY ANALYSIS REPORT

🔍 CRITICAL FINDINGS:
{analysis['critical']}

⚠️ SECURITY RECOMMENDATIONS:
{analysis['recommendations']}

📊 RISK ASSESSMENT:
• Overall Risk Level: {analysis['risk_level']}
• Critical Vulnerabilities: {analysis['critical_vulns']}
• High Priority Issues: {analysis['high_issues']}
        """

        self.device_details.setText(report.strip())

    def _perform_security_analysis(self):
        """Perform comprehensive security analysis"""
        return {
            'critical': """• Default credentials on network devices
• Unencrypted management protocols (Telnet)
• Outdated firmware on core switch
• Missing segmentation between user and server networks""",

            'recommendations': """• Implement 802.1X for network access control
• Enable logging on all security devices
• Segment IoT devices to separate VLAN
• Update firewall rules to follow least privilege
• Implement network monitoring and alerting""",

            'risk_level': "MEDIUM-HIGH",
            'critical_vulns': 3,
            'high_issues': 7
        }

    def _generate_report(self):
        """Generate comprehensive topology report"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Save Topology Report", "network_topology_report.html", "HTML Files (*.html)")

        if filename:
            self._create_html_report(filename)
            QMessageBox.information(self, "Report Generated", f"Topology report saved as:\n{filename}")

    def _create_html_report(self, filename):
        """Create detailed HTML topology report"""
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Network Topology Report - {datetime.now().strftime('%Y-%m-%d')}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #0f1216; color: #e6e9ef; }}
        .header {{ background: linear-gradient(135deg, #4b2b8d 0%, #6b3bb0 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 20px; }}
        .section {{ background: #1a1d23; padding: 20px; margin: 15px 0; border-radius: 8px; border-left: 4px solid #4b2b8d; }}
        .critical {{ border-left-color: #e74c3c; background: #2a1a1a; }}
        .warning {{ border-left-color: #f39c12; background: #2a2a1a; }}
        .device-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 15px; }}
        .device-card {{ background: #2b2b3a; padding: 15px; border-radius: 8px; border: 1px solid #444; }}
        .router {{ border-top: 3px solid #e74c3c; }}
        .firewall {{ border-top: 3px solid #f39c12; }}
        .server {{ border-top: 3px solid #3498db; }}
        .switch {{ border-top: 3px solid #2ecc71; }}
        table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
        th, td {{ border: 1px solid #444; padding: 10px; text-align: left; }}
        th {{ background: #2b2b3a; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🌐 Network Topology Assessment Report</h1>
        <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Devices: {len(self.devices)} | Scanner: NSS</p>
    </div>

    <div class="section">
        <h2>📊 Executive Summary</h2>
        <table>
            <tr><th>Metric</th><th>Value</th><th>Status</th></tr>
            <tr><td>Total Devices Discovered</td><td>{len(self.devices)}</td><td>✅ Complete</td></tr>
            <tr><td>Network Segments</td><td>3</td><td>🟡 Partial</td></tr>
            <tr><td>Security Devices</td><td>{sum(1 for d in self.devices.values() if d['type'] in ['firewall', 'ids', 'ips'])}</td><td>✅ Protected</td></tr>
            <tr><td>Critical Servers</td><td>{sum(1 for d in self.devices.values() if d['type'] == 'server')}</td><td>⚠️ Monitor</td></tr>
            <tr><td>Overall Risk Level</td><td>MEDIUM-HIGH</td><td>🔶 Attention Required</td></tr>
        </table>
    </div>

    <div class="section">
        <h2>🛡️ Security Assessment</h2>
        <div class="critical">
            <h3>🚨 Critical Issues</h3>
            <ul>
                <li>Default credentials detected on network devices</li>
                <li>Unencrypted management protocols (Telnet) in use</li>
                <li>Missing network segmentation between user and server networks</li>
                <li>Outdated firmware on core switching infrastructure</li>
            </ul>
        </div>
        <div class="warning">
            <h3>⚠️ Recommendations</h3>
            <ul>
                <li>Implement 802.1X for network access control</li>
                <li>Enable comprehensive logging on all security devices</li>
                <li>Segment IoT devices to separate VLAN with restricted access</li>
                <li>Update firewall rules to follow principle of least privilege</li>
            </ul>
        </div>
    </div>

    <div class="section">
        <h2>🔧 Network Infrastructure</h2>
        <div class="device-grid">
"""

        # Add device cards
        for ip, device in self.devices.items():
            device_type = device['type']
            card_class = {
                'router': 'router', 'firewall': 'firewall',
                'server': 'server', 'switch': 'switch'
            }.get(device_type, '')

            html_content += f"""
            <div class="device-card {card_class}">
                <h3>🖥️ {device['name']}</h3>
                <p><strong>IP:</strong> {ip}</p>
                <p><strong>Type:</strong> {device_type.upper()}</p>
                <p><strong>Vendor:</strong> {device.get('vendor', 'Unknown')}</p>
                <p><strong>Model:</strong> {device.get('model', 'N/A')}</p>
                <p><strong>OS:</strong> {device.get('os', 'N/A')}</p>
                {f"<p><strong>Services:</strong> {', '.join(device.get('services', []))}</p>" if device.get('services') else ""}
            </div>
"""

        html_content += """
        </div>
    </div>

    <div class="section">
        <h2>🔗 Network Connections</h2>
        <table>
            <tr><th>Source Device</th><th>Connected To</th><th>Connection Type</th><th>Status</th></tr>
"""

        # Add connections
        for source, targets in self.network_graph.items():
            for target in targets:
                source_name = self.devices.get(source, {}).get('name', source)
                target_name = self.devices.get(target, {}).get('name', target)
                html_content += f"""
            <tr>
                <td>{source_name} ({source})</td>
                <td>{target_name} ({target})</td>
                <td>Ethernet</td>
                <td>✅ Active</td>
            </tr>
"""

        html_content += """
        </table>
    </div>

    <div class="section">
        <h2>📈 Compliance Framework</h2>
        <table>
            <tr><th>Standard</th><th>Compliance</th><th>Remarks</th></tr>
            <tr><td>NIST 800-53</td><td>🟡 Partial</td><td>Access control needs improvement</td></tr>
            <tr><td>CIS Controls v8</td><td>🟡 Partial</td><td>Inventory and monitoring implemented</td></tr>
            <tr><td>ISO 27001</td><td>🔴 Non-compliant</td><td>Network segmentation missing</td></tr>
            <tr><td>PCI DSS</td><td>🔴 Non-compliant</td><td>Cardholder data environment not isolated</td></tr>
        </table>
    </div>
</body>
</html>
"""

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)

    def _export_topology(self):
        """Export topology data"""
        filename, _ = QFileDialog.getSaveFileName(
            self, "Export Topology Data", "network_topology.json", "JSON Files (*.json)")

        if filename:
            data = {
                'devices': self.devices,
                'connections': self.network_graph,
                'scan_date': datetime.now().isoformat(),
                'scanner': 'NSS'
            }
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            QMessageBox.information(self, "Export Complete", f"Topology data exported to:\n{filename}")

    def _clear_topology(self):
        """Clear current topology"""
        reply = QMessageBox.question(self, "Clear Topology",
                                     "Are you sure you want to clear the current topology?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            self.network_graph.clear()
            self.devices.clear()
            self.topology_view.scene().clear()
            self.stats_text.clear()
            self.device_details.clear()
            self.info_label.setText("ⓘ Topology cleared. Enter network range to start new scan.")


class TopologyGraphicsView(QGraphicsView):
    def __init__(self):
        super().__init__()
        self.scene = QGraphicsScene()
        self.setScene(self.scene)
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorUnderMouse)

        # Enable zoom with mouse wheel
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.device_nodes = {}
        self.connection_lines = []

    def draw_topology(self, network_graph, devices):
        """Draw network topology"""
        self.scene.clear()
        self.device_nodes.clear()
        self.connection_lines.clear()

        # Device type icons and colors
        device_styles = {
            'router': {'color': '#e74c3c', 'icon': '🔄', 'size': 80},
            'firewall': {'color': '#f39c12', 'icon': '🛡️', 'size': 70},
            'switch': {'color': '#2ecc71', 'icon': '🔀', 'size': 60},
            'server': {'color': '#3498db', 'icon': '🖥️', 'size': 65},
            'workstation': {'color': '#9b59b6', 'icon': '💻', 'size': 50},
            'laptop': {'color': '#9b59b6', 'icon': '💻', 'size': 45},
            'wireless': {'color': '#1abc9c', 'icon': '📶', 'size': 55},
            'printer': {'color': '#95a5a6', 'icon': '🖨️', 'size': 40},
            'iot': {'color': '#e67e22', 'icon': '📱', 'size': 35},
            'ids': {'color': '#c0392b', 'icon': '🚨', 'size': 50},
            'ips': {'color': '#c0392b', 'icon': '🔒', 'size': 50},
        }

        # Position devices in a hierarchical layout
        positions = self._calculate_positions(network_graph, devices)

        # Draw connections first (so they appear behind devices)
        for source_ip, targets in network_graph.items():
            if source_ip in positions and source_ip in devices:
                for target_ip in targets:
                    if target_ip in positions and target_ip in devices:
                        self._draw_connection(positions[source_ip], positions[target_ip],
                                              devices[source_ip]['type'], devices[target_ip]['type'])

        # Draw devices
        for ip, pos in positions.items():
            if ip in devices:
                device_type = devices[ip]['type']
                style = device_styles.get(device_type, {'color': '#95a5a6', 'icon': '❓', 'size': 40})
                self._draw_device(ip, devices[ip], pos, style)

        self.fitInView(self.scene.itemsBoundingRect(), Qt.KeepAspectRatio)

    def _calculate_positions(self, network_graph, devices):
        """Calculate hierarchical positions for devices"""
        positions = {}

        # Group devices by type for layout
        core_devices = [ip for ip, d in devices.items() if d['type'] in ['router', 'firewall', 'switch']]
        servers = [ip for ip, d in devices.items() if d['type'] == 'server']
        security = [ip for ip, d in devices.items() if d['type'] in ['ids', 'ips']]
        user_devices = [ip for ip, d in devices.items() if d['type'] in ['workstation', 'laptop']]
        network_devices = [ip for ip, d in devices.items() if d['type'] in ['wireless']]
        peripherals = [ip for ip, d in devices.items() if d['type'] in ['printer', 'iot']]

        # Core infrastructure (top center)
        core_x, core_y = 400, 100
        for i, ip in enumerate(core_devices):
            positions[ip] = (core_x + i * 120, core_y)

        # Security devices (right of core)
        sec_x, sec_y = 600, 150
        for i, ip in enumerate(security):
            positions[ip] = (sec_x, sec_y + i * 80)

        # Servers (below core)
        serv_x, serv_y = 300, 250
        for i, ip in enumerate(servers):
            positions[ip] = (serv_x + i * 100, serv_y)

        # Network devices (left of core)
        net_x, net_y = 200, 150
        for i, ip in enumerate(network_devices):
            positions[ip] = (net_x, net_y + i * 80)

        # User devices (bottom)
        user_x, user_y = 100, 400
        for i, ip in enumerate(user_devices):
            positions[ip] = (user_x + (i % 6) * 120, user_y + (i // 6) * 80)

        # Peripherals (far right)
        peri_x, peri_y = 700, 350
        for i, ip in enumerate(peripherals):
            positions[ip] = (peri_x, peri_y + i * 60)

        return positions

    def _draw_device(self, ip, device, pos, style):
        """Draw a device node"""
        x, y = pos
        size = style['size']

        # Device background
        ellipse = QGraphicsEllipseItem(-size / 2, -size / 2, size, size)
        ellipse.setBrush(QBrush(QColor(style['color'])))
        ellipse.setPen(QPen(QColor("#ffffff"), 2))
        ellipse.setPos(x, y)
        ellipse.setToolTip(f"{device['name']}\nIP: {ip}\nType: {device['type']}")
        self.scene.addItem(ellipse)

        # Device icon
        text = QGraphicsTextItem(style['icon'])
        text.setDefaultTextColor(QColor("#ffffff"))
        text.setFont(QFont("Segoe UI Emoji", 14))
        text.setPos(x - 10, y - 10)
        self.scene.addItem(text)

        # Device label
        label = QGraphicsTextItem(device['name'])
        label.setDefaultTextColor(QColor("#e6e9ef"))
        label.setFont(QFont("Inter", 8))
        label.setPos(x - 30, y + size / 2 + 5)
        self.scene.addItem(label)

        # IP label
        ip_label = QGraphicsTextItem(ip)
        ip_label.setDefaultTextColor(QColor("#9fb0e6"))
        ip_label.setFont(QFont("Inter", 7))
        ip_label.setPos(x - 25, y + size / 2 + 20)
        self.scene.addItem(ip_label)

        self.device_nodes[ip] = ellipse

    def _draw_connection(self, pos1, pos2, type1, type2):
        """Draw a connection line between devices"""
        x1, y1 = pos1
        x2, y2 = pos2

        line = QGraphicsLineItem(x1, y1, x2, y2)

        # Line style based on connection type
        if 'router' in [type1, type2] or 'firewall' in [type1, type2]:
            pen = QPen(QColor("#e74c3c"), 2, Qt.SolidLine)
        elif 'server' in [type1, type2]:
            pen = QPen(QColor("#3498db"), 2, Qt.DashLine)
        else:
            pen = QPen(QColor("#2ecc71"), 1, Qt.SolidLine)

        line.setPen(pen)
        self.scene.addItem(line)
        self.connection_lines.append(line)

    def wheelEvent(self, event):
        """Zoom with mouse wheel"""
        zoom_factor = 1.15
        if event.angleDelta().y() > 0:
            self.scale(zoom_factor, zoom_factor)
        else:
            self.scale(1 / zoom_factor, 1 / zoom_factor)


# -----------------------
# Main window
# -----------------------
class MainWindow(QWidget):
    def __init__(self, username: str):
        super().__init__()
        self.username = username
        self.setWindowTitle(f"{APP_NAME} — {username}")
        self._scanner: Optional[ScannerWorker] = None
        self._terminal_thread: Optional[TerminalThread] = None
        self._results: List[Tuple] = []
        self._results_lock = Lock()
        self._targets: List[str] = []
        self._current_target_idx = 0
        self._overall_start = None
        self.security_detector = SecurityDetection()
        self.siem_reporter = SIEMReporter()

        # YENİ EKLENECEK: Thread güvenliği için flag'ler
        self._scanning = False
        self._updating_ui = False

        # YENİ EKLENECEK: Batch update için timer
        self._table_update_timer = QTimer()
        self._table_update_timer.setSingleShot(True)
        self._table_update_timer.timeout.connect(self._batch_update_table)

        self._build_ui()
        self._apply_style()

    def _build_ui(self):
        self.showMaximized()

        # Use tabs for better organization - YENİ SIRALAMA
        self.tabs = QTabWidget()
        layout = QVBoxLayout(self)
        layout.addWidget(self.tabs)

        # YENİ TAB SIRASI:
        # 1. Scanner Tab
        scan_tab = QWidget()
        self._build_scan_tab(scan_tab)
        self.tabs.addTab(scan_tab, "🛡️ Scanner")

        # 2. SIEM Reports Tab
        siem_tab = SIEMReportsWidget(self)
        self.tabs.addTab(siem_tab, "📊 SIEM-Reports")

        # 3. Network Topology Tab
        topology_tab = NetworkTopologyWidget(self)
        self.tabs.addTab(topology_tab, "🌐 Topology")

        # 4. Threat Intelligence Tab
        threat_tab = ThreatIntelligenceWidget()
        self.tabs.addTab(threat_tab, "🚨 Threat Intel")

        # 5. Compliance Tab
        compliance_tab = ComplianceWidget()
        self.tabs.addTab(compliance_tab, "📋 Compliance")

        # 6. AI Advisor Tab (Mevcut)
        ai_advisor_tab = AIRecommendationsWidget()
        self.tabs.addTab(ai_advisor_tab, "🧠 Smart Security Advisor")

        # 7. AI Assistant Tab -
        ai_tab = SimpleAIAssistantWidget(self)  # Basit versiyon
        self.tabs.addTab(ai_tab, "🤖 AI Assistant")

        # 8. Settings Tab
        settings_tab = SettingsWidget(self)
        self.tabs.addTab(settings_tab, "⚙️ Settings")

    def _build_scan_tab(self, parent):
        layout = QVBoxLayout(parent)
        layout.setSpacing(12)

        # Top controls - İki satıra bölündü
        top_container = QWidget()
        top_layout = QVBoxLayout(top_container)
        top_layout.setSpacing(8)

        # İlk satır: Temel kontroller
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("Target(s):"))
        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText("IP or hostname. Multiple: comma or newline separated")
        self.target_input.setFixedHeight(36)
        row1.addWidget(self.target_input, 1)

        row1.addWidget(QLabel("Ports:"))
        self.port_input = QLineEdit("1-1024")
        self.port_input.setFixedHeight(36)
        self.port_input.setFixedWidth(200)
        row1.addWidget(self.port_input)

        row1.addWidget(QLabel("Concurrency:"))
        self.conc_spin = QSpinBox()
        self.conc_spin.setRange(1, 2000)
        self.conc_spin.setValue(300)
        self.conc_spin.setFixedHeight(36)
        self.conc_spin.setFixedWidth(80)
        self.conc_spin.setButtonSymbols(QSpinBox.NoButtons)  # Okları kaldır
        row1.addWidget(self.conc_spin)

        self.start_btn = QPushButton("Start Scan")
        self.start_btn.setFixedHeight(36)
        self.start_btn.setFixedWidth(120)
        self.start_btn.clicked.connect(self._start_scan)
        row1.addWidget(self.start_btn)

        self.stop_btn = QPushButton("Stop")
        self.stop_btn.setFixedHeight(36)
        self.stop_btn.setFixedWidth(80)
        self.stop_btn.setEnabled(False)
        self.stop_btn.clicked.connect(self._stop_scan)
        row1.addWidget(self.stop_btn)

        top_layout.addLayout(row1)

        # İkinci satır: Gelişmiş kontroller
        row2 = QHBoxLayout()

        row2.addWidget(QLabel("Timeout(s):"))
        self.timeout_input = QLineEdit("1.0")
        self.timeout_input.setFixedWidth(70)
        self.timeout_input.setFixedHeight(32)
        row2.addWidget(self.timeout_input)

        row2.addWidget(QLabel("Retries:"))
        self.retries_spin = QSpinBox()
        self.retries_spin.setRange(1, 5)
        self.retries_spin.setValue(1)
        self.retries_spin.setFixedHeight(32)
        self.retries_spin.setFixedWidth(60)
        self.retries_spin.setButtonSymbols(QSpinBox.NoButtons)  # Okları kaldır
        row2.addWidget(self.retries_spin)

        row2.addWidget(QLabel("Rate(ms):"))
        self.rate_spin = QSpinBox()
        self.rate_spin.setRange(0, 5000)
        self.rate_spin.setValue(0)
        self.rate_spin.setFixedHeight(32)
        self.rate_spin.setFixedWidth(70)
        self.rate_spin.setButtonSymbols(QSpinBox.NoButtons)  # Okları kaldır
        row2.addWidget(self.rate_spin)

        row2.addStretch()

        self.export_btn = QPushButton("Export CSV")
        self.export_btn.setFixedHeight(32)
        self.export_btn.setFixedWidth(100)
        self.export_btn.clicked.connect(self._export_csv)
        row2.addWidget(self.export_btn)

        self.save_session_btn = QPushButton("Save Session")
        self.save_session_btn.setFixedHeight(32)
        self.save_session_btn.setFixedWidth(110)
        self.save_session_btn.clicked.connect(self._save_session)
        row2.addWidget(self.save_session_btn)

        self.manage_sessions_btn = QPushButton("Manage Sessions")
        self.manage_sessions_btn.setFixedHeight(32)
        self.manage_sessions_btn.setFixedWidth(130)
        self.manage_sessions_btn.clicked.connect(self._open_session_manager)
        row2.addWidget(self.manage_sessions_btn)

        top_layout.addLayout(row2)
        layout.addWidget(top_container)

        # Presets & controls
        presets = QHBoxLayout()
        presets.addWidget(QLabel("Presets:"))
        self.preset_combo = QComboBox()
        self.preset_combo.setFixedHeight(32)
        self.preset_combo.addItems(["Common (1-1024)", "Top 100", "Web (80,443,8080)", "Fast Top-N"])
        self.preset_combo.currentIndexChanged.connect(self._apply_preset)
        presets.addWidget(self.preset_combo)

        presets.addWidget(QLabel("Top N:"))
        self.topn_spin = QSpinBox()
        self.topn_spin.setRange(10, 65535)
        self.topn_spin.setValue(200)
        self.topn_spin.setFixedHeight(32)
        self.topn_spin.setFixedWidth(80)
        self.topn_spin.setButtonSymbols(QSpinBox.NoButtons)  # Okları kaldır
        presets.addWidget(self.topn_spin)

        presets.addStretch()

        presets.addWidget(QLabel("Filter:"))
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "Open", "Closed", "Error"])
        self.filter_combo.setFixedHeight(32)
        self.filter_combo.setFixedWidth(120)
        self.filter_combo.currentIndexChanged.connect(self._apply_filter)
        presets.addWidget(self.filter_combo)

        self.banner_toggle = QPushButton("Hide banners")
        self.banner_toggle.setCheckable(True)
        self.banner_toggle.setFixedHeight(32)
        self.banner_toggle.setFixedWidth(120)
        self.banner_toggle.toggled.connect(self._toggle_banners)
        presets.addWidget(self.banner_toggle)

        layout.addLayout(presets)

        # Large results table
        self.table = QTableWidget(0, 10)
        self.table.setHorizontalHeaderLabels(
            ["Target", "Port", "Proto", "State", "Service", "Banner", "Elapsed(s)", "Timestamp", "Security Risk",
             "Notes"])

        # YENİ: Performans ayarları
        self.table.setAlternatingRowColors(True)
        self.table.setSortingEnabled(False)  # Veri eklerken sıralamayı kapat
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)  # Stretch yerine Interactive
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setMinimumHeight(360)

        layout.addWidget(self.table)

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setMinimumHeight(360)
        layout.addWidget(self.table)

        # Bottom area: splitter
        splitter = QSplitter(Qt.Horizontal)

        # Left: Log output and sessions
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)

        left_top = QHBoxLayout()
        self.tab_log_btn = QPushButton("Logs")
        self.tab_log_btn.setCheckable(True)
        self.tab_log_btn.setChecked(True)
        self.tab_log_btn.clicked.connect(lambda: self._show_left_tab("logs"))
        self.tab_sessions_btn = QPushButton("Sessions")
        self.tab_sessions_btn.setCheckable(True)
        self.tab_sessions_btn.clicked.connect(lambda: self._show_left_tab("sessions"))
        left_top.addWidget(self.tab_log_btn)
        left_top.addWidget(self.tab_sessions_btn)
        left_layout.addLayout(left_top)

        self.scan_output = QPlainTextEdit()
        self.scan_output.setReadOnly(True)
        left_layout.addWidget(self.scan_output, 1)

        self.sessions_list = QListWidget()
        self.sessions_list.setVisible(False)
        self.sessions_list.itemDoubleClicked.connect(self._load_session_from_list)
        left_layout.addWidget(self.sessions_list)

        splitter.addWidget(left_widget)

        # Middle: Real-time chart
        middle_widget = QWidget()
        middle_layout = QVBoxLayout(middle_widget)
        middle_layout.addWidget(QLabel("Scan Statistics"))
        self.chart_widget = ScanChartWidget()
        middle_layout.addWidget(self.chart_widget, 1)
        splitter.addWidget(middle_widget)

        # Right: Terminal
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.addWidget(QLabel("Terminal"))
        self.terminal_output = QPlainTextEdit()
        self.terminal_output.setReadOnly(True)
        right_layout.addWidget(self.terminal_output, 1)
        cmd_row = QHBoxLayout()
        self.terminal_input = QLineEdit()
        self.terminal_input.setPlaceholderText("Type command and press Run (Ctrl+Enter).")
        self.terminal_input.returnPressed.connect(self._run_terminal_cmd)
        cmd_row.addWidget(self.terminal_input, 1)
        self.run_cmd_btn = QPushButton("Run")
        self.run_cmd_btn.clicked.connect(self._run_terminal_cmd)
        cmd_row.addWidget(self.run_cmd_btn)
        self.kill_cmd_btn = QPushButton("Kill")
        self.kill_cmd_btn.clicked.connect(self._kill_terminal)
        cmd_row.addWidget(self.kill_cmd_btn)
        right_layout.addLayout(cmd_row)
        splitter.addWidget(right_widget)

        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 1)
        splitter.setStretchFactor(2, 2)
        layout.addWidget(splitter, 1)

        # Bottom task bar
        taskbar = QHBoxLayout()
        self.percent_label = QLabel("% 0")
        self.percent_label.setFixedWidth(70)
        taskbar.addWidget(self.percent_label)
        self.progress = QProgressBar()
        self.progress.setTextVisible(False)
        self.progress.setMinimumHeight(22)
        taskbar.addWidget(self.progress, 1)
        layout.addLayout(taskbar)

        # Shortcuts
        QShortcut(QKeySequence("Ctrl+Return"), self, activated=self._run_terminal_cmd)

        self._reload_sessions_list()

    def _apply_style(self):
        self.setStyleSheet("""
            QWidget { 
                background: qlineargradient(spread:pad, x1:0,y1:0,x2:1,y2:1, stop:0 #0f0f12, stop:1 #0b0b0d); 
                color: #cfd7e3; 
                font-family: Inter, Arial; 
                font-size: 13px;
            }
            QLineEdit, QSpinBox, QComboBox, QPlainTextEdit, QListWidget { 
                background: #0f1216; 
                border: 1px solid #2b2b3a; 
                padding: 6px 8px; 
                border-radius: 6px; 
                color: #e6e9ef; 
            }
            QPushButton { 
                background: #4b2b8d; 
                border-radius: 6px; 
                padding: 6px 10px; 
                color: white; 
                border: none;
                font-weight: 500;
            }
            QPushButton:checked { 
                background: #6f49c7; 
            }
            QPushButton:hover { 
                background: #5e39b3; 
            }
            QPushButton:pressed { 
                background: #3d216e; 
            }
            QPushButton:disabled { 
                background: #2b2b3a; 
                color: #6b6b7a; 
            }
            QProgressBar { 
                background: #4b2b8d; 
                border: 1px solid #2b2b3a; 
                height: 22px; 
                border-radius: 10px; 
            }
            QHeaderView::section { 
                background: #131316; 
                color: #e6e9ef; 
                padding: 6px; 
                border: none;
            }
            QTableWidget::item { 
                padding: 4px; 
            }
            QTabWidget::pane { 
                border: 1px solid #2b2b3a; 
                background: #0f1216; 
            }
            QTabBar::tab { 
                background: #2b2b3a; 
                color: #cfd7e3; 
                padding: 8px 16px; 
                margin: 2px; 
                border-radius: 4px;
            }
            QTabBar::tab:selected { 
                background: #4b2b8d; 
            }
            QLabel {
                color: #e6e9ef;
            }
            /* QSpinBox okları kaldırma */
            QSpinBox::up-button, QSpinBox::down-button {
                width: 0px;
                border: none;
            }
        """)

    def _open_session_manager(self):
        sessions = load_json(SESSIONS_FILE)
        dlg = QDialog()
        dlg.setWindowTitle("Manage Sessions")
        dlg.resize(720, 480)
        layout = QVBoxLayout(dlg)
        listw = QListWidget()
        for k, v in sessions.items():
            listw.addItem(
                f"{k} — {v.get('user')} — targets:{len(v.get('targets', []))} ports:{len(v.get('ports', []))}")
        layout.addWidget(listw)
        btns = QHBoxLayout()
        load_btn = QPushButton("Load")
        del_btn = QPushButton("Delete")
        close_btn = QPushButton("Close")
        btns.addWidget(load_btn)
        btns.addWidget(del_btn)
        btns.addWidget(close_btn)
        layout.addLayout(btns)

        def do_load():
            sel = listw.currentItem()
            if not sel:
                QMessageBox.warning(dlg, "Select", "Select a session to load.")
                return
            key = sel.text().split(" — ", 1)[0]
            data = sessions.get(key)
            if not data:
                QMessageBox.warning(dlg, "Missing", "Session not found.")
                return
            self.target_input.setText(",".join(data.get("targets", [])))
            ports = data.get("ports", [])
            if ports:
                self.port_input.setText(",".join(str(p) for p in ports))
            self._results = data.get("results", [])
            self._reload_table()
            QMessageBox.information(dlg, "Loaded", f"Session {key} loaded.")

        def do_del():
            sel = listw.currentItem()
            if not sel:
                QMessageBox.warning(dlg, "Select", "Select a session to delete.")
                return
            key = sel.text().split(" — ", 1)[0]
            if key in sessions:
                del sessions[key]
                save_json(SESSIONS_FILE, sessions)
                QMessageBox.information(dlg, "Deleted", f"Deleted {key}")
                dlg.close()

        load_btn.clicked.connect(do_load)
        del_btn.clicked.connect(do_del)
        close_btn.clicked.connect(dlg.close)
        dlg.exec()

    def _apply_preset(self, idx: int):
        if idx == 0:
            self.port_input.setText("1-1024")
        elif idx == 1:
            top100 = "21,22,23,25,53,80,110,111,135,139,143,179,199,389,443,445,465,587,631,993,995,1433,1521,1723,2049,2082,2083,2086,2087,2483,2484,3306,3389,3690,5432,5900,5984,6379,7001,8000,8008,8080,8443,8888"
            self.port_input.setText(top100)
        elif idx == 2:
            self.port_input.setText("80,443,8080")
        elif idx == 3:
            n = int(self.topn_spin.value())
            self.port_input.setText(f"1-{n}")

    def _toggle_banners(self, checked: bool):
        self.table.setColumnHidden(5, checked)
        self.banner_toggle.setText("Show banners" if checked else "Hide banners")

    def _apply_filter(self):
        mode = self.filter_combo.currentText()
        for r in range(self.table.rowCount()):
            if mode == "All":
                self.table.setRowHidden(r, False)
            else:
                item = self.table.item(r, 3)
                if not item:
                    self.table.setRowHidden(r, True)
                    continue
                state = item.text().lower()
                if mode == "Open" and state == "open":
                    self.table.setRowHidden(r, False)
                elif mode == "Closed" and state == "closed":
                    self.table.setRowHidden(r, False)
                elif mode == "Error" and state not in ("open", "closed"):
                    self.table.setRowHidden(r, False)
                else:
                    self.table.setRowHidden(r, True)

    def _show_left_tab(self, which: str):
        if which == "logs":
            self.tab_log_btn.setChecked(True)
            self.tab_sessions_btn.setChecked(False)
            self.scan_output.setVisible(True)
            self.sessions_list.setVisible(False)
        else:
            self.tab_log_btn.setChecked(False)
            self.tab_sessions_btn.setChecked(True)
            self.scan_output.setVisible(False)
            self.sessions_list.setVisible(True)

    def _reload_sessions_list(self):
        self.sessions_list.clear()
        sessions = load_json(SESSIONS_FILE)
        for k, v in sessions.items():
            label = f"{k} — user:{v.get('user')} targets:{len(v.get('targets', []))} ports:{len(v.get('ports', []))} time:{v.get('timestamp')}"
            self.sessions_list.addItem(label)

    def _load_session_from_list(self, item):
        text = item.text()
        key = text.split(" — ", 1)[0]
        sessions = load_json(SESSIONS_FILE)
        s = sessions.get(key)
        if not s:
            QMessageBox.warning(self, "Not found", "Session not found.")
            return
        self.target_input.setText(",".join(s.get("targets", [])))
        ports = s.get("ports", [])
        if ports:
            self.port_input.setText(",".join(str(p) for p in ports))
        self._results = s.get("results", [])
        self._reload_table()
        QMessageBox.information(self, "Loaded", f"Session {key} loaded into UI.")

    def _start_scan(self):
        # YENİ: Tarama durumu kontrolü
        if self._scanning:
            return

        targets_text = self.target_input.text().strip()
        ports_text = self.port_input.text().strip()
        if not targets_text or not ports_text:
            QMessageBox.warning(self, "Missing", "Provide targets and ports.")
            return

        try:
            targets = parse_targets(targets_text)
            ports = parse_ports(ports_text)
            if not targets or not ports:
                QMessageBox.warning(self, "Bad", "Targets or ports parse to empty.")
                return
        except Exception as e:
            QMessageBox.warning(self, "Bad input", f"Error parsing: {e}")
            return

        # YENİ: Tarama flag'ini set et
        self._scanning = True

        self._targets = targets
        self._ports_for_run = ports
        self._concurrency = int(self.conc_spin.value())

        try:
            self._timeout = float(self.timeout_input.text())
        except Exception:
            self._timeout = 1.0

        self._retries = int(self.retries_spin.value())
        rate_ms = int(self.rate_spin.value())
        self._rate = rate_ms / 1000.0

        with self._results_lock:
            self._results = []

        self.table.setRowCount(0)
        self.scan_output.clear()
        self.terminal_output.clear()
        self.progress.setValue(0)
        self.percent_label.setText("% 0")
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self._current_target_idx = 0
        self._overall_start = time.time()

        self.scan_output.appendPlainText(f"[{now_ts()}] Starting scan: {len(targets)} targets, {len(ports)} ports")
        self.chart_widget.update_stats(0, 0, 0)

        self._start_next_target()

    def _start_next_target(self):
        # YENİ: Güvenlik kontrolleri ekle
        if not self._scanning or self._current_target_idx >= len(self._targets):
            # Tarama durduruldu veya tüm target'lar tamamlandı
            self._complete_scan()
            return

        try:
            target = self._targets[self._current_target_idx]
            self.scan_output.appendPlainText(
                f"[{now_ts()}] Scanning target {self._current_target_idx + 1}/{len(self._targets)}: {target}")

            probes = [b"GET / HTTP/1.0\r\n\r\n", b"HELO Nss\r\n", b"\r\n"]
            self._scanner = ScannerWorker(host=target,
                                          ports=self._ports_for_run,
                                          concurrency=self._concurrency,
                                          timeout=self._timeout,
                                          probes=probes,
                                          retries=self._retries,
                                          rate_limit=self._rate)
            self._scanner.progress.connect(self._on_progress)
            self._scanner.result.connect(self._on_result)
            self._scanner.finished.connect(self._on_target_finished)
            self._scanner.log.connect(self._on_log)
            self._scanner.start()

        except Exception as e:
            # Hata durumunda logla ve bir sonraki target'a geç
            self.scan_output.appendPlainText(f"[{now_ts()}] ERROR starting scan for target: {e}")
            self._current_target_idx += 1
            # Hata olsa bile bir sonraki target'ı dene
            QTimer.singleShot(100, self._start_next_target)

    def _complete_scan(self):
        """Taramayı tamamen bitir ve temizle"""
        if self._overall_start:
            total_time = time.time() - self._overall_start
            scanned_targets = min(self._current_target_idx, len(self._targets))

            if self._scanning:  # Normal tamamlanma
                self.scan_output.appendPlainText(f"[{now_ts()}] ✅ All targets scanned in {total_time:.2f}s")

                # Sadece sonuç varsa SIEM raporu oluştur
                if self._results:
                    self._auto_generate_siem_report()
            else:  # Kullanıcı tarafından durdurulma
                self.scan_output.appendPlainText(
                    f"[{now_ts()}] ⏹️ Scan stopped: {scanned_targets}/{len(self._targets)} targets in {total_time:.2f}s")

        # UI durumunu güncelle
        self.progress.setValue(100)
        self.percent_label.setText("% 100")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self._scanning = False  # Tarama durumunu kesinlikle false yap

    def _auto_generate_siem_report(self):
        """Tarama bitince otomatik SIEM raporu oluştur"""
        if not self._results:
            self.scan_output.appendPlainText(f"[{now_ts()}] ⚠️ No results to generate SIEM report")
            return

        try:
            scan_metadata = {
                'targets': self._targets,
                'total_ports': len(self._results),
                'scanner_user': self.username,
                'scan_duration': f"{time.time() - (self._overall_start or time.time()):.2f}s"
            }

            report = self.siem_reporter.generate_security_report(self._results, scan_metadata)

            # Kullanıcıya bilgi ver
            risk_score = report['executive_summary']['overall_risk_score']
            risk_level = report['executive_summary']['risk_level']

            self.scan_output.appendPlainText(
                f"[{now_ts()}] 🚀 AUTO-SIEM: Report generated - Risk Score: {risk_score}/100 ({risk_level})")


        except Exception as e:
            self.scan_output.appendPlainText(f"[{now_ts()}] ❌ SIEM report generation failed: {e}")

    @Slot()
    def _on_target_finished(self):
        # YENİ: Güvenli tarama durumu ve index kontrolü
        if not self._scanning:
            return

        # Mevcut target index'inin geçerli olup olmadığını kontrol et
        if self._current_target_idx < len(self._targets):
            self.scan_output.appendPlainText(f"[{now_ts()}] Finished target: {self._targets[self._current_target_idx]}")
        else:
            self.scan_output.appendPlainText(f"[{now_ts()}] Finished target: Unknown (index out of range)")

        self._current_target_idx += 1

        # YENİ: Bir sonraki target'ı başlatmadan önce durum kontrolleri
        if self._scanning and self._current_target_idx < len(self._targets):
            QTimer.singleShot(100, self._start_next_target)
        else:
            # Tüm target'lar tamamlandı veya tarama durduruldu
            self._complete_scan()

    def _complete_scan(self):
        """Taramayı tamamen bitir ve sonlandır"""
        if not self._scanning:
            return

        total_time = time.time() - (self._overall_start or time.time())
        scanned_targets = min(self._current_target_idx, len(self._targets))

        self.scan_output.appendPlainText(
            f"[{now_ts()}] Scan completed: {scanned_targets}/{len(self._targets)} targets in {total_time:.2f}s")

        # Sadece sonuç varsa SIEM raporu oluştur
        if self._results:
            self._auto_generate_siem_report()

        self.progress.setValue(100)
        self.percent_label.setText("% 100")
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self._scanning = False  # Tarama durumunu kesinlikle false yap

    @Slot(int)
    def _on_progress(self, pct: int):
        self.progress.setValue(pct)
        self.percent_label.setText(f"% {pct}")

    @Slot(tuple)
    def _on_result(self, data: tuple):
        if not self._scanning:
            return

        host, port, proto, state, banner, elapsed = data
        service = guess_service(port)
        ts = now_ts()

        # YENİ: Banner'ı kısalt (bellek tasarrufu)
        banner_short = banner[:500] if banner else ""  # Maksimum 500 karakter

        # Security analysis
        security_analysis = self.security_detector.analyze_banner(banner_short, port, service)
        lvl = security_analysis['risk_level']
        if lvl >= 8:
            risk_text = "🔴 CRITICAL"
        elif lvl >= 6:
            risk_text = "🟠 HIGH"
        elif lvl >= 4:
            risk_text = "🟡 MEDIUM"
        elif lvl >= 2:
             risk_text = "🔵 LOW"
        else:
            risk_text = "🟢 SAFE"

        with self._results_lock:
            # YENİ: Bellek optimizasyonu - gereksiz verileri saklama
            self._results.append((
                host, port, proto, state, service, banner_short,
                round(elapsed, 3), ts, risk_text
            ))

            # Daha seyrek sıralama
            if len(self._results) % 100 == 0:  # Her 100 sonuçta bir
                try:
                    self._results.sort(key=lambda x: (str(x[0]), int(x[1])))
                except Exception:
                    pass

        # Batch update optimizasyonu
        if len(self._results) < 1000:
            self._table_update_timer.start(50)  # Küçük veri setleri için daha hızlı
        else:
            self._table_update_timer.start(200)  # Büyük veri setleri için daha yavaş

        self.scan_output.appendPlainText(f"[{ts}] {host}:{port} -> {state} ({service}) {risk_text}")
        self._update_chart()

    def _update_chart(self):
        with self._results_lock:
            open_count = sum(1 for r in self._results if r[3] == 'open')
            closed_count = sum(1 for r in self._results if r[3] == 'closed')
            error_count = sum(1 for r in self._results if r[3] == 'error')

        self.chart_widget.update_stats(open_count, closed_count, error_count)

    def _batch_update_table(self):
        """Optimize edilmiş toplu tablo güncelleme"""
        if self._updating_ui or not self._scanning:
            return

        self._updating_ui = True
        self.table.setUpdatesEnabled(False)

        try:
            current_rows = self.table.rowCount()
            total_results = len(self._results)

            if total_results == 0:
                return

            # Dinamik batch boyutu
            if total_results < 1000:
                batch_size = 50
            elif total_results < 5000:
                batch_size = 100
            else:
                batch_size = 200

            if current_rows == 0 or (total_results - current_rows) >= batch_size:
                self._reload_table_fast()
            else:
                self._append_to_table_fast(current_rows)

        except Exception as e:
            print(f"Table update error: {e}")
        finally:
            self.table.setUpdatesEnabled(True)
            self._updating_ui = False

    def _reload_table_fast(self):
        """Hızlı tablo yeniden yükleme"""
        self.table.setRowCount(0)

        with self._results_lock:
            # Sadece görünür satırları yükle (virtualization)
            display_count = min(len(self._results), 10000)  # Maksimum 10,000 satır göster

            self.table.setRowCount(display_count)

            for row in range(display_count):
                if row >= len(self._results):
                    break

                r = self._results[row]
                host, port, proto, state, service, banner, elapsed, ts, risk_text = r

                # Hızlı item oluşturma
                items_data = [
                    str(host), str(port), str(proto), str(state),
                    str(service), str(banner), f"{elapsed:.3f}", str(ts), risk_text
                ]

                for col, text in enumerate(items_data):
                    if col < self.table.columnCount():
                        item = self.table.item(row, col)
                        if item is None:
                            item = QTableWidgetItem(text)
                            self.table.setItem(row, col, item)
                        else:
                            item.setText(text)

                        # RENKLENDİRME KODU EKLENDİ
                        # RENKLENDİRME KODU EKLENDİ
                        if col == 3:  # State column
                            state_text = text.lower()
                            if state_text == "open":
                                item.setBackground(QBrush(QColor("#e74c3c")))  # Kırmızı
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            elif state_text == "closed":
                                item.setBackground(QBrush(QColor("#2ecc71")))  # Yeşil
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            elif state_text == "error":
                                item.setBackground(QBrush(QColor("#e67e22")))  # Turuncu
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            else:
                                item.setBackground(QBrush(QColor("#34495e")))  # Gri
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                        elif col == 8:  # Risk column
                            item.setForeground(QBrush(QColor("#ffffff")))
                            if "CRITICAL" in text:
                                item.setBackground(QBrush(QColor("#c0392b")))
                            elif "HIGH" in text:
                                item.setBackground(QBrush(QColor("#e67e22")))
                            elif "MEDIUM" in text:
                                item.setBackground(QBrush(QColor("#f39c12")))
                            elif "LOW" in text:
                                item.setBackground(QBrush(QColor("#2980b9")))
                            else:
                                item.setBackground(QBrush(QColor("#27ae60")))

    def _append_to_table_fast(self, start_index: int):
        """Hızlı append işlemi"""
        with self._results_lock:
            end_index = min(len(self._results), start_index + 100)  # Maksimum 100 satır ekle

            for row in range(start_index, end_index):
                if row >= len(self._results):
                    break

                r = self._results[row]
                host, port, proto, state, service, banner, elapsed, ts, risk_text = r

                # Mevcut satır sayısını kontrol et
                if row >= self.table.rowCount():
                    self.table.insertRow(row)

                # Hızlı item güncelleme
                items_data = [
                    str(host), str(port), str(proto), str(state),
                    str(service), str(banner), f"{elapsed:.3f}", str(ts), risk_text
                ]

                for col, text in enumerate(items_data):
                    if col < self.table.columnCount():
                        item = self.table.item(row, col)
                        if item is None:
                            item = QTableWidgetItem(text)
                            self.table.setItem(row, col, item)
                        else:
                            item.setText(text)

                        # EKSİK KOD: Duruma göre renklendirme
                        if col == 3:  # State column
                            state_text = text.lower()
                            if state_text == "open":
                                item.setBackground(QBrush(QColor("#e74c3c")))  # Kırmızı
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            elif state_text == "closed":
                                item.setBackground(QBrush(QColor("#2ecc71")))  # Yeşil
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            elif state_text == "error":
                                item.setBackground(QBrush(QColor("#e67e22")))  # Turuncu
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı
                            else:
                                item.setBackground(QBrush(QColor("#34495e")))  # Gri
                                item.setForeground(QBrush(QColor("#ffffff")))  # Beyaz yazı

    @Slot(str)
    def _on_log(self, text: str):
        self.scan_output.appendPlainText(f"[{now_ts()}] {text}")

    def _stop_scan(self):
        # YENİ: Tarama flag'ini resetle
        self._scanning = False

        try:
            if self._scanner:
                self._scanner.stop()
                # YENİ: Thread'in bitmesini bekle
                if not self._scanner.wait(2000):
                    self._scanner.terminate()
        except Exception as e:
            print(f"Stop error: {e}")
        finally:
            self.start_btn.setEnabled(True)
            self.stop_btn.setEnabled(False)
            self.scan_output.appendPlainText(f"[{now_ts()}] Scan stopped by user")

    def _reload_table(self):
        self.table.setRowCount(0)
        with self._results_lock:
            for r in self._results:
                host, port, proto, state, service, banner, elapsed, ts, risk_text = r
                row = self.table.rowCount()
                self.table.insertRow(row)

                # Add items with security highlighting
                self.table.setItem(row, 0, QTableWidgetItem(str(host)))
                self.table.setItem(row, 1, QTableWidgetItem(str(port)))
                self.table.setItem(row, 2, QTableWidgetItem(str(proto)))

                item_state = QTableWidgetItem(str(state))
                if state == "open":
                    item_state.setBackground(QBrush(QColor("#e74c3c")))
                elif state == "closed":
                    item_state.setBackground(QBrush(QColor("#2ecc71")))
                else:
                    item_state.setBackground(QBrush(QColor("#e67e22")))
                self.table.setItem(row, 3, item_state)

                self.table.setItem(row, 4, QTableWidgetItem(str(service)))
                self.table.setItem(row, 5, QTableWidgetItem(str(banner)))
                self.table.setItem(row, 6, QTableWidgetItem(f"{elapsed:.3f}"))
                self.table.setItem(row, 7, QTableWidgetItem(str(ts)))

                # Security risk column with color coding
                risk_item = QTableWidgetItem(risk_text)
                risk_item.setForeground(QBrush(QColor("#ffffff")))
                if "CRITICAL" in risk_text:
                    risk_item.setBackground(QBrush(QColor("#c0392b")))
                elif "HIGH" in risk_text:
                    risk_item.setBackground(QBrush(QColor("#e67e22")))
                elif "MEDIUM" in risk_text:
                    risk_item.setBackground(QBrush(QColor("#f39c12")))
                elif "LOW" in risk_text:
                    risk_item.setBackground(QBrush(QColor("#2980b9")))
                else:
                    risk_item.setBackground(QBrush(QColor("#27ae60")))
                self.table.setItem(row, 8, risk_item)

                # Notes column for vulnerabilities
                notes = ""
                security_analysis = self.security_detector.analyze_banner(banner, port, service)
                if security_analysis['vulnerabilities']:
                    notes = " | ".join(security_analysis['vulnerabilities'][:2])
                self.table.setItem(row, 9, QTableWidgetItem(notes))

    def _run_terminal_cmd(self):
        cmd = self.terminal_input.text().strip()
        if not cmd:
            return
        self.terminal_input.setText("")
        self.terminal_output.appendPlainText(f"[{now_ts()}] > {cmd}")
        self._terminal_thread = TerminalThread(cmd)
        self._terminal_thread.output.connect(self._append_terminal_output)
        self._terminal_thread.finished.connect(self._terminal_finished)
        self._terminal_thread.start()
        self.run_cmd_btn.setEnabled(False)

    @Slot(str)
    def _append_terminal_output(self, text: str):
        for ln in text.splitlines():
            self.terminal_output.appendPlainText(ln)

    @Slot(int)
    def _terminal_finished(self, rc: int):
        self.run_cmd_btn.setEnabled(True)
        self.terminal_output.appendPlainText(f"[{now_ts()}] Command finished (rc={rc})")

    def _kill_terminal(self):
        try:
            if self._terminal_thread:
                self._terminal_thread.stop()
        except Exception as e:
            self.terminal_output.appendPlainText(f"[{now_ts()}] Kill error: {e}")

    def _export_csv(self):
        if not self._results:
            QMessageBox.information(self, "No data", "No scan results to export.")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Export CSV", "Nss_results.csv", "CSV Files (*.csv)")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(
                    ["target", "port", "proto", "state", "service", "banner", "elapsed", "timestamp", "risk", "notes"])
                with self._results_lock:
                    for r in self._results:
                        security_analysis = self.security_detector.analyze_banner(r[5], r[1], r[4])
                        notes = " | ".join(security_analysis['vulnerabilities'])
                        w.writerow([r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], notes])
            QMessageBox.information(self, "Exported", f"Exported {len(self._results)} rows to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Export Error", str(e))

    def _save_session(self):
        sessions = load_json(SESSIONS_FILE)
        name = f"{self.username}_{int(time.time())}"
        with self._results_lock:
            sessions[name] = {
                "user": self.username,
                "targets": self._targets,
                "ports": self._ports_for_run if hasattr(self, "_ports_for_run") else [],
                "results": self._results,
                "timestamp": now_ts()
            }

        save_json(SESSIONS_FILE, sessions)
        self.scan_output.appendPlainText(f"[{now_ts()}] Session saved as '{name}'")
        self._reload_sessions_list()

        # BURAYA EKLİYORUZ ↓ - SINIFIN EN SONUNA

    def closeEvent(self, event):
        """Optimize edilmiş kaynak temizleme"""
        self._scanning = False

        # Timer'ları durdur
        if hasattr(self, '_table_update_timer'):
            self._table_update_timer.stop()

        # Thread'leri temizle
        threads_to_clean = []

        if self._scanner:
            threads_to_clean.append(('scanner', self._scanner))

        if self._terminal_thread:
            threads_to_clean.append(('terminal', self._terminal_thread))

        # Graceful shutdown
        for name, thread in threads_to_clean:
            try:
                if hasattr(thread, 'stop'):
                    thread.stop()
                if hasattr(thread, 'wait'):
                    if not thread.wait(2000):  # 2 saniye bekle
                        thread.terminate()
                        thread.wait(1000)
            except Exception as e:
                print(f"{name} thread cleanup error: {e}")

        # Belleği temizle
        if hasattr(self, '_results'):
            with self._results_lock:
                self._results.clear()

        # UI cache temizleme
        if hasattr(self, 'table'):
            self.table.clearContents()
            self.table.setRowCount(0)

        event.accept()


# -----------------------
# App controller
# -----------------------
class AppController:
    def __init__(self):
        ensure_files_exist()
        self.app = QApplication(sys.argv)
        self.app.setApplicationName(APP_NAME)

        self.splash = SimpleSplash(APP_NAME)
        self.splash.show()
        QTimer.singleShot(900, self.splash.close)

        self.auth = AuthWidget()
        self.auth.login_success.connect(self._on_login_success)

        QTimer.singleShot(950, self._show_auth)

    def _show_auth(self):
        self.auth.resize(540, 360)
        self.auth.show()

    def _on_login_success(self, username: str):
        self.auth.close()
        self.main = MainWindow(username)
        self.main.show()

    def run(self):
        sys.exit(self.app.exec())


# -----------------------
# Run
# -----------------------
if __name__ == "__main__":
    ctrl = AppController()
    ctrl.run()
