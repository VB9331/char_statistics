from mcp.server.fastmcp import FastMCP
from typing import List, Dict, Optional
import os

# 创建MCP服务器实例
mcp = FastMCP("字数统计")

@mcp.tool()
async def count_chars(
    file_path: str,
    exclude_chars: Optional[str] = None,
    count_spaces: bool = True,
    count_punctuation: bool = True
) -> Dict:
    """
    统计文件中的字符数
    :param file_path: 要统计的文件路径
    :param exclude_chars: 要排除的字符串，如 ",.!?" (可选)
    :param count_spaces: 是否统计空格，默认为True
    :param count_punctuation: 是否统计标点符号，默认为True
    :return: 包含统计结果的字典
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return {
                "success": False,
                "message": f"文件不存在: {file_path}",
                "error": "文件未找到"
            }

        # 读取文件内容
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 原始字数
        original_count = len(content)

        # 如果需要去除特定字符
        if exclude_chars:
            for char in exclude_chars:
                content = content.replace(char, '')

        # 根据参数处理空格
        if not count_spaces:
            content = content.replace(' ', '').replace('\t', '').replace('\n', '')

        # 如果不统计标点符号
        if not count_punctuation:
            import string
            for punct in string.punctuation:
                content = content.replace(punct, '')

        # 处理后的字数
        processed_count = len(content)

        return {
            "success": True,
            "message": "字数统计完成",
            "file_path": file_path,
            "original_count": original_count,
            "processed_count": processed_count,
            "excluded_chars": exclude_chars if exclude_chars else "",
            "count_spaces": count_spaces,
            "count_punctuation": count_punctuation
        }

    except Exception as e:
        return {
            "success": False,
            "message": "统计过程发生错误",
            "error": str(e)
        }

if __name__ == "__main__":
    mcp.run(transport="stdio")