import streamlit as st
import ollama
import pdfplumber
from openai import OpenAI

# Arayüz Ayarları
st.set_page_config(page_title="Yerel Belge Özetleyici", layout="centered")
st.title("📄 Yerel Belge Özetleme")

# Sol Panel (Ayarlar)
with st.sidebar:
    st.header("⚙️ Model Ayarları")
    model_choice = st.radio("Bir Motor Seçin:", ["Ollama (Llama 3)", "GPT4All"])
    st.info(f"Seçili Port: {'11434' if model_choice == 'Ollama (Llama 3)' else '4891'}")
    st.markdown("---")

# Dosya Yükleme Alanı
uploaded_file = st.file_uploader("Analiz edilecek dosyayı yükleyin", type=['pdf', 'txt'])

def extract_text(file):
    text = ""
    if file.type == "text/plain":
        return file.read().decode("utf-8")
    else:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

if uploaded_file:
    content = extract_text(uploaded_file)
    
    # SQL Injection ve Güvenlik Notu:
    # Veritabanı kullanımı durumunda veriyi temizlemeden sorguya sokmayın!
    
    if st.button("Özetle"):
        with st.spinner(f"{model_choice} analiz ediyor..."):
            try:
                if model_choice == "Ollama (Llama 3)":
                    response = ollama.chat(model='llama3', messages=[
                        {'role': 'user', 'content': f"Bu metni Türkçe özetle:\n\n{content}"}
                    ])
                    summary = response['message']['content']
                else:
                    # GPT4All API Sunucusu (Notundaki 4891 portu)
                    client = OpenAI(base_url="http://localhost:4891/v1", api_key="not-needed")
                    response = client.chat.completions.create(
                        model="Mistral OpenOrca",
                        messages=[{"role": "user", "content": f"Özetle: {content}"}]
                    )
                    summary = response.choices[0].message.content
                
                st.subheader("📝 Özet Sonucu")
                st.write(summary)
            except Exception as e:
                st.error(f"Hata: API sunucusunun açık olduğundan emin olun. ({e})")