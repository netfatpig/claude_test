import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# 配置中文字体
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'WenQuanYi Micro Hei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def plot_sine():
    # 生成x数据
    x = np.linspace(0, 2 * np.pi, 1000)
    # 计算正弦值
    y = np.sin(x)

    # 清除之前的图形
    for widget in plot_frame.winfo_children():
        widget.destroy()

    # 创建图形
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, y, 'b-', linewidth=2)
    ax.set_title('Sin(x) Curve')
    ax.set_xlabel('x')
    ax.set_ylabel('sin(x)')
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-1.2, 1.2)

    # 将图形嵌入tkinter窗口
    canvas = FigureCanvasTkAgg(fig, master=plot_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)

# 创建主窗口
root = tk.Tk()
root.title('Sine Curve Plotter')
root.geometry('800x600')

# 创建按钮框架
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# 创建绘图按钮
plot_button = tk.Button(button_frame, text='Plot Sine Curve', command=plot_sine,
                        font=('Arial', 12), padx=20, pady=10)
plot_button.pack()

# 创建绘图区域框架
plot_frame = tk.Frame(root)
plot_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# 启动主循环
if __name__ == '__main__':
    root.mainloop()
