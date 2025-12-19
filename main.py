import streamlit as st
from config import Config
from logger_config import get_logger
from tabs.content_gen import render_content_tab
from tabs.interact_gen import render_interaction_tab

logger = get_logger()


# 页面基础配置
st.set_page_config(
    page_title="内容矩阵助手",
    page_icon="📕",
    layout="wide"
)


def main():
    # 检查环境配置
    try:
        Config.validate()
    except ValueError as e:
        st.error(f"环境配置错误: {e}")
        st.stop()

    st.title("📕 小红书智能工作台")

    # 使用 Tab 分隔功能
    tab1, tab2 = st.tabs(["📚 内容生产 ", "💬 互动/截流 (热门检索)"])
    logger.info("╔══════════════════════════════════════════════════════════════════╗")
    logger.info("║           应用配置信息                                           ║")
    logger.info("╚══════════════════════════════════════════════════════════════════╝")
    logger.info(f" • 基础URL: {Config.BASE_URL:<25}              ")
    logger.info(f" • API密钥: {Config.API_KEY}                    ")
    logger.info(f" • LLM模型: {Config.LLM_MODEL_NAME:<25}            ")
    logger.info(f" • 图像模型: {Config.IMAGE_MODEL_NAME:<25}           ")
    logger.info("════════════════════════════════════════════════════════════════════")

    with tab1:
        logger.info("进入内容生产标签页")
        render_content_tab()

    with tab2:
        logger.info("进入互动/截流标签页")
        render_interaction_tab()


if __name__ == "__main__":
    main()
