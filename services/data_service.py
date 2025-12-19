import time
import random


class DataService:
    @staticmethod
    def search_onps_knowledge(school, course):
        """
        [模拟] ONPS 知识库检索 (RAG)
        实际项目中此处应连接向量数据库
        """
        time.sleep(0.5)  # 模拟网络延迟
        return f"""
        【ONPS 内部资料】
        - 学校：{school} | 排名：Top 50 | 气候：四季分明
        - 课程：{course} | 难度系数：4/5 | 通过率：历史数据 92%
        - 核心卖点：学分认证快，暑期转学分首选。
        """

    @staticmethod
    def search_xhs_trending(keyword, count):
        """
        [模拟] 小红书热门笔记检索
        实际项目中此处应连接爬虫 API
        """
        time.sleep(1)  # 模拟爬虫耗时
        results = []
        for i in range(count):
            results.append({
                "id": f"xhs_{random.randint(1000, 9999)}",
                "author": f"用户_{random.randint(100, 999)}",
                "title": f"关于 {keyword} 的血泪史... #{i + 1}",
                "content": f"大家真的要注意了，关于 {keyword} 并不是你想的那样... (模拟抓取的正文片段)",
                "likes": random.randint(100, 5000)
            })
        return results
