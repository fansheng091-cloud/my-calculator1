def format_number(num, decimal_places=2):
    """
    格式化数字显示
    保留指定小数位数（默认2位）
    
    参数：
        num: 要格式化的数字
        decimal_places: 保留的小数位数
    
    返回：
        格式化后的数字
    """
    if isinstance(num, (int, float)):
        return round(num, decimal_places)
    return num

def is_valid_number(input_str):
    """
    检查输入字符串是否为有效数字
    
    参数：
        input_str: 输入的字符串
    
    返回：
        True - 是有效数字，False - 不是有效数字
    """
    try:
        float(input_str)
        return True
    except ValueError:
        return False

def print_separator(char="-", length=30):
    """
    打印分隔线
    
    参数：
        char: 分隔符字符
        length: 分隔线长度
    """
    print(char * length)

def calculate_percentage(base, percentage):
    """
    计算百分比
    
    参数：
        base: 基础数值
        percentage: 百分比数值（如输入10表示10%）
    
    返回：
        计算结果
    """
    return base * (percentage / 100)

if __name__ == "__main__":
    # 测试代码
    print("工具函数模块测试")
    print_separator("=", 40)
    print(f"格式化数字 3.14159: {format_number(3.14159)}")
    print(f"检查'123'是否数字: {is_valid_number('123')}")
    print(f"检查'abc'是否数字: {is_valid_number('abc')}")
    print(f"100的15%是: {calculate_percentage(100, 15)}")
