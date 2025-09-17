import streamlit as st
from utils import generate_script

st.title("🎬 视频脚本生成器")

with st.sidebar:
    openai_api_key = st.text_input("请输入OpenAI API密钥：", type="password")
    st.markdown("[获取OpenAI API密钥](https://platform.openai.com/account/api-keys)")

subject=st.text_input("💡请输入视频的主体")

video_length=st.number_input("⏰ 请输入视频时长",min_value=0.1,max_value=100.0,step=0.1)

creativity=st.slider("❤ 请选择自由度",max_value=1.0,min_value=0.0,step=0.1,value=0.2)

submit = st.button("搞起来")
if submit and not openai_api_key:
    st.info("请先输入API_KEY")
    st.stop()
if submit and not subject:
    st.info("请先输入视频的主题")
    st.stop()
if submit and not video_length>=0.1:
    st.info("视频长度不得小于0.1")
    st.stop()
if submit:
    with st.spinner("马上就出来了"):
        search_result, title, script = generate_script(subject, video_length, creativity, openai_api_key)
    st.success("视频脚本已成功生成")
    st.subheader("🔥 标题：")
    st.write(title)
    st.subheader("📚 视频脚本：")
    st.write(script)
    with st.expander("AI参考内容"):
        st.info(search_result)

