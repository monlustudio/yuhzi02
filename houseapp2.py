import streamlit as st

# 頁面配置
st.set_page_config(page_title="寓蟄 | 空間設計視覺提案工具", layout="wide")

# 自定義 CSS
st.markdown(f"""
    <style>
    .stApp {{
        background-color: #9c9e88;
    }}
    div.stButton > button:first-child {{
        background-color: #FFBF00;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 0.7rem 2.5rem;
        font-weight: bold;
    }}
    [data-testid="stVerticalBlock"] > div {{
        background-color: rgba(255, 255, 255, 0.1);
        padding: 10px;
        border-radius: 10px;
    }}
    h1, h2, h3, p, label {{
        color: #ffffff !important;
    }}
    .stCode {{
        background-color: #ffffff !important;
    }}
    .stCode code {{
        color: #000000 !important;
        font-size: 16px !important;
    }}
    </style>
""", unsafe_allow_html=True)

st.title("🏛️ 寓蟄 | 空間設計視覺提案工具 (格局參考版)")

# --- 第一階段：空間區域設定 ---
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        space_type = st.radio("空間性質", ["住家", "店家"])
        
        if space_type == "店家":
            brand_name = st.text_input("品牌名稱", placeholder="寓蟄設計")
            shop_type = st.text_input("店家性質", placeholder="藝廊、咖啡廳")
            shop_areas = ["用餐區", "櫃檯區", "展示區", "更衣室", "戶外座位區", "大廳", "包廂", "其他"]
            selected_shop_areas = st.multiselect("渲染的空間區域", shop_areas, default=["用餐區"])
            
            final_target_areas = list(selected_shop_areas)
            if "其他" in selected_shop_areas:
                custom_area = st.text_input("請輸入自定義店面區域")
                if custom_area:
                    final_target_areas.remove("其他")
                    final_target_areas.append(custom_area)
        else:
            brand_name, shop_type = "私人住宅", "居家空間"
            home_areas = ["客廳", "餐廳", "廚房", "主臥室", "書房", "和室", "中島廚房", "玄關", "其他"]
            selected_home_areas = st.multiselect("渲染的空間區域", home_areas, default=["客廳"])
            
            final_target_areas = list(selected_home_areas)
            if "其他" in selected_home_areas:
                custom_area = st.text_input("請輸入自定義居家區域")
                if custom_area:
                    final_target_areas.remove("其他")
                    final_target_areas.append(custom_area)
            
    with col2:
        st.write("📌 **操作提示**")
        st.write("本版本預設所有結構與材質皆「依照參考圖」。")
        st.write("請將生成內容與平面圖或現況照片一同提供給 AI 繪圖工具。")

st.divider()

# --- 第二階段：風格與情緒 ---
col3, col4 = st.columns(2)
with col3:
    style_options = ["日系原木風", "北歐極簡風", "韓系奶油風", "現代中式", "工業復古風", "輕奢華風", "極簡主義", "侘寂風 (Wabi-sabi)", "美式現代風", "法式優雅風", "賽博未來風", "其他"]
    selected_styles = st.multiselect("核心設計風格 (可多選混搭)", style_options, default=["日系原木風"])
    
    final_styles = list(selected_styles)
    if "其他" in selected_styles:
        custom_style_input = st.text_input("請描述自定義風格")
        if custom_style_input:
            final_styles.remove("其他")
            final_styles.append(custom_style_input)

with col4:
    moods = ["未來感", "高級感", "溫暖舒適", "奢華大氣", "現代俐落", "樸實自然", "明亮通透", "沈穩靜謐"]
    selected_moods = st.multiselect("空間情緒 (多選)", moods)
    color_scheme = st.text_input("整體配色方案", value="淺灰色調與溫潤木質相間")

st.divider()

# --- 第三階段：硬裝結構 (材質預設依照參考圖) ---
st.subheader("🧱 空間硬裝細節")
wall_num = st.select_slider("顯示牆面數量", options=[1, 2, 3])
# 加入「依照參考圖」與「水泥漆」
mat_list = ["依照參考圖", "水泥漆", "藝術漆", "木飾面", "大理石", "清水模", "紅磚", "特殊壁紙", "金屬烤漆", "長虹玻璃", "木格柵", "司曼特塗料"]
# 地板加入「依照參考圖」與「地毯」
floor_materials = ["依照參考圖", "地毯", "超耐磨木地板", "人字拼木地板", "魚骨拼木地板", "拋光石英磚", "霧面磁磚", "六角磚", "花磚", "大理石材", "盤多魔", "水磨石", "塑膠地板"]

wall_data = []
col_w, col_cf = st.columns(2)

with col_w:
    for i in range(wall_num):
        st.write(f"**牆面 {i+1} 設定**")
        # 預設選中「依照參考圖」
        m = st.multiselect(f"材質 {i+1}", mat_list, default=["依照參考圖"], key=f"m_{i}")
        c = st.text_input(f"顏色/說明 {i+1}", key=f"c_{i}")
        d = st.multiselect(f"裝飾物件 {i+1}", ["無", "藝術掛畫", "內嵌衣櫃", "開放層架", "設計感壁燈", "線性燈條", "隱藏門", "圓拱門", "全身鏡"], default=["無"], key=f"d_{i}")
        wall_data.append({"mat": m, "color": c, "deco": d})

with col_cf:
    has_ceil = st.checkbox("包含天花板設計", value=True)
    # 天花板預設依照參考圖
    ceil_detail = st.text_input("天花板造型說明", value="依照參考圖結構") if has_ceil else "無"
    
    has_flr = st.checkbox("包含地面設計", value=True)
    # 地板預設選中「依照參考圖」
    f_selected_mats = st.multiselect("地板材質選擇", floor_materials, default=["依照參考圖"]) if has_flr else []
    f_desc = st.text_input("地面顏色/額外說明") if has_flr else ""

st.divider()

# --- 第四階段：攝影與窗戶系統 (鏡頭預設依照參考圖) ---
st.subheader("📸 攝影與窗戶系統")
col5, col6 = st.columns(2)
with col5:
    # 鏡頭加入「依照參考圖」並設為預設
    lens_type = st.selectbox("鏡頭視角", ["依照參考圖", "16mm 超廣角渲染", "24mm 空間全景", "35mm 人眼視覺", "50mm 局部氛圍", "85mm 特寫細節"], index=0)
with col6:
    indoor_on = st.toggle("開啟人工光源", value=True)
    if indoor_on:
        k_temp = st.select_slider("燈光色溫 (K)", options=[2500, 3000, 3500, 4000, 5000, 6000])
        main_l = st.selectbox("主要燈具", ["崁燈", "磁吸軌道燈", "裝飾吊燈", "吸頂燈", "落地燈"])
    
    sun_on = st.toggle("開啟自然採光")
    win_final_desc = "無窗戶"
    if sun_on:
        has_win = st.checkbox("是否配置窗戶", value=False)
        if has_win:
            win_style = st.selectbox("窗戶形式", ["落地大窗", "格子窗", "百葉窗帶來的光影", "圓窗", "氣密窗"])
            win_loc = st.multiselect("開窗牆面", [f"牆面 {i+1}" for i in range(wall_num)])
            win_final_desc = f"透過{win_style}射入，位於{'、'.join(win_loc)}"

st.divider()

# --- 第五階段：軟裝家具 ---
st.subheader("🛋️ 家具配置")
f_options = ["三人沙發", "雙人沙發", "單人扶手椅", "電視櫃", "圓形茶几", "長型餐桌", "中島吧台", "單人床", "雙人床", "梳妝台", "全身鏡", "落地燈", "大型植栽"]
f_items = st.multiselect("選擇家具 (可多選)", f_options)
f_mat = st.text_input("家具主要材質描述", value="木質、棉麻、消光金屬")
other_note = st.text_area("其他特殊要求", value="無其他要求")

# --- 生成邏輯 ---
if st.button("🚀 生成寓蟄視覺提案提詞"):
    areas_str = "、".join(final_target_areas)
    styles_str = "、".join(final_styles)
    floor_str = "、".join(f_selected_mats) if f_selected_mats else "依照參考圖"
    
    wall_desc_list = []
    for idx, w in enumerate(wall_data):
        m_str = "、".join(w['mat'])
        d_str = "、".join([item for item in w['deco'] if item != "無"])
        wall_desc_list.append(f"牆面{idx+1}(材質：{m_str}，顏色：{w['color']}，裝飾：{d_str if d_str else '簡潔'})")
    
    wall_final = "；".join(wall_desc_list)
    mood_str = "、".join(selected_moods)
    
    # 生成提詞內容
    full_prompt = f"""【寓蟄空間設計指令】請根據我提供的平面圖或空間照片為基礎做視覺生成。
【格局規範】必須嚴格依照參考圖片中的原始樑柱、牆面位置及空間格局，不可隨意更改結構。「{lens_type}」。
【風格轉化】核心設計風格轉向：{styles_str}。
【空間描述】渲染區域：{areas_str}。此處為{space_type}（{brand_name if space_type == '店家' else ''}），類型為{shop_type}。
【硬裝細節】
- 牆面設計：{wall_final}
- 天花板：{ceil_detail}
- 地面材質：{floor_str}。{f_desc}
【氛圍色調】營造{mood_str}氛圍。配色方案：{color_scheme}。
【軟裝家具】包含{', '.join(f_items)}，材質為{f_mat}，請依據參考圖中的動線合理擺放。
【技術規範】高品質渲染、8K解析度、室內設計雜誌質感、寫實光影效果、精確材質紋理。
【備註】{other_note}"""

    st.markdown("### 生成結果 (格局嚴格參考版)")
    st.code(full_prompt, language=None)