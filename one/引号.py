# 包含双引号时优先用单引号
str1 = 'He said, "Hello!"'
# 包含单引号时优先用双引号
str2 = "It's a beautiful day.'"
str3 = 'It\'s a "test" string'  # 单引号内嵌单引号
str4 = "She asked: \"How are you?\""  # 双引号内嵌双引号
print(str1)
print(str2)
print(str3)
print(str4)


html_template = '''
<!DOCTYPE html>
<html>
<head>
    <title>Example</title>
</head>
<body>
    <p>Hello, World!</p>
</body>
</html>
'''
print(html_template)


def calculate_area(width, height):
    """
    计算矩形面积

    Args:
        width (float): 宽度
        height (float): 高度

    Returns:
        float: 面积值
    """
    return width * height

print(calculate_area(100, 100))