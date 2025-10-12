#不符合PEP8规范的代码（如：多余的空格、过长的行）。
def   calculate_sum  (  a,  b  ):
    result=a+b
    print("计算结果为:"+str(result)+"，这是一个非常长的字符串，故意超过PEP8规定的79字符行宽限制，用于测试flake8代码检查功能")
    return   result

if __name__ == "__main__":
    calculate_sum(  5,  10  )
