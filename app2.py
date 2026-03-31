import streamlit as st
import pandas as pd
import plotly.express as px

# Sayfa yapılandırması
st.set_page_config(layout="wide", page_title="Sporcu Kazanç Analizi Dashboard")

st.title("📊 Highest-Paid Athletes Analysis (1990-2020)")
st.markdown("---")

# 1. Veri Yükleme ve Temizleme
@st.cache_data
def load_and_clean_data():
    # Dosya adını senin yüklediğin tam isimle güncelledim
    file_name = "Forbes Richest Atheletes (Forbes Richest Athletes 1990-2020).csv"
    df = pd.read_csv(file_name)
    
    # Yazım hatalarını düzeltme ve standartlaştırma
    df['Sport'] = df['Sport'].str.strip().str.capitalize()
    # 'Earnings ($ million)' sütunundaki olası boşlukları temizleyelim
    df.columns = df.columns.str.strip()
    return df

try:
    df = load_and_clean_data()
except FileNotFoundError:
    st.error(f"HATA: '{file_name}' dosyası bulunamadı! Lütfen CSV dosyasının Python koduyla aynı klasörde olduğundan emin ol.")
    st.stop()

# --- GÖRSEL 1: Earnings Trend by Nationality (Sütun Grafik) ---
st.header("1. Historical Earnings Trend by Nationality")
df_sum = df.groupby(['Year', 'Nationality'])['earnings ($ million)'].sum().reset_index()
fig1 = px.bar(df_sum, x='Year', y='earnings ($ million)', color='Nationality', 
             title="Historical Earnings Trend by Nationality")
st.plotly_chart(fig1, use_container_width=True)

st.info("**TR:** Bu grafik, 1990-2020 yılları arasında en çok kazanan sporcuların toplam gelirindeki devasa artışı ve servetin küreselleşmesini ortaya koymaktadır. 90’lı yıllarda toplam kazançlar 400 milyon dolar seviyesinin altındayken, 2020 yılına gelindiğinde bu rakamın 800 milyon doları aşması spor endüstrisindeki ticari büyümeyi kanıtlar.  \n"
        "**EN:** This chart reveals a massive surge in the total income of top-paid athletes and the globalization of wealth between 1990 and 2020. While total earnings remained below 400 million dollars in the 90s, exceeding 800 million dollars by 2020 proves the commercial growth within the sports industry.")
st.markdown("---")

# --- GÖRSEL 2: Decadal Pie Charts (Pasta Grafikleri) ---
st.header("2. Decadal Shift in Nationality Dominance")
years_to_show = [1990, 2000, 2010, 2020]
cols = st.columns(4)

for i, year in enumerate(years_to_show):
    data_pie = df[df['Year'] == year].groupby('Nationality')['earnings ($ million)'].sum().reset_index()
    fig_pie = px.pie(data_pie, values='earnings ($ million)', names='Nationality', title=f"Year {year}")
    cols[i].plotly_chart(fig_pie, use_container_width=True)

st.info("**TR:** 1990 ve 2000 yıllarında pazarın %80 civarı gibi ezici bir çoğunluğu ABD (USA) merkezliyken, 2020 yılına gelindiğinde bu oranın %49.9’a kadar gerilediği görülmektedir. Futbol gibi global sporların etkisiyle Amerikan dominasyonu kırılmıştır.  \n"
        "**EN:** While the USA held an overwhelming majority of around 80 percent of the market in 1990 and 2000, this share dropped to 49.9 percent by 2020. Global sports have broken the long-standing American dominance.")
st.markdown("---")

# --- GÖRSEL 3: Earnings by Sport (Sektörel Dağılım) ---
st.header("3. Earnings Trend by Sport")
df_sport = df.groupby(['Year', 'Sport'])['earnings ($ million)'].sum().reset_index()
fig3 = px.bar(df_sport, x='Year', y='earnings ($ million)', color='Sport', title="Earnings by Sport")
st.plotly_chart(fig3, use_container_width=True)

st.info("**TR:** 1990’larda boks ve basketbolun domine ettiği pazar, 2010 yılından sonra futbolun (Soccer) yükselişiyle daha renkli ve çeşitli bir yapıya bürünmüştür. Sütunların toplam yüksekliğindeki artış spor endüstrisinin devasa büyümesini kanıtlar.  \n"
        "**EN:** The market, which was dominated by boxing and basketball in the 1990s, has become more diverse with the rise of soccer after 2010. The increase in the total height of the bars proves the massive growth of the sports industry.")
st.markdown("---")

# --- GÖRSEL 4: Scatter Plot (Dağılım ve Aykırı Değerler) ---
st.header("4. Earnings Distribution and Outliers")
fig4 = px.scatter(df, x="earnings ($ million)", y="Sport", color="Year", 
                 title="Sport-based Earnings Over Time", height=500)
st.plotly_chart(fig4, use_container_width=True)

st.info("**TR:** Bu scatter plot, belirli sporcuların (aykırı değerler) piyasa ortalamasının çok üzerinde, astronomik rakamlar kazandığını ve spor endüstrisinde bireysel markalaşmanın gücünü simgelemektedir.  \n"
        "**EN:** This scatter plot highlights the outliers, signifying that certain athletes earn astronomical figures far above the market average, symbolizing the power of individual branding.")
st.markdown("---")

# --- GÖRSEL 5: Top 5 Athletes (Alan Grafiği) ---
st.header("5. Earnings Evolution of Top 5 Athletes")
top_5_names = ['Tiger Woods', 'LeBron James', 'Roger Federer', 'Floyd Mayweather', 'Cristiano Ronaldo']
df_top5 = df[df['Name'].isin(top_5_names)].sort_values('Year')
fig5 = px.area(df_top5, x="Year", y="earnings ($ million)", color="Name", title="Top 5 Athletes Over Time")
st.plotly_chart(fig5, use_container_width=True)

st.info("**TR:** Tiger Woods'un 2000'lerdeki tekil dominasyonu, 2010'dan sonra Mayweather'ın zirveleri ve Ronaldo ile LeBron James'in istikrarlı yükselişiyle dengelenmiştir.  \n"
        "**EN:** Tiger Woods' dominance in the early 2000s was later balanced by the peaks of Mayweather and the steady rise of Ronaldo and LeBron James after 2010.")
st.markdown("---")

# --- GÖRSEL 6: Animated Bar Race (Hareketli Yarış) ---
st.header("6. The Race of Legends (Animated)")
fig6 = px.bar(df.sort_values('Year'), x="earnings ($ million)", y="Name", color="Sport",
             animation_frame="Year", orientation='h', range_x=[0, 400], height=600)
fig6.update_layout(yaxis={'categoryorder':'total ascending'})
st.plotly_chart(fig6, use_container_width=True)

st.info("**TR:** Bu hareketli grafik, sporcuların pazar üzerindeki etkisinin ne kadar sürdürülebilir olduğunu ve dönemlerin popüler spor dallarını interaktif bir şekilde kanıtlamaktadır.  \n"
        "**EN:** This animated visualization proves the sustainability of athletes' market influence and the dominant sports of different eras in an interactive manner.")
st.markdown("---")

# --- GÖRSEL 7: Sunburst (Hiyerarşi Grafiği) ---
st.header("7. Sport & Nationality Hierarchy")
fig7 = px.sunburst(df, path=['Sport', 'Nationality', 'Name'], values='earnings ($ million)', height=700)
st.plotly_chart(fig7, use_container_width=True)

st.info("**TR:** Merkeze en yakın halkalar ana gelir kaynaklarını temsil ederken, dış halkalar bireysel başarıların bu devasa pastadaki payını simgeler.  \n"
        "**EN:** While the innermost rings represent primary revenue sources, the outer rings symbolize the share of personal success within this massive market.")

# --- GENEL SONUÇ ---
st.markdown("---")
st.subheader("General Conclusion / Genel Sonuç")
st.success("**TR:** 1990'dan 2020'ye spor dünyası sadece bir oyun olmaktan çıkıp milyar dolarlık bir endüstriye dönüşmüş ve servet tüm dünyaya yayılmıştır.  \n"
           "**EN:** Between 1990 and 2020, sports evolved into a massive multi-billion dollar industry, and wealth has spread globally.")