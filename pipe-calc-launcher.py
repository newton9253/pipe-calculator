"""
化工管道管径计算工具 - 桌面启动器
使用 Windows WebView2 渲染，免安装运行
"""
import webview
import os
import sys


def get_html_path():
    """获取 HTML 文件路径，兼容 PyInstaller 打包后的路径"""
    if getattr(sys, 'frozen', False):
        # PyInstaller 打包后，文件在临时解压目录
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, 'pipe-calculator.html')


def main():
    html_path = get_html_path()
    if not os.path.exists(html_path):
        print(f"错误: 找不到文件 {html_path}")
        sys.exit(1)

    # 创建窗口
    webview.create_window(
        title='化工管道管径计算工具',
        url=f'file:///{html_path.replace(chr(92), "/")}',
        width=1200,
        height=900,
        resizable=True,
        min_size=(800, 600),
        confirm_close=False
    )
    webview.start(debug=False)


if __name__ == '__main__':
    main()
