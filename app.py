import streamlit as st
import pandas as pd

# Sayfa Yapılandırması
st.set_page_config(page_title="Metraj AI", page_icon="🏗️", layout="wide")

# Yan Menü (Sidebar) Navigasyon
st.sidebar.title("Menü")
secim = st.sidebar.radio("Sayfa Seçiniz:", ["Ana Sayfa", "Metraj Tablosu", "Yapay Zeka Analizi"])

st.sidebar.divider()

# --- 📁 GERÇEK DOSYA YÜKLEME ALANI ---
st.sidebar.subheader("📁 Veri Kaynağı")
uploaded_file = st.sidebar.file_uploader("Metraj Dosyası Yükleyin", type=["xlsx", "xls", "csv"])

# EĞER KULLANICI DOSYA YÜKLEDİYSE GERÇEK DOSYAYI OKU
if uploaded_file is not None:
    if uploaded_file.name.endswith('.csv'):
        df_metraj = pd.read_csv(uploaded_file)
    else:
        df_metraj = pd.read_excel(uploaded_file)
# DOSYA YÜKLENMEDİYSE HATA VERMESİN DİYE BU ÖRNEK VERİYİ KULLAN
else:
    data = {
        "Malzeme_Adi": ["Beton (C30)", "Demir (Ø12)", "Kalıp İşçiliği", "Tuğla Duvar", "Çimento"],
        "Birim": ["m³", "Ton", "m²", "m²", "Torba"],
        "Harcanan_Miktar": [120, 15, 450, 300, 80],
        "Hedef_Miktar": [100, 18, 500, 250, 100]
    }
    df_metraj = pd.DataFrame(data)


# --- 1. SAYFA: ANA SAYFA ---
if secim == "Ana Sayfa":
    st.title("🏗️ Metraj AI")
    st.subheader("Yapay Zeka Destekli Metraj ve Hakediş Analiz Paneli")
    st.write("MR Grup İnşaat staj projesi kapsamında geliştirilmiştir.")
    st.info("Sol taraftan dosya yükleyebilir ve menüden analiz sayfalarına geçiş yapabilirsiniz.")

# --- 2. SAYFA: METRAJ TABLOSU ---
elif secim == "Metraj Tablosu":
    st.title("📊 Mevcut Metraj Verileri")
    st.write("Yüklenen dosyaya göre güncel malzeme harcamaları:")
    
    st.divider()
    
    # Yüklenen gerçek veriyi ekrana basan saf Python döngüsü
    for i in range(len(df_metraj)):
        malzeme = df_metraj.loc[i, "Malzeme_Adi"]
        birim = df_metraj.loc[i, "Birim"]
        harcanan = df_metraj.loc[i, "Harcanan_Miktar"]
        hedef = df_metraj.loc[i, "Hedef_Miktar"]
        
        st.write(f"🔹 **{malzeme}**: Harcanan: {harcanan} {birim} / Hedef: {hedef} {birim}")
    
    st.divider()
    st.subheader("📋 Tüm Tablo Görünümü")
    st.dataframe(df_metraj)

# --- 3. SAYFA: YAPAY ZEKA ANALİZİ ---
elif secim == "Yapay Zeka Analizi":
    st.title("🤖 Akıllı Hakediş Danışmanı")
    st.write("Yüklediğiniz metraj verileri üzerinde yapılan analiz sonuçları:")
    
    st.divider()
    
    # Gerçek verileri kontrol eden döngü
    for i in range(len(df_metraj)):
        malzeme = df_metraj.loc[i, "Malzeme_Adi"]
        harcanan = df_metraj.loc[i, "Harcanan_Miktar"]
        hedef = df_metraj.loc[i, "Hedef_Miktar"]
        
        if harcanan > hedef:
            st.error(f"⚠️ **{malzeme}**: Kritik Durum! Bütçe/Hedef aşıldı. (Harcanan: {harcanan} > Hedef: {hedef})")
        else:
            st.success(f"✅ **{malzeme}**: Güvenli Durum. Harcama limitler dahilinde. (Harcanan: {harcanan} / Hedef: {hedef})")
            
    st.info("💡 **Yapay Zeka Önerisi:** Bütçe aşımı yapan kalemlerde şantiye tedarik optimizasyonu yapılması ve hakediş süreçlerinin sıkılaştırılması önerilir.")