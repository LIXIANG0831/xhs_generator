import streamlit as st
from services.llm_service import LLMService
from services.data_service import DataService


def render_interaction_tab():
    st.header("💬 互动截流话术生成")
    st.info("此模块用于检索小红书热门笔记，并根据其内容生成“神评论”或“引流回复”，用于账号活跃或软广植入。")

    llm = LLMService()

    col1, col2 = st.columns([3, 1])
    with col1:
        keyword = st.text_input("热门检索关键词", "暑校转学分", help="用于在小红书搜索竞品或相关话题")
    with col2:
        top_n = st.number_input("抓取最热条数", min_value=1, max_value=10, value=3)

    # 话术目标设定
    interaction_goal = st.radio(
        "话术生成目标",
        ["共情互动 (增加账号权重)", "软广植入 (推荐ONPS)", "争议讨论 (博取流量)"],
        horizontal=True
    )

    if st.button("🔎 抓取并生成回复", type="primary"):
        # 1. 模拟抓取
        with st.spinner(f"正在抓取关于“{keyword}”的热门笔记..."):
            trending_posts = DataService.search_xhs_trending(keyword, top_n)

        st.write(f"✅ 已获取 {len(trending_posts)} 条热门内容，正在生成回复策略...")

        # 2. 逐条生成回复
        for post in trending_posts:
            with st.container(border=True):
                st.markdown(f"**原贴标题**：{post['title']}")
                st.caption(f"作者：{post['author']} | 🔥 热度：{post['likes']}")
                st.text(f"摘要：{post['content'][:50]}...")

                # LLM 生成回复
                sys_prompt = "你是一个小红书资深用户，擅长在评论区进行高情商互动或软性植入。"
                user_prompt = f"""
                原贴内容：{post['content']}
                我的目标：{interaction_goal}
                请生成3条不同风格的评论回复，JSON格式，key为'comments' (list)。
                """

                result = llm.generate_json(sys_prompt, user_prompt)
                comments = result.get('comments', [])

                st.markdown("💡 **建议回复话术：**")
                for c in comments:
                    st.code(c, language="text")