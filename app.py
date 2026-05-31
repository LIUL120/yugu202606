import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 页面设置
st.set_page_config(page_title="美多芭销量预估看板", layout="wide")
st.title("📊 美多芭销量预估跟踪看板 (26H1)")
st.markdown("基于东区整体及四个省份当下季度(Q2)、H1及全年的预估完成率与全国大盘的对比分析。")

# ================= 数据准备 (基于您提供的明细聚合计算) =================
# 1. Q2 数据
data_q2 = {
    "地区": ["全国总计", "东区整体", "上海市", "浙江省", "江西省", "福建省"],
    "Q2指标(盒)": [1146369, 283204, 46256, 152029, 18315, 66604],
    "Q2销售预估(盒)": [789160, 175521, 39900, 77000, 17200, 41421],
    "Q2预估完成率": [0.6884, 0.6198, 0.8626, 0.5065, 0.9391, 0.6219],
    "VS全国水平": [0.0, -0.0686, 0.1742, -0.1819, 0.2507, -0.0665]
}
df_q2 = pd.DataFrame(data_q2)

# 2. H1 数据
data_h1 = {
    "地区": ["全国总计", "东区整体", "上海市", "浙江省", "江西省", "福建省"],
    "H1指标(盒)": [2639578, 652001, 106507, 350013, 42169, 153312],
    "H1预计销量(盒)": [3646344, 931799, 201286, 446897, 76003, 207613],
    "H1预估完成率": [1.3814, 1.4291, 1.8899, 1.2768, 1.8023, 1.3542],
    "VS全国水平": [0.0, 0.0477, 0.5085, -0.1046, 0.4209, -0.0272]
}
df_h1 = pd.DataFrame(data_h1)

# 3. 全年 数据
data_year = {
    "地区": ["全国总计", "东区整体", "上海市", "浙江省", "江西省", "福建省"],
    "全年总指标(盒)": [4943119, 1220948, 199444, 655439, 78968, 287097],
    "H1预计销量贡献": [3646344, 931799, 201286, 446897, 76003, 207613],
    "预计全年完成进度": [0.7377, 0.7632, 1.0092, 0.6818, 0.9625, 0.7231],
    "VS全国水平": [0.0, 0.0255, 0.2715, -0.0559, 0.2248, -0.0146]
}
df_year = pd.DataFrame(data_year)

# 格式化函数，用于在表格中展示百分比
def format_percent(val):
    return f"{val * 100:.2f}%"

def format_vs(val):
    if val == 0:
        return "-"
    elif val > 0:
        return f"+{val * 100:.2f}%"
    else:
        return f"{val * 100:.2f}%"

# ================= 视图布局 =================

tab1, tab2, tab3 = st.tabs(["当下季度 (Q2) 分析", "上半年 (H1) 分析", "全年达成进度预测"])

with tab1:
    st.subheader("Q2 预估完成率分析")
    st.markdown("进入第二季度，东区整体的预估完成进度**略低于全国大盘**，主要受浙江和福建两省的拖累，但江西和上海表现亮眼，远超全国平均水平。")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        # 格式化表格显示
        display_df = df_q2.copy()
        display_df['Q2预估完成率'] = display_df['Q2预估完成率'].apply(format_percent)
        display_df['VS全国水平'] = display_df['VS全国水平'].apply(format_vs)
        st.dataframe(display_df, use_container_width=True)
        
    with col2:
        # 画柱状图
        fig_q2 = px.bar(df_q2, x='地区', y='Q2预估完成率', 
                        title='各地区 Q2 预估完成率对比',
                        text_auto='.2%',
                        color='Q2预估完成率', color_continuous_scale='Blues')
        fig_q2.add_hline(y=df_q2.loc[0, 'Q2预估完成率'], line_dash="dot", 
                         annotation_text="全国大盘水平", annotation_position="top right")
        st.plotly_chart(fig_q2, use_container_width=True)

with tab2:
    st.subheader("26H1 预估完成率分析 (基于YTQ2指标)")
    st.markdown("上半年(H1)整体来看，各区业绩普遍超额达成。东区整体以超140%的达成率跑赢全国大盘，**上海和江西**更是拉高了整个区域的平均水位。")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        display_df = df_h1.copy()
        display_df['H1预估完成率'] = display_df['H1预估完成率'].apply(format_percent)
        display_df['VS全国水平'] = display_df['VS全国水平'].apply(format_vs)
        st.dataframe(display_df, use_container_width=True)
        
    with col2:
        fig_h1 = px.bar(df_h1, x='地区', y='H1预估完成率', 
                        title='各地区 H1 预估完成率对比',
                        text_auto='.2%',
                        color='H1预估完成率', color_continuous_scale='Teal')
        fig_h1.add_hline(y=df_h1.loc[0, 'H1预估完成率'], line_dash="dot", line_color="red",
                         annotation_text="全国大盘水平", annotation_position="top right")
        st.plotly_chart(fig_h1, use_container_width=True)

with tab3:
    st.subheader("全年预估完成率分析 (靠H1销量预测)")
    st.markdown("目前仅靠上半年的预估销量，**上海就已经达成全年指标**，江西也几近达成。东区整体凭借H1的表现已完成全年目标的 76.32%。")
    
    col1, col2 = st.columns([1, 1])
    with col1:
        display_df = df_year.copy()
        display_df['预计全年完成进度'] = display_df['预计全年完成进度'].apply(format_percent)
        display_df['VS全国水平'] = display_df['VS全国水平'].apply(format_vs)
        st.dataframe(display_df, use_container_width=True)
        
    with col2:
        fig_year = px.bar(df_year, x='地区', y='预计全年完成进度', 
                          title='仅靠 H1 销量的全年达成进度',
                          text_auto='.2%',
                          color='预计全年完成进度', color_continuous_scale='Oryel')
        fig_year.add_hline(y=df_year.loc[0, '预计全年完成进度'], line_dash="dot", line_color="black",
                           annotation_text="全国大盘水平", annotation_position="top right")
        st.plotly_chart(fig_year, use_container_width=True)

st.divider()
st.markdown("""
**💡 核心业务洞察：**
* **上海 & 江西是核心增长引擎：** 这两个省份在各维度的预测中均以绝对优势领先全国水平。
* **浙江省需重点关注 Q2 动销：** 浙江在Q2的预估达成率仅为50.65%，落后全国近18个百分点，是拉低东区整体Q2达成率的核心原因。
""")