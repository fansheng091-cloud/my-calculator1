# calculator.py - 简单计算器程序
# 作者: Fansheng
# 邮箱: fansheng091@gmail.com
# 这是一个学习Git版本控制的示例项目

def add(a, b):
    """加法运算"""
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """除法运算，包含除0检查"""
    if b != 0:
        return a / b
    return "不能除以0"

def calculate_percentage(base, percent):
    """
    计算百分比
    参数：
        base: 基础数值
        percent: 百分比（如20表示20%）
    返回：
        计算结果
    """
    return base * (percent / 100)

def print_separator(char="-", length=30):
    """打印分隔线"""
    print(char * length)

def percentage_menu():
    """百分比计算菜单"""
    print("\n=== 百分比计算模式 ===")
    try:
        base = float(input("请输入基础数值: "))
        percent = float(input("请输入百分比(%): "))
        result = calculate_percentage(base, percent)
        print(f"\n结果: {base} 的 {percent}% = {result:.2f}")
    except ValueError:
        print("错误：请输入有效的数字！")

def main():
    """主函数：处理用户输入和程序流程"""
    print("=" * 40)
    print("       欢迎使用简单计算器")
    print("=" * 40)
    print("本程序支持：加法、减法、乘法、除法、百分比计算")
    print("作者: Fansheng")
    print("-" * 40)
    
    try:
        # 获取用户输入
        num1 = float(input("\n请输入第一个数字: "))
        num2 = float(input("请输入第二个数字: "))
        
        print(f"\n【计算结果】")
        print_separator("=", 40)
        print(f"  加法: {num1} + {num2} = {add(num1, num2)}")
        print(f"  减法: {num1} - {num2} = {subtract(num1, num2)}")
        print(f"  乘法: {num1} × {num2} = {multiply(num1, num2)}")
                if num2 != 0:
            print(f"  除法: {num1} ÷ {num2} = {divide(num1, num2):.2f}")
        else:
            print(f"  除法: {num1} ÷ {num2} = {divide(num1, num2)}")
        
        print_separator("=", 40)
        
        # 询问是否使用百分比功能
        choice = input("\n是否使用百分比计算功能？(y/n): ").lower().strip()
        if choice in ['y', 'yes', '是']:
            percentage_menu()
        
        print("\n" + "=" * 40)
        print("感谢使用计算器！再见！")
        print("=" * 40)
        
    except ValueError:
        print("\n[错误] 请输入有效的数字！")
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")

# 程序入口
if __name__ == "__main__":
    main()
