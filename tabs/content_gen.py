import streamlit as st
import pandas as pd

from constant import NOTE_RESPONSE_FORMAT
from services.llm_service import LLMService
from services.data_service import DataService
from logger_config import get_logger, log_function_call

logger = get_logger()


@log_function_call
def render_content_tab():
    st.header("📝 笔记内容批量生成")

    # 初始化服务
    llm = LLMService()

    # 表单配置
    with st.form("content_form"):
        col1, col2 = st.columns(2)
        with col1:
            school = st.text_input("学校 (用于 ONPS 检索)", "纽约大学 (NYU)")
            course = st.text_input("课程 (用于 ONPS 检索)", "CS101")
            preference = st.selectbox("内容偏好", ["留学生活 (Vlog/日常)", "学术分享 (干货/攻略)"])

        with col2:
            extra_req = st.text_area("额外要求", "语气要活泼，多用emoji，强调暑课省钱")

            # 图片配置区域
            need_image = st.checkbox("生成配图", value=False)

            # 移除 disabled 参数，让控件始终可用
            img_req = st.text_input("图片要求", "校园风景，胶片感")
            img_num = st.number_input("每篇笔记配图数", 1, 10, 1)

            # 添加提示信息
            if not need_image:
                st.info("⚠️ 勾选'生成配图'才会实际生成图片")

        num_posts = st.number_input("生成笔记份数", 1, 30, 1)
        submit_btn = st.form_submit_button("🚀 开始生成", type="primary")

    if submit_btn:
        results = []
        status_bar = st.progress(0)

        # 1. 检索知识库
        with st.spinner("🔍 正在检索 ONPS 知识库..."):
            kb_context = DataService.search_onps_knowledge(school, course)

        # 2. 批量生成
        for i in range(num_posts):
            st.toast(f"正在生成第 {i + 1} 篇...")

            # Prompt 构建
            system_prompt = "你是小红书爆款文案专家。输出必须为JSON格式，包含title和content字段。"
            user_prompt = f"""
            背景知识：{kb_context}
            要求：学校{school}，课程{course}，风格{preference}。
            额外要求：{extra_req}。
            请写一篇笔记。
            """

            # LLM 调用
            data = llm.generate_json(system_prompt, user_prompt, NOTE_RESPONSE_FORMAT)

            # 图片生成 - 根据复选框决定是否生成
            img_urls = []
            if need_image:
                img_prompt = f"Xiaohongshu style, {school}, {course}, {img_req}"
                for img_cnt in range(img_num):
                    temp_img_urls = llm.generate_image(img_prompt)
                    img_urls.extend(temp_img_urls)

            results.append({
                "Title": data.get("title", "Error"),
                "Content": data.get("content", "Error"),
                "Images": img_urls if need_image else []
            })
            status_bar.progress((i + 1) / num_posts)

        # 3. 结果展示
        st.success("生成完成！")
        df = pd.DataFrame(results)

        # 创建显示用的DataFrame（将图片列表转换为字符串显示）
        display_df = df.copy()
        display_df["Image_Info"] = display_df["Images"].apply(
            lambda x: f"生成{len(x)}张图片" if x else "未生成图片"
        )

        # 只显示部分列
        st.dataframe(display_df[["Title", "Content", "Image_Info"]])

        # 详情卡片
        for idx, row in df.iterrows():
            with st.expander(f"📖 笔记 {idx + 1}: {row['Title']}"):
                st.write(row['Content'])
                if row['Images']:  # 检查是否有图片
                    st.write(f"**配图 ({len(row['Images'])}张):**")

                    # 创建列来显示多张图片
                    cols = st.columns(min(len(row['Images']), 10))  # 最多显示4列
                    for img_idx, img_url in enumerate(row['Images']):
                        col_idx = img_idx % len(cols)
                        with cols[col_idx]:
                            st.image(img_url, width=200, caption=f"图片 {img_idx + 1}")