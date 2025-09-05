import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from sympy import symbols, sympify, lambdify

def plot_user_defined_inequalities(inequalities, x_range, y_range):
    # 定义符号变量
    x, y = symbols('x y')

    # 将用户输入的不等式字符串转换为可计算的表达式
    inequality_expressions = [sympify(ineq) for ineq in inequalities]

    # 定义 x 和 y 的范围
    x_vals = np.linspace(x_range[0], x_range[1], 400)
    y_vals = np.linspace(y_range[0], y_range[1], 400)
    X, Y = np.meshgrid(x_vals, y_vals)

    # 初始化区域矩阵
    region = None

    # 计算每个不等式
    for expr in inequality_expressions:
        # 将表达式转换为可调用的函数
        func = lambdify((x, y), expr, 'numpy')
        # 计算表达式的值
        expr_val = func(X, Y)
        # 更新区域矩阵
        if region is None:
            region = expr_val
        else:
            region &= expr_val  # 对于大于等于0的表达式

    # 绘制区域
    plt.figure(figsize=(8, 6))
    plt.contourf(X, Y, region, cmap='Blues', alpha=0.5)
    plt.colorbar(label='Region')

    # 绘制边界
    for ineq in inequalities:
        func = lambdify((x, y), sympify(ineq), 'numpy')
        # 生成随机颜色
        random_color = np.random.rand(3,)  # 生成随机的 RGB 值
        if '=' in ineq:
            # 不等式包含=，则绘制实线
            plt.contour(X, Y, func(X, Y), levels=[0], colors=to_rgba(random_color)) # 随机颜色
        else:
            # 不等式不包含=，则绘制虚线
            plt.contour(X, Y, func(X, Y), levels=[0], colors=to_rgba(random_color), linestyles='dashed') # 随机颜色

    # 添加 x 轴和 y 轴的标签
    plt.text(x_range[1], 0.2, 'x', ha='left', va='bottom', fontsize=12)
    plt.text(0.2, y_range[1], 'y', ha='left', va='bottom', fontsize=12)

    # 设置 x 轴和 y 轴的范围
    plt.xlim(x_range[0], x_range[1])
    plt.ylim(y_range[0], y_range[1])

    # 添加图例
    plt.legend()

    # 设置标题和标签
    plt.title('Region Defined by User-Defined Inequalities')
    plt.xlabel('x')
    plt.ylabel('y')

    # 不显示网格
    plt.grid(True)

    # 显示图形
    plt.show()

if __name__ == "__main__":
    # 用户输入的不等式
    inequalities = [
        "y >= x**2",
        "y <= 2*x + 3",
        "x >= -1",
        "x < 2"
    ]

    # x 和 y 的范围
    x_range = (-2, 3)
    y_range = (-1, 10)

    plot_user_defined_inequalities(inequalities, x_range, y_range)