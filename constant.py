# 笔记 - JSON结构
NOTE_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "article_response",
        "schema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "文章的标题"
                },
                "content": {
                    "type": "string",
                    "description": "文章的主要内容"
                }
            },
            "required": ["title", "content"],
            "additionalProperties": False  # 关键：禁止额外字段
        },
        "strict": True  # 严格模式
    }
}