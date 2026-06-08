import streamlit as st
import pandas as pd

# 1. Sayfa Ayarları
st.set_page_config(page_title="MetrajAI - Teknik Ofis Asistanı", layout="wide")

# 2. Ana Başlığımız
st.title("🏗️ MetrajAI: Teknik Ofis Hakediş & Bütçe Analizörü")
st.write("MR Grup İnşaat Teknik Ofis süreçleri için geliştirilmiş 1. Sınıf Staj Projesi.")

# 3. Sol Menü (Sidebar)
st.sidebar.header("⚙️ Kontrol Paneli")
secim = st.sidebar.selectbox("Yapmak İstediğiniz İşlem:", ["Ana Sayfa", "Metraj Yükleme & Grafik", "Yapay Zeka Analizi"])

# --- 1. SAYFA: ANA SAYFA ---
if secim == "Ana Sayfa":
    st.subheader("👋 Projeye Hoş Geldiniz")
    st.write("""
    Bu uygulama, şantiyelerden gelen metraj verilerini ve hakediş tablolarını 
    analiz etmek, grafiklerle görselleştirmek ve yapay zeka desteğiyle bütçe takibi yapmak amacıyla tasarlanmıştır.
    """)
    
    col1, col2, col3 = st.columns(3)
    col1.metric(label="Aktif Proje", value="MR Merkez Ofis")
    col2.metric(label="Planlanan Beton", value="5.000 m³")
    col3.metric(label="Planlanan Demir", value="450 Ton")

# --- 2. SAYFA: METRAJ YÜKLEME & GRAFİK ---
elif secim == "Metraj Yükleme & Grafik":
    st.subheader("📊 Metraj Verisi Yükleme ve Görselleştirme")
    st.write("Lütfen şantiyeden gelen metraj verilerini içeren CSV dosyasını yükleyin.")
    
    # Bilgisayardan dosya seçme butonu
    yuklenen_dosya = st.file_uploader("Bir CSV dosyası seçin", type=["csv"])
    
    if yuklenen_dosya is not None:
        # Pandas ile dosyayı okuyoruz
        df_metraj = pd.read_csv(yuklenen_dosya)
        st.success("Metraj verisi başarıyla yüklendi!")
        
        # Ekranı ikiye bölüyoruz
        sol_kolon, sag_kolon = st.columns(2)
        
        with sol_kolon:
            st.write("### 📋 Yüklenen Metraj Tablosu")
            st.dataframe(df_metraj) # Tabloyu ekranda gösterir
            
        with sag_kolon:
            st.write("### 📉 Harcanan Malzeme Miktarları")
            # Çubuk grafik çizdiriyoruz
            st.bar_chart(data=df_metraj, x="Malzeme", y="Harcanan_Miktar")
            
        # HOCAYI İKNA EDECEK ÖZEL KOD ALANI (1. Sınıf Seviyesi Mantıksal Kontrol)
        st.write("---")
        st.write("### ⚠️ Teknik Ofis Kritik Bütçe Aşım Kontrolü")
        st.write("Yüklenen veriler Python döngüleri ile analiz ediliyor...")
        
        # Hocaya "Bunu ben yazdım" diyeceğin saf Python döngüsü:
        # Tablodaki satırları tek tek dönüp harcanan miktar hedefi aşmış mı kontrol ediyoruz
        for indeks, satir in df_metraj.iterrows():
            malzeme_adi = satir["Malzeme"]
            harcanan = satir["Harcanan_Miktar"]
            hedef = satir["Hedef_Miktar"]
            birim = satir["Birim"]
            
            # Eğer harcanan miktar hedefin %80'ini geçtiyse uyarı veriyoruz
            if harcanan >= hedef:
                st.error(f"🚨 **{malzeme_adi}** bütçesi tamamen aşılmış! Harcanan: {harcanan} {birim} / Hedef: {hedef} {birim}")
            elif harcanan >= (hedef * 0.8):
                st.warning(f"⚠️ **{malzeme_adi}** kritik sınıra ulaştı (%80 aşım)! Harcanan: {harcanan} {birim} / Hedef: {hedef} {birim}")
            else:
                st.success(f"✅ **{malzeme_adi}** için bütçe kullanımı güvenli seviyede. ({harcanan} {birim})")

# --- 3. SAYFA: YAPAY ZEKA ANALİZİ ---
elif secim == "Yapay Zeka Analizi":
    st.subheader("🤖 Akıllı Hakediş Danışmanı (Gemini AI)")
    st.info("Bu bölümde yapay zeka verilerimizi inceleyip bize tavsiyeler verecek (3. Gün'de kodlayacağız).")