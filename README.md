# 📄 Yerel Belge Özetleme Asistanı (Local LLM Summarizer)

Bu proje; **Ollama** ve **GPT4All** altyapılarını kullanarak, tamamen yerel bir sunucu üzerinden (Localhost) çalışan, gizlilik odaklı bir belge analiz ve özetleme aracıdır.

---

## 🛡️ Proje Tanımı ve Teknik Özellikler (Tanıtım - İlk Yarım)

Özellikle veri gizliliğinin en üst düzeyde olması gereken savunma sanayii ve akademik araştırma projeleri için geliştirilmiştir. Verileriniz hiçbir şekilde bulut servislerine veya üçüncü taraf API'lara (OpenAI vb.) gönderilmez.

### ✨ Öne Çıkan Özellikler
* **Çift Motor Desteği:** Ollama (Llama 3) ve GPT4All (Mistral/OpenOrca) arasında anlık geçiş.
* **Hibrit Port Yapısı:** Ollama için `11434`, GPT4All için `4891` portları üzerinden dinamik API iletişimi.
* **Gelişmiş Veri Çıkarımı:** `pdfplumber` entegrasyonu ile karmaşık PDF yapılarından döküman madenciliği.
* **Savunmacı Kodlama:** Kullanıcı girdileri ve döküman içerikleri işlenirken **SQL Injection** zafiyetlerine karşı güvenli veri işleme protokolleri gözetilmiştir.

### 🛠️ Teknoloji Yığını
| Teknoloji | Fonksiyon |
| :--- | :--- |
| **Python 3.x** | Çekirdek Yazılım Geliştirme |
| **Streamlit** | Reaktif Web Arayüzü |
| **Ollama API** | Yerel LLM Orkestrasyonu |
| **GPT4All API** | OpenAI Uyumlu Yerel Sunucu |
| **Markdown** | Profesyonel Dökümantasyon |

---

## 🚀 Kurulum ve Kullanım Kılavuzu (Kurulum - Son Yarım)

Sistemi kendi yerel makinenizde ayağa kaldırmak için aşağıdaki adımları sırasıyla uygulayınız.

### 1. Model Servislerini Başlatma
Uygulamanın çalışması için arka planda en az bir model sunucusunun aktif olması gerekir:
* **Ollama:** Terminale `ollama serve` yazarak sunucuyu başlatın ve `ollama pull llama3` ile modeli çekin.
* **GPT4All:** Uygulama ayarlarından "Enable Local API Server" seçeneğini aktif edin (Varsayılan Port: 4891).

### 2. Ortam Kurulumu
Proje klasörüne giderek gerekli bağımlılıkları yükleyin:
```bash
pip install -r requirements.txt3. Uygulamayı Çalıştırma
Aşağıdaki komutla yerel web sunucusunu başlatın:

Bash
streamlit run app.py
⚠️ Kritik Güvenlik ve Geliştirme Notları
Güvenlik Hatırlatması: Bu projede veriler yerel işlendiği için güvenlidir. Ancak, özetlerin bir veritabanına kaydedilmesi planlanıyorsa, SQL Injection riskini sıfırlamak için mutlaka parameterized queries kullanılmalıdır.